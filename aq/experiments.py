"""Experiments X1-X6, ablations A1-A6 and error analysis. Every function appends long-format rows to results/<exp>.csv."""
import copy, platform, time, resource
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.neighbors import KNeighborsClassifier

from .baselines import fit_rf, fit_torch_clf, predict_torch
from .data import apply_scaler, flow_stats
from .drift import median_sigma, mmd_perm_test, retrain_baseline, run_stream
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
        rf = fit_rf(Str, ytr, s); rf_raw = fit_rf(raw_features(Xtr, Str), ytr, s)
        hgb = HistGradientBoostingClassifier(max_iter=100, early_stopping=True, random_state=s).fit(raw_features(Xtr, Str), ytr)
        mlp = fit_torch_clf("mlp", raw_features(Xtr, Str), ytr, raw_features(Xva, Sva), yva, nb, s)
        cnn = fit_torch_clf("cnn", Str, ytr, Sva, yva, nb, s)
        ce, ar = get_ck(cfg, ds, "ce", s), get_ck(cfg, ds, "arcface", s)
        Ztr = embed(ar["model"], Xtr, Str); protos = class_prototypes(Ztr, ytr, classes)
        sub = np.random.default_rng(s).choice(len(ytr), min(20000, len(ytr)), replace=False)
        knn = KNeighborsClassifier(5, n_jobs=-1).fit(Ztr[sub], ytr[sub])
        rows = []
        for name, (X, S, y) in tests.items():
            Z = embed(ar["model"], X, S)
            preds = {"rf": rf.predict(S), "rf_raw": rf_raw.predict(raw_features(X, S)), "hgb": hgb.predict(raw_features(X, S)), "mlp": predict_torch(mlp, raw_features(X, S)), "cnn1d_e9": predict_torch(cnn, S),
                     "resnet_ce": ce_logits(ce, X, S).argmax(1), "arcface_knn": knn.predict(Z),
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


# ===================================== X2: few-shot ===============================================
def novel_pools(ds):
    return dict(tr=ds.get("n44_train")[:3], te=ds.get("n44_test")[:3], w46=ds.get("n46")[:3])


def cmd_x2(cfg, ds, exp="x2"):
    reset_results(cfg, exp); f = cfg["fewshot"]; nv = list(ds.novel_ids); pools = novel_pools(ds); nb = ds.n_base
    Xtr, Str, ytr, _ = ds.get("b44_train")
    for s in seeds_of(cfg):
        rng = np.random.default_rng(900 + s); rows = []; seed_all(s)
        emb = {}
        for name, loss in (("adaptquic", "arcface"), ("ce_proto", "ce"), ("triplet_proto", "triplet"), ("random_proto", "random")):
            ck = get_ck(cfg, ds, loss, s); emb[name] = {k: embed(ck["model"], *v[:2]) for k, v in pools.items()}
        F_tr = raw_features(Xtr, Str); emb["protonet_raw"] = {k: raw_features(*v[:2]) for k, v in pools.items()}
        net = train_protonet_mlp(cfg, F_tr, ytr, s); emb["protonet_mlp"] = {k: mlp_embed(net, raw_features(*v[:2])) for k, v in pools.items()}
        for name, E in emb.items():
            for K in f["k_list"]:
                a, b = episodic_eval(E["tr"], pools["tr"][2], E["te"], pools["te"][2], nv, K, f["n_way"], f["n_query"], f["episodes"], rng)
                rows += R(exp, name, f"5way_k{K}", s, macro_f1=a, accuracy=b)
                a, b = episodic_eval(E["tr"], pools["tr"][2], E["w46"], pools["w46"][2], nv, K, f["n_way"], f["n_query"], f["episodes"], rng)
                rows += R(exp, name, f"5way_k{K}_w46", s, macro_f1=a, accuracy=b)
                a, b = episodic_eval(E["tr"], pools["tr"][2], E["te"], pools["te"][2], nv, K, None, 0, max(5, f["episodes"] // 20), rng)
                rows += R(exp, name, f"all_k{K}", s, macro_f1=a, accuracy=b)
        # full fine-tuning baseline (starts from the ArcFace backbone)
        ar = get_ck(cfg, ds, "arcface", s); Xs, Ss, ys = pools["tr"]; Xq, Sq, yq = pools["te"]
        by_s = {c: np.where(ys == c)[0] for c in nv}; by_q = {c: np.where(yq == c)[0] for c in nv}
        for K in f["k_list"]:
            r1, r2 = [], []
            for e in range(f["finetune_episodes"]):
                cs = list(rng.choice(nv, f["n_way"], replace=False)); si = np.concatenate([rng.choice(by_s[c], min(K, len(by_s[c])), replace=False) for c in cs])
                qi = np.concatenate([rng.choice(by_q[c], min(f["n_query"], len(by_q[c])), replace=False) for c in cs])
                a, b = finetune_episode(cfg, ar["model"], (Xs[si], Ss[si], ys[si]), (Xq[qi], Sq[qi], yq[qi]), cs, f["finetune_steps"], s * 1000 + e)
                r1.append(a); r2.append(b)
            rows += R(exp, "finetune_full", f"5way_k{K}", s, macro_f1=np.mean(r1), accuracy=np.mean(r2))
        # fully supervised upper bound: 22-way CE network trained on ALL labelled novel flows
        cmap = {c: i for i, c in enumerate(nv)}; ytr_n = np.array([cmap[c] for c in ys]); yte_n = np.array([cmap[c] for c in yq])
        p = np.random.default_rng(s).permutation(len(ytr_n)); k = int(0.85 * len(p))
        up = train_backbone(cfg, (Xs[p[:k]], Ss[p[:k]], ytr_n[p[:k]]), (Xs[p[k:]], Ss[p[k:]], ytr_n[p[k:]]), len(nv), "ce", s)
        pred = ce_logits(up, Xq, Sq).argmax(1)
        rows += R(exp, "supervised_upper", "all_full", s, macro_f1=macro_f1(yte_n, pred, list(range(len(nv)))), accuracy=float((pred == yte_n).mean()))
        log_rows(cfg, exp, rows); print(f"[{exp}] seed {s} done")


# ===================================== X3: open-set ===============================================
def knn_dist_score(Zq, Zref, k):
    d = torch.cdist(torch.as_tensor(Zq), torch.as_tensor(Zref)); return d.topk(k, largest=False).values.mean(1).numpy()


def mixed_sample(Zk, yk, Zu, f, rng):
    """Subsample so that unknown flows make up fraction f of the evaluation set."""
    n_u = min(len(Zu), int(f / (1 - f) * len(Zk))); n_k = min(len(Zk), int(n_u * (1 - f) / f))
    ik = rng.choice(len(Zk), n_k, replace=False); iu = rng.choice(len(Zu), n_u, replace=False); return ik, iu


def _arc_unknown(Z, P, s):
    """Unknown-score of the ArcFace model: 1 - max softmax over s * cos(z, class vector). Larger = more likely unknown.
    P = class prototypes (works for classes added later by few-shot) or the trained head weights."""
    Zn = Z / np.linalg.norm(Z, axis=1, keepdims=True); Pn = P / np.linalg.norm(P, axis=1, keepdims=True)
    lg = s * (Zn @ Pn.T); lg = lg - lg.max(1, keepdims=True); p = np.exp(lg); p /= p.sum(1, keepdims=True)
    return 1 - p.max(1)


def cmd_x3(cfg, ds, exp="x3"):
    reset_results(cfg, exp); reset_results(cfg, "x3b"); o = cfg["openset"]; nb = ds.n_base; classes = np.arange(nb)
    Xtr, Str, ytr, _ = ds.get("b44_train"); Xva, Sva, yva, _ = ds.get("b44_val")
    sets = {"indist": (ds.get("b44_test")[:3], ds.get("n44_train", "n44_test")[:3]), "temporal": (ds.get("b46_eval")[:3], ds.get("n46")[:3])}
    for s in seeds_of(cfg):
        ar, ce = get_ck(cfg, ds, "arcface", s), get_ck(cfg, ds, "ce", s); rng = np.random.default_rng(700 + s); rows = []
        protos = class_prototypes(embed(ar["model"], Xtr, Str), ytr, classes)
        s_arc = float(ar["head"].s); Wh = ar["head"].W.detach().cpu().numpy(); rows_b = []
        Zva = embed(ar["model"], Xva, Sva); tau = calibrate_tau(_arc_unknown(Zva, protos, s_arc), o["tpr"])   # gate score is now prototype-MSP, tau at 95% TPR on validation known flows
        ref_i = rng.choice(len(ytr), min(o["knn_ref"], len(ytr)), replace=False); Zref_ce = embed(ce["model"], Xtr[ref_i], Str[ref_i])
        for sname, ((Xk, Sk, yk), (Xu, Su, yu)) in sets.items():
            Zk, Zu = embed(ar["model"], Xk, Sk), embed(ar["model"], Xu, Su)
            pk, dk, _ = proto_predict(Zk, protos, classes); pu, du, _ = proto_predict(Zu, protos, classes)
            uk, uu = _arc_unknown(Zk, protos, s_arc), _arc_unknown(Zu, protos, s_arc); hk, hu = _arc_unknown(Zk, Wh, s_arc), _arc_unknown(Zu, Wh, s_arc)
            sc = dict(adaptquic_gate=(uk, uu),
                      msp=(1 - torch.softmax(torch.as_tensor(ce_logits(ce, Xk, Sk)), 1).max(1).values.numpy(),
                           1 - torch.softmax(torch.as_tensor(ce_logits(ce, Xu, Su)), 1).max(1).values.numpy()),
                      knn_dist_ce=(knn_dist_score(embed(ce["model"], Xk, Sk), Zref_ce, o["knn_k"]), knn_dist_score(embed(ce["model"], Xu, Su), Zref_ce, o["knn_k"])))
            for f in o["fractions"]:
                ik, iu = mixed_sample(Zk, yk, Zu, f, rng); tag = f"{sname}_u{int(f*100)}"
                for m, (a, b) in sc.items():
                    rows += R(exp, m, tag, s, **openset_metrics(a[ik], b[iu], o["tpr"]))
                # gate on/off (ablation A3): open-set macro-F1 over base classes + UNKNOWN, using the val-calibrated tau
                yt = np.r_[yk[ik], np.full(len(iu), nb)]; p_on = np.r_[np.where(uk[ik] <= tau, pk[ik], nb), np.where(uu[iu] <= tau, pu[iu], nb)]
                p_off = np.r_[pk[ik], pu[iu]]; lab = list(range(nb + 1))
                rows += R(exp, "gate_on", tag, s, openset_f1=macro_f1(yt, p_on, lab), known_tpr=float((uk[ik] <= tau).mean()), unknown_accept=float((uu[iu] <= tau).mean()))
                rows += R(exp, "gate_off", tag, s, openset_f1=macro_f1(yt, p_off, lab), known_tpr=1.0, unknown_accept=1.0)
                for m, (a, b) in dict(gate_dist_old=(dk, du), gate_head_msp=(hk, hu), gate_proto_msp=(uk, uu)).items():   # x3b: how the gate score variants compare
                    rows_b += R("x3b", m, tag, s, **openset_metrics(a[ik], b[iu], o["tpr"]))
                if s == 0 and f == 0.3 and sname == "indist":
                    from sklearn.metrics import roc_curve
                    for m, (a, b) in sc.items():
                        fpr, tpr, _ = roc_curve(np.r_[np.zeros(len(ik)), np.ones(len(iu))], np.r_[a[ik], b[iu]])
                        np.savez(Path(cfg["paths"]["results"]) / f"x3_roc_{m}.npz", fpr=fpr, tpr=tpr)
        log_rows(cfg, exp, rows); log_rows(cfg, "x3b", rows_b); print(f"[x3] seed {s} done")


# ===================================== X4: drift ==================================================
X4_METHODS = {
    "adaptquic": dict(mode="full", adapt="lora", query="entropy", replay="balanced"),
    "static": dict(mode="static"),
    "mmd_only": dict(mode="mmd_only", adapt="lora"),
    "adwin_only": dict(mode="adwin_only", adapt="lora"),
    "random_query_replay": dict(mode="full", adapt="lora", query="random", replay="random", buffer_batches=1),
}


def log_stream(cfg, exp, method, setting, s, rows, wk, summ, store):
    flat = [{k: v for k, v in summ.items() if not (isinstance(v, float) and np.isnan(v))}][0]
    log_rows(cfg, exp, [dict(exp=exp, method=method, setting=setting, seed=s, metric=k, value=float(v)) for k, v in flat.items()])
    store["batches"] += [dict(method=method, setting=setting, seed=s, **r) for r in rows]
    store["weeks"] += [dict(method=method, setting=setting, seed=s, **r) for r in wk]


def cmd_x4(cfg, ds, exp="x4", methods=None, seeds=None, with_retrain=True, with_inject=True):
    reset_results(cfg, exp); store = dict(batches=[], weeks=[]); methods = methods or X4_METHODS
    for s in (seeds if seeds is not None else seeds_of(cfg)):
        ck = get_ck(cfg, ds, "arcface", s)
        for name, kw in methods.items():
            rows, wk, summ = run_stream(cfg, ds, ck, s, **kw); log_stream(cfg, exp, name, "stream", s, rows, wk, summ, store)
            print(f"[x4] seed {s} {name}: detected={summ['detected']} delay={summ['detect_delay_flows']} far_ctrl={summ['far_control']:.2f} "
                  f"far_stable={summ['far_stable']:.2f} F1(w45)={summ.get('f1_w45', float('nan')):.3f} labels={summ['labels_total']}")
        if with_inject:
            for name in ("adaptquic", "static", "mmd_only", "adwin_only"):   # every detector tier gets the positive control
                rows, wk, summ = run_stream(cfg, ds, ck, s, inject=True, **X4_METHODS[name]); log_stream(cfg, exp, name, "stream_injected", s, rows, wk, summ, store)
        if with_retrain and s < cfg["drift"]["retrain_seeds"]:
            out = retrain_baseline(cfg, ds, s); log_rows(cfg, exp, [dict(exp=exp, method="periodic_retrain", setting="stream", seed=s, metric=k, value=v) for k, v in out.items()])
    pd.DataFrame(store["batches"]).to_csv(Path(cfg["paths"]["results"]) / f"{exp}_batches.csv", index=False)
    pd.DataFrame(store["weeks"]).to_csv(Path(cfg["paths"]["results"]) / f"{exp}_weeks.csv", index=False)


# ===================================== X5: QUIC version shift ======================================
def cmd_x5(cfg, ds, exp="x5"):
    reset_results(cfg, exp); nb = ds.n_base; classes = np.arange(nb)
    base_mask = np.isin(ds.split, [u for u in np.unique(ds.split) if u.startswith("b")])
    vc = pd.Series(ds.qver[base_mask]).value_counts(); main = vc.index[0]; n_other = int(vc.iloc[1:].sum())
    print("[x5] QUIC_VERSION counts (base flows):", vc.head(6).to_dict())
    if n_other < 300:
        Path(cfg["paths"]["results"], "x5_skipped.txt").write_text(f"Skipped: only {n_other} non-{main} flows in the selected data."); print("[x5] skipped (too few non-main-version flows)"); return
    tr_idx = ds.idx("b44_train"); tr_idx = tr_idx[ds.qver[tr_idx] == main]; va_idx = ds.idx("b44_val"); va_idx = va_idx[ds.qver[va_idx] == main]
    for s in range(cfg["seeds"]):
        res = train_backbone(cfg, (ds.X[tr_idx], ds.S[tr_idx], ds.y[tr_idx]), (ds.X[va_idx], ds.S[va_idx], ds.y[va_idx]), nb, "arcface", s)
        # Only classes that have main-version training flows get a prototype: an empty class would give a NaN prototype.
        present = np.unique(ds.y[tr_idx])
        pr = class_prototypes(embed(res["model"], ds.X[tr_idx], ds.S[tr_idx]), ds.y[tr_idx], present); rf = fit_rf(ds.S[tr_idx], ds.y[tr_idx], s); rows = []
        assert not np.isnan(pr).any(), "x5: NaN prototype"
        for sp in ("b44_test", "b45_eval", "b46_eval", "b47_eval"):
            ii = ds.idx(sp)
            # both groups are scored on the SAME classes: those that have other-version flows in this split and main-version training flows
            jo = ii[(ds.qver[ii] != main) & np.isin(ds.y[ii], present)]; cls = np.unique(ds.y[jo])
            jm = ii[(ds.qver[ii] == main) & np.isin(ds.y[ii], cls)]
            for grp, j in (("main_version", jm), ("other_versions", jo)):
                if len(j) < 50: continue
                lab = list(cls)
                rows += R(exp, "adaptquic", f"{sp}|{grp}", s, macro_f1=macro_f1(ds.y[j], proto_predict(embed(res["model"], ds.X[j], ds.S[j]), pr, present)[0], lab), n=len(j), n_classes=len(lab))
                rows += R(exp, "rf", f"{sp}|{grp}", s, macro_f1=macro_f1(ds.y[j], rf.predict(ds.S[j]), lab), n=len(j), n_classes=len(lab))
        log_rows(cfg, exp, rows); print(f"[x5] seed {s} done")


# ===================================== X6: latency ===============================================
def cmd_x6(cfg, ds, exp="x6"):
    reset_results(cfg, exp); torch.set_num_threads(1); l = cfg["latency"]; classes = np.arange(ds.n_base)
    try: cpu = [ln.split(":", 1)[1].strip() for ln in open("/proc/cpuinfo") if ln.startswith("model name")][0]
    except Exception: cpu = platform.processor() or "unknown"
    Path(cfg["paths"]["results"], "x6_env.txt").write_text(f"{platform.platform()}\nCPU: {cpu}\ntorch {torch.__version__}, threads=1\n")
    ck = get_ck(cfg, ds, "arcface", 0); model = copy.deepcopy(ck["model"]).cpu().eval()
    Xtr, Str, ytr, _ = ds.get("b44_train"); protos = class_prototypes(embed(ck["model"], Xtr, Str), ytr, classes); P = torch.as_tensor(protos)
    raws = ds.raw[ds.idx("b45_eval")][: l["n_flows"] + l["warmup"]]; tau = 1e9
    traced = torch.jit.trace(model, (torch.zeros(1, 30, 3), torch.zeros(1, 16)))
    res = {"eager": ([], [], [], []), "jit": ([], [], [], [])}
    for i, raw in enumerate(raws):
        for name, net in (("eager", model), ("jit", traced)):
            t0 = time.perf_counter_ns(); x, st = apply_scaler(raw[None], ds.sc); t1 = time.perf_counter_ns()
            with torch.inference_mode():
                z = net(torch.from_numpy(x), torch.from_numpy(st)); t2 = time.perf_counter_ns()
                d = torch.cdist(z, P); lab = int(d.argmin()); ok = bool(d.min() <= tau); t3 = time.perf_counter_ns()
            if i >= l["warmup"]:
                for lst, v in zip(res[name], (t1 - t0, t2 - t1, t3 - t2, t3 - t0)): lst.append(v / 1e6)
    rows = []; raw_out = {}
    for name, (pre, emb, dec, tot) in res.items():
        tot = np.array(tot); raw_out[name] = tot
        rows += R(exp, name, "per_flow_b1", 0, median_ms=np.median(tot), p95_ms=np.percentile(tot, 95), p99_ms=np.percentile(tot, 99),
                  pre_median_ms=np.median(pre), embed_median_ms=np.median(emb), decide_median_ms=np.median(dec), throughput_fps=1000 / np.mean(tot))
    X = torch.as_tensor(ds.X[ds.idx("b45_eval")][:256]); S = torch.as_tensor(ds.S[ds.idx("b45_eval")][:256])
    with torch.inference_mode():
        model(X, S); t0 = time.perf_counter(); [model(X, S) for _ in range(5)]; dt = (time.perf_counter() - t0) / 5
    rows += R(exp, "eager", "batch256", 0, throughput_fps=256 / dt)
    # cost of the drift monitor, amortised per flow (one MMD check per 500-flow batch)
    zb = embed(ck["model"], *ds.get("b45_stream")[:2])[:500]; zr = embed(ck["model"], *ds.get("b44_val")[:2])[:600]
    sg = median_sigma(zr, np.random.default_rng(0)); t0 = time.perf_counter(); mmd_perm_test(zr, zb, sg, 20, np.random.default_rng(0)); dm = time.perf_counter() - t0
    rows += R(exp, "monitor", "per_flow_amortised", 0, ms=dm / len(zb) * 1e3)
    rows += R(exp, "model", "size", 0, params=n_params(model), size_mb=n_params(model) * 4 / 1e6, process_rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
    log_rows(cfg, exp, rows); np.savez(Path(cfg["paths"]["results"]) / "x6_raw.npz", **raw_out)
    print("[x6]", {r["metric"]: round(r["value"], 3) for r in rows if r["method"] == "eager" and r["setting"] == "per_flow_b1"})


# ===================================== ABLATIONS ==================================================
def cmd_ablate(cfg, ds, which=("a1", "a2", "a5", "a6")):
    nv = list(ds.novel_ids); pools = novel_pools(ds); f = cfg["fewshot"]; o = cfg["openset"]; nb = ds.n_base; classes = np.arange(nb)
    Xtr, Str, ytr, _ = ds.get("b44_train"); Xva, Sva, yva, _ = ds.get("b44_val")
    if "a1" in which:                                                 # backbone / pre-training objective
        exp = "a1"; reset_results(cfg, exp)
        for s in seeds_of(cfg):
            rng = np.random.default_rng(1100 + s); rows = []
            for name, loss in (("arcface", "arcface"), ("cross_entropy", "ce"), ("triplet", "triplet"), ("random_init", "random")):
                ck = get_ck(cfg, ds, loss, s); E = {k: embed(ck["model"], *v[:2]) for k, v in pools.items()}
                a, _ = episodic_eval(E["tr"], pools["tr"][2], E["te"], pools["te"][2], nv, 5, f["n_way"], f["n_query"], f["episodes"], rng)
                b, _ = episodic_eval(E["tr"], pools["tr"][2], E["te"], pools["te"][2], nv, 5, None, 0, max(5, f["episodes"] // 20), rng)
                pr = class_prototypes(embed(ck["model"], Xtr, Str), ytr, classes); Zk = embed(ck["model"], *ds.get("b44_test")[:2])
                Zu = np.concatenate([E["tr"], E["te"]]); _, dk, _ = proto_predict(Zk, pr, classes); _, du, _ = proto_predict(Zu, pr, classes)
                ik, iu = mixed_sample(Zk, None, Zu, 0.3, rng)
                uk, uu = _arc_unknown(Zk, pr, cfg["train"]["arcface_s"]), _arc_unknown(Zu, pr, cfg["train"]["arcface_s"])
                rows += R(exp, name, "fewshot", s, f1_5way_k5=a, f1_all_k5=b, auroc_u30_dist=openset_metrics(dk[ik], du[iu])["auroc"],
                          auroc_u30_protomsp=openset_metrics(uk[ik], uu[iu])["auroc"])
            log_rows(cfg, exp, rows); print(f"[a1] seed {s} done")
    if "a2" in which:                                                 # adaptation mechanism (run on the injected-drift stream: the natural stream triggers no updates)
        exp = "a2"; reset_results(cfg, exp); store = dict(batches=[], weeks=[])
        for s in seeds_of(cfg):
            ck = get_ck(cfg, ds, "arcface", s)
            for adapt in ("lora", "full", "last"):
                rows, wk, summ = run_stream(cfg, ds, ck, s, mode="full", adapt=adapt, inject=True); log_stream(cfg, exp, f"adapt_{adapt}", "stream", s, rows, wk, summ, store)
            print(f"[a2] seed {s} done")
    if "a5" in which:                                                 # active query strategy x label budget
        exp = "a5"; reset_results(cfg, exp); store = dict(batches=[], weeks=[])
        for s in seeds_of(cfg):
            ck = get_ck(cfg, ds, "arcface", s)
            for M in (25, 50, 100, 200):
                c2 = copy.deepcopy(cfg); c2["drift"]["query_m"] = M
                for q in ("entropy", "random"):
                    rows, wk, summ = run_stream(c2, ds, ck, s, mode="full", query=q, inject=True); log_stream(cfg, exp, f"query_{q}", f"M{M}", s, rows, wk, summ, store)
            print(f"[a5] seed {s} done")
    if "a6" in which:                                                 # jitter augmentation + LoRA rank sensitivity
        exp = "a6"; reset_results(cfg, exp); store = dict(batches=[], weeks=[])
        for s in seeds_of(cfg):
            rng = np.random.default_rng(1300 + s); rows = []
            res = train_backbone(cfg, (Xtr, Str, ytr), (Xva, Sva, yva), nb, "arcface", s, jitter=False)
            for name, ck in (("jitter_on", get_ck(cfg, ds, "arcface", s)), ("jitter_off", res)):
                pr = class_prototypes(embed(ck["model"], Xtr, Str), ytr, classes); out = {}
                for w in (45, 46, 47):
                    X, S, y, _ = ds.get(f"b{w}_eval"); out[f"f1_w{w}"] = macro_f1(y, proto_predict(embed(ck["model"], X, S), pr, classes)[0], list(classes))
                X, S, y, _ = ds.get("b44_test"); Xp = X.copy(); m = (Xp[..., 1] < 0) & (Xp[..., 0] > 0)             # server-size perturbation +-10%
                Xp[..., 0] = np.where(m, np.clip(Xp[..., 0] * (1 + 0.1 * rng.choice([-1, 1], Xp.shape[:2])), 0, 1), Xp[..., 0])
                out["f1_server_perturbed"] = macro_f1(y, proto_predict(embed(ck["model"], Xp, S), pr, classes)[0], list(classes))
                E = {k: embed(ck["model"], *v[:2]) for k, v in pools.items()}
                out["f1_5way_k5"] = episodic_eval(E["tr"], pools["tr"][2], E["te"], pools["te"][2], nv, 5, f["n_way"], f["n_query"], f["episodes"], rng)[0]
                rows += R(exp, name, "robustness", s, **out)
            log_rows(cfg, exp, rows)
            ck = get_ck(cfg, ds, "arcface", s)
            for r in (2, 4, 8):
                c2 = copy.deepcopy(cfg); c2["drift"]["lora_rank"] = r; c2["drift"]["lora_alpha"] = 2 * r
                rr, wk, summ = run_stream(c2, ds, ck, s, mode="full", inject=True); log_stream(cfg, exp, f"lora_r{r}", "stream", s, rr, wk, summ, store)
            print(f"[a6] seed {s} done")


# ===================================== ERROR ANALYSIS (Phase 2, Step 11) ==============================
def cmd_analyze(cfg, ds):
    rd = Path(cfg["paths"]["results"]); classes = np.arange(ds.n_base); ar = get_ck(cfg, ds, "arcface", 0); rows = []
    Xtr, Str, ytr, _ = ds.get("b44_train"); pr = class_prototypes(embed(ar["model"], Xtr, Str), ytr, classes)
    for sp in ("b44_test", "b45_eval"):
        X, S, y, ii = ds.get(sp); pred = proto_predict(embed(ar["model"], X, S), pr, classes)[0]
        cm = confusion_matrix(y, pred, labels=classes); off = cm.copy(); np.fill_diagonal(off, 0)
        top = np.dstack(np.unravel_index(np.argsort(-off.ravel())[:10], off.shape))[0]
        rows += [dict(analysis="confusion_pair", split=sp, a=ds.man["base"][i], b=ds.man["base"][j], value=int(off[i, j])) for i, j in top]
        np.save(rd / f"confusion_{sp}.npy", cm)
        bins = [(0, 10), (10, 30), (30, 100), (100, 1e9)]                       # total packets in the flow (mice -> elephants)
        for lo, hi in bins:
            m = (ds.pkts[ii] >= lo) & (ds.pkts[ii] < hi)
            if m.sum() >= 30: rows.append(dict(analysis="flow_length", split=sp, a=f"{int(lo)}-{int(min(hi, 1e6))} pkts", b=int(m.sum()), value=macro_f1(y[m], pred[m], list(np.unique(y[m])))))
        base = macro_f1(y, pred, list(classes))
        for ch, name in enumerate(("size", "direction", "iat")):               # channel occlusion (attribution proxy)
            Xo = X.copy(); Xo[..., ch] = 0; rows.append(dict(analysis="occlusion", split=sp, a=name, b="", value=base - macro_f1(y, proto_predict(embed(ar["model"], Xo, S), pr, classes)[0], list(classes))))
        So = S.copy(); So[:] = 0; rows.append(dict(analysis="occlusion", split=sp, a="flow_stats_branch", b="", value=base - macro_f1(y, proto_predict(embed(ar["model"], X, So), pr, classes)[0], list(classes))))
        for lo, hi in ((0, 5), (5, 15), (15, 30)):                              # packet-position occlusion
            Xo = X.copy(); Xo[:, lo:hi, :] = 0; rows.append(dict(analysis="position_occlusion", split=sp, a=f"packets {lo+1}-{hi}", b="", value=base - macro_f1(y, proto_predict(embed(ar["model"], Xo, S), pr, classes)[0], list(classes))))
        rows.append(dict(analysis="reference_f1", split=sp, a="", b="", value=base))
    pd.DataFrame(rows).to_csv(rd / "analysis.csv", index=False); print(pd.DataFrame(rows).groupby("analysis").size())
