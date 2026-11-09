"""Experiments X1-X6, ablations A1-A6 and error analysis. Every function appends long-format rows to results/<exp>.csv."""
import copy, time, resource
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier

from .baselines import fit_rf, fit_torch_clf, predict_torch
from .data import apply_scaler, flow_stats
from .fewshot import (calibrate_tau, class_prototypes, episodic_eval, finetune_episode, mlp_embed, proto_predict, raw_features,
                      train_protonet_mlp)
from .metrics import closed_metrics, macro_f1, openset_metrics
from .models import n_params
from .train import embed, load_ckpt, make_backbone, save_ckpt, to_t, train_backbone
from .utils import device, log_rows, reset_results, save_json, seed_all

LOSSES = ("arcface", "ce", "triplet")


def seeds_of(cfg): return list(range(cfg["seeds"]))
def ck_path(cfg, loss, s): return Path(cfg["paths"]["ckpt"]) / f"{loss}_s{s}.pt"


def get_ck(cfg, ds, loss, s):
    if loss == "random":
        seed_all(s); return dict(model=make_backbone(cfg).eval(), head=None, history=[])
    return load_ckpt(cfg, ck_path(cfg, loss, s), ds.n_base, loss)


def R(exp, method, setting, seed, **metrics):
    return [dict(exp=exp, method=method, setting=setting, seed=seed, metric=k, value=float(v)) for k, v in metrics.items()]


@torch.no_grad()
def ce_logits(ck, X, S, bs=4096):
    out = []; dev = device()
    for i in range(0, len(X), bs):
        z = ck["model"](torch.as_tensor(X[i:i + bs]).to(dev), torch.as_tensor(S[i:i + bs]).to(dev)); out.append(ck["head"].fc(z).cpu())
    return torch.cat(out).numpy()


# ===================================== TRAIN =====================================================
def cmd_train(cfg, ds, losses=LOSSES, jitter=True):
    hist = []
    Xtr, Str, ytr, _ = ds.get("b44_train"); Xva, Sva, yva, _ = ds.get("b44_val")
    for s in seeds_of(cfg):
        for loss in losses:
            t0 = time.time(); res = train_backbone(cfg, (Xtr, Str, ytr), (Xva, Sva, yva), ds.n_base, loss, s, jitter=jitter)
            save_ckpt(ck_path(cfg, loss, s), res)
            hist += [dict(loss=loss, seed=s, **h) for h in res["history"]]
            print(f"[train] {loss} seed={s} epochs={len(res['history'])} best_val={min(h['val_loss'] for h in res['history']):.4f} ({time.time()-t0:.0f}s)")
    pd.DataFrame(hist).to_csv(Path(cfg["paths"]["results"]) / "train_history.csv", index=False)
    print("params (backbone):", n_params(res["model"]))


# ===================================== BASELINES =================================================
def cmd_baselines(cfg, ds):
    exp = "baselines"; reset_results(cfg, exp); nb = ds.n_base; classes = np.arange(nb)
    Xtr, Str, ytr, _ = ds.get("b44_train"); Xva, Sva, yva, _ = ds.get("b44_val")
    tests = {n: ds.get(n)[:3] for n in ("b44_test", "b45_eval", "b46_eval", "b47_eval")}
    perclass = []
    for s in seeds_of(cfg):
        rf = fit_rf(Str, ytr, s); mlp = fit_torch_clf("mlp", raw_features(Xtr, Str), ytr, raw_features(Xva, Sva), yva, nb, s)
        cnn = fit_torch_clf("cnn", Str, ytr, Sva, yva, nb, s)
        ce, ar = get_ck(cfg, ds, "ce", s), get_ck(cfg, ds, "arcface", s)
        Ztr = embed(ar["model"], Xtr, Str); protos = class_prototypes(Ztr, ytr, classes)
        sub = np.random.default_rng(s).choice(len(ytr), min(20000, len(ytr)), replace=False)
        knn = KNeighborsClassifier(5, n_jobs=-1).fit(Ztr[sub], ytr[sub])
        rows = []
        for name, (X, S, y) in tests.items():
            Z = embed(ar["model"], X, S)
            preds = {"rf": rf.predict(S), "mlp": predict_torch(mlp, raw_features(X, S)), "cnn1d_e9": predict_torch(cnn, S),
                     "resnet_ce": ce_logits(ce, X, S).argmax(1), "arcface_knn_e2": knn.predict(Z),
                     "adaptquic_proto": proto_predict(Z, protos, classes)[0]}
            for m, p in preds.items():
                rows += R(exp, m, name, s, **closed_metrics(y, p))
                if s == 0 and name in ("b44_test", "b45_eval") and m in ("adaptquic_proto", "rf"):
                    rep = classification_report(y, p, labels=list(classes), output_dict=True, zero_division=0)
                    perclass += [dict(method=m, split=name, cls=ds.man["base"][int(c)], precision=rep[str(c)]["precision"],
                                      recall=rep[str(c)]["recall"], f1=rep[str(c)]["f1-score"], support=rep[str(c)]["support"]) for c in classes]
        log_rows(cfg, exp, rows); print(f"[baselines] seed {s} done")
    pd.DataFrame(perclass).to_csv(Path(cfg["paths"]["results"]) / "per_class_seed0.csv", index=False)


