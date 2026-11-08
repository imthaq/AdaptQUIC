"""Backbone training (ArcFace / cross-entropy / triplet / random-init) with early stopping."""
import copy
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as F
from .models import Backbone, ArcMargin, LinearHead, triplet_batch_hard
from .utils import seed_all, device


def to_t(*arrs, dev=None):
    dev = dev or device()
    return [torch.as_tensor(a).to(dev) for a in arrs]


def jitter_server(X, amp):
    """Phase 2 View 3: +-amp random scaling of server->client packet sizes (training only)."""
    if amp <= 0: return X
    m = (X[..., 1] < 0) & (X[..., 0] > 0)
    f = 1 + (torch.rand_like(X[..., 0]) * 2 - 1) * amp
    X = X.clone(); X[..., 0] = torch.where(m, (X[..., 0] * f).clamp(max=1), X[..., 0])
    return X


def make_backbone(cfg):
    m = cfg["model"]
    return Backbone(m["widths"], m["embed_dim"], m["n_stats"]).to(device())


def train_backbone(cfg, tr, va, n_cls, loss="arcface", seed=0, jitter=True, verbose=False):
    """tr/va = (X, S, y) numpy arrays. loss in {arcface, ce, triplet, random}. Returns dict(model, head, history)."""
    t = cfg["train"]; dev = device(); seed_all(seed)
    model = make_backbone(cfg)
    if loss == "random":
        model.eval(); return dict(model=model, head=None, history=[])
    head = (ArcMargin(n_cls, cfg["model"]["embed_dim"], t["arcface_s"], t["arcface_m"]) if loss == "arcface"
            else LinearHead(n_cls, cfg["model"]["embed_dim"]) if loss == "ce" else None)
    if head is not None: head = head.to(dev)
    params = list(model.parameters()) + (list(head.parameters()) if head is not None else [])
    opt = torch.optim.AdamW(params, lr=t["lr"], weight_decay=t["wd"])
    Xt, St, yt = to_t(*tr, dev=dev); Xv, Sv, yv = to_t(*va, dev=dev)
    n, bs = len(yt), t["batch"]
    steps = t["epochs"] * max(1, n // bs)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=t["lr"], total_steps=steps)
    best, best_state, bad, hist = 1e9, None, 0, []

    def lossfn(z, y):
        if loss == "triplet": return triplet_batch_hard(z, y, t["triplet_margin"]), None
        return head(z, y)

    for ep in range(t["epochs"]):
        model.train(); perm = torch.randperm(n, device=dev); tl = 0; k = 0
        for i in range(0, n - bs + 1 if n >= bs else 1, bs):
            b = perm[i:i + bs]
            X = jitter_server(Xt[b], t["jitter"]) if jitter else Xt[b]
            z = model(X, St[b]); l, _ = lossfn(z, yt[b])
            opt.zero_grad(); l.backward(); opt.step()
            try: sched.step()
            except Exception: pass
            tl += l.item(); k += 1
        model.eval(); vl = 0; vacc = 0; vn = 0
        with torch.no_grad():
            for i in range(0, len(yv), 2048):
                z = model(Xv[i:i + 2048], Sv[i:i + 2048]); l, lg = lossfn(z, yv[i:i + 2048])
                vl += l.item() * len(z); vn += len(z)
                if lg is not None: vacc += (lg.argmax(1) == yv[i:i + 2048]).sum().item()
        vl /= vn; hist.append(dict(epoch=ep, train_loss=tl / max(k, 1), val_loss=vl, val_acc=vacc / vn if loss != "triplet" else float("nan")))
        if verbose: print(hist[-1])
        if vl < best - 1e-4:
            best, bad = vl, 0
            best_state = (copy.deepcopy(model.state_dict()), copy.deepcopy(head.state_dict()) if head is not None else None)
        else:
            bad += 1
            if bad >= t["patience"]: break
    model.load_state_dict(best_state[0])
    if head is not None: head.load_state_dict(best_state[1])
    model.eval()
    return dict(model=model, head=head, history=hist)


def save_ckpt(path, res):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    torch.save(dict(model=res["model"].state_dict(), head=res["head"].state_dict() if res["head"] is not None else None,
                    history=res["history"]), path)


def load_ckpt(cfg, path, n_cls, loss):
    ck = torch.load(path, map_location=device())
    model = make_backbone(cfg); model.load_state_dict(ck["model"]); model.eval()
    head = None
    if ck["head"] is not None:
        t = cfg["train"]
        head = (ArcMargin(n_cls, cfg["model"]["embed_dim"], t["arcface_s"], t["arcface_m"]) if loss == "arcface"
                else LinearHead(n_cls, cfg["model"]["embed_dim"])).to(device())
        head.load_state_dict(ck["head"])
    return dict(model=model, head=head, history=ck["history"])


@torch.no_grad()
def embed(model, X, S, bs=4096):
    model.eval(); dev = next(model.parameters()).device; out = []
    for i in range(0, len(X), bs):
        out.append(model(torch.as_tensor(X[i:i + bs]).to(dev), torch.as_tensor(S[i:i + bs]).to(dev)).cpu())
    return torch.cat(out).numpy()
