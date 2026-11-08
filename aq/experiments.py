"""Experiments X1-X6, ablations A1-A6 and error analysis. Every function appends long-format rows to results/<exp>.csv."""
import copy, time, resource
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier

from .data import apply_scaler, flow_stats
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