# ===================================== X1: temporal vs random split ===============================
def cmd_x1(cfg, ds):
    exp = "x1"; reset_results(cfg, exp); nb = ds.n_base; classes = np.arange(nb)
    base_idx = ds.idx(*[u for u in np.unique(ds.split) if u.startswith("b")])
    n_tr = len(ds.idx("b44_train"))
    for s in seeds_of(cfg):
        rng = np.random.default_rng(500 + s); tr, te = [], []
        for c in classes:                         # stratified 80/20 over ALL weeks pooled
            ii = rng.permutation(base_idx[ds.y[base_idx] == c]); k = int(0.8 * len(ii)); tr.append(ii[:k]); te.append(ii[k:])
        tr, te = np.concatenate(tr), np.concatenate(te); tr = rng.choice(tr, min(n_tr, len(tr)), replace=False)
        v = int(0.1 * len(tr)); va, tr = tr[:v], tr[v:]
        rows = []
        # --- random split ---
        rf = fit_rf(ds.S[tr], ds.y[tr], s); res = train_backbone(cfg, (ds.X[tr], ds.S[tr], ds.y[tr]), (ds.X[va], ds.S[va], ds.y[va]), nb, "arcface", s)
        pr = class_prototypes(embed(res["model"], ds.X[tr], ds.S[tr]), ds.y[tr], classes)
        f_rf = macro_f1(ds.y[te], rf.predict(ds.S[te]), list(classes))
        f_aq = macro_f1(ds.y[te], proto_predict(embed(res["model"], ds.X[te], ds.S[te]), pr, classes)[0], list(classes))
        rows += R(exp, "rf", "random", s, macro_f1=f_rf) + R(exp, "adaptquic", "random", s, macro_f1=f_aq)
        # --- forward-chained temporal split (train W44, test W45/46/47) ---
        Xtr, Str, ytr, _ = ds.get("b44_train"); rf2 = fit_rf(Str, ytr, s); ar = get_ck(cfg, ds, "arcface", s)
        pr2 = class_prototypes(embed(ar["model"], Xtr, Str), ytr, classes); tmp_rf, tmp_aq = [], []
        for w in (45, 46, 47):
            X, S, y, _ = ds.get(f"b{w}_eval"); a = macro_f1(y, rf2.predict(S), list(classes))
            b = macro_f1(y, proto_predict(embed(ar["model"], X, S), pr2, classes)[0], list(classes)); tmp_rf.append(a); tmp_aq.append(b)
            rows += R(exp, "rf", f"temporal_w{w}", s, macro_f1=a) + R(exp, "adaptquic", f"temporal_w{w}", s, macro_f1=b)
        rows += R(exp, "rf", "gap", s, f1_gap=f_rf - np.mean(tmp_rf)) + R(exp, "adaptquic", "gap", s, f1_gap=f_aq - np.mean(tmp_aq))
        log_rows(cfg, exp, rows); print(f"[x1] seed {s}: random {f_aq:.3f} vs temporal {np.mean(tmp_aq):.3f}")
