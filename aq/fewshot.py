"""M2 prototypical few-shot head, M3 distance-calibrated open-set gate, and few-shot/open-set baselines."""
import copy
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from .metrics import macro_f1, openset_metrics
from .train import embed
from .utils import device


# ------------------------------- prototypes / gate ------------------------------------------------
def class_prototypes(Z, y, classes):
    return np.stack([Z[y == c].mean(0) for c in classes])


def proto_predict(Z, protos, classes):
    d = torch.cdist(torch.as_tensor(Z), torch.as_tensor(protos)).numpy()
    return np.asarray(classes)[d.argmin(1)], d.min(1), d


def calibrate_tau(dist_val_known, tpr=0.95):
    """M3: tau_open = 95th percentile of nearest-prototype distance on validation KNOWN flows (95% TPR)."""
    return float(np.quantile(dist_val_known, tpr))


# ------------------------------- episodic few-shot evaluation ---------------------------------------
def _f1(y, p, labels):
    """Fast macro-F1 over a known label set (no sklearn overhead inside the episode loop)."""
    f = []
    for c in labels:
        tp = np.sum((y == c) & (p == c)); fp = np.sum((y != c) & (p == c)); fn = np.sum((y == c) & (p != c))
        f.append(0.0 if tp == 0 else 2 * tp / (2 * tp + fp + fn))
    return float(np.mean(f))


def episodic_eval(Z_sup_pool, y_sup_pool, Z_qry_pool, y_qry_pool, classes, k, n_way, n_query, episodes, rng):
    """n_way=None -> all classes (22-way) with ALL query flows. Returns mean macro-F1 and accuracy over episodes."""
    f1s, accs = [], []
    by_s = {c: np.where(y_sup_pool == c)[0] for c in classes}; by_q = {c: np.where(y_qry_pool == c)[0] for c in classes}
    for _ in range(episodes):
        cs = list(classes) if n_way is None else list(rng.choice(classes, n_way, replace=False))
        protos, qz, qy = [], [], []
        for c in cs:
            s = rng.choice(by_s[c], min(k, len(by_s[c])), replace=False); protos.append(Z_sup_pool[s].mean(0))
            q = by_q[c] if n_way is None else rng.choice(by_q[c], min(n_query, len(by_q[c])), replace=False)
            qz.append(Z_qry_pool[q]); qy.append(np.full(len(q), c))
        qz = np.concatenate(qz); qy = np.concatenate(qy)
        pred = np.asarray(cs)[torch.cdist(torch.as_tensor(qz), torch.as_tensor(np.stack(protos))).numpy().argmin(1)]
        f1s.append(_f1(qy, pred, cs)); accs.append(float((pred == qy).mean()))
    return float(np.mean(f1s)), float(np.mean(accs))


# ------------------------------- baselines -------------------------------------------------------
def raw_features(X, S):
    """Un-learned representation used by ProtoNet-raw: standardised 16 stats + flattened normalised sequence."""
    return np.concatenate([S, X.reshape(len(X), -1)], 1).astype(np.float32)


class MLPEmbed(nn.Module):
    def __init__(self, din, dim=128):
        super().__init__(); self.net = nn.Sequential(nn.Linear(din, 256), nn.ReLU(), nn.Linear(256, dim))

    def forward(self, x):
        return self.net(x)


def train_protonet_mlp(cfg, F_tr, y_tr, seed, steps=None, n_way=20, k=5, q=10):
    """Standard Prototypical Network on raw features trained episodically on BASE classes."""
    steps = steps or cfg["fewshot"]["protonet_steps"]; dev = device()
    g = torch.Generator().manual_seed(seed); rng = np.random.default_rng(seed)
    net = MLPEmbed(F_tr.shape[1]).to(dev); opt = torch.optim.Adam(net.parameters(), 1e-3)
    Ft = torch.as_tensor(F_tr).to(dev); classes = np.unique(y_tr); by = {c: np.where(y_tr == c)[0] for c in classes}
    way = min(n_way, len(classes))
    for _ in range(steps):
        cs = rng.choice(classes, way, replace=False); sidx, qidx = [], []
        for c in cs:
            s = rng.choice(by[c], k + q, replace=len(by[c]) < k + q); sidx.append(s[:k]); qidx.append(s[k:])
        zs = net(Ft[np.concatenate(sidx)]).view(way, k, -1).mean(1); zq = net(Ft[np.concatenate(qidx)])
        lab = torch.arange(way, device=dev).repeat_interleave(q)
        loss = F.cross_entropy(-torch.cdist(zq, zs) ** 2, lab); opt.zero_grad(); loss.backward(); opt.step()
    net.eval(); return net


@torch.no_grad()
def mlp_embed(net, Fx):
    dev = next(net.parameters()).device
    return net(torch.as_tensor(Fx).to(dev)).cpu().numpy()


def finetune_episode(cfg, model, sup, qry, classes, steps, seed):
    """Full-fine-tuning baseline: copy backbone, cosine head initialised from support prototypes, update ALL weights."""
    dev = device(); torch.manual_seed(seed)
    m = copy.deepcopy(model); m.train()
    for mod in m.modules():
        if isinstance(mod, nn.BatchNorm1d): mod.eval()
    (Xs, Ss, ys), (Xq, Sq, yq) = sup, qry
    cmap = {c: i for i, c in enumerate(classes)}; ys_i = torch.as_tensor([cmap[c] for c in ys]).to(dev)
    with torch.no_grad():
        zs = m(torch.as_tensor(Xs).to(dev), torch.as_tensor(Ss).to(dev))
        W = torch.stack([zs[ys_i == i].mean(0) for i in range(len(classes))])
    W = nn.Parameter(F.normalize(W)); opt = torch.optim.Adam(list(m.parameters()) + [W], 1e-4)
    Xs_t, Ss_t = torch.as_tensor(Xs).to(dev), torch.as_tensor(Ss).to(dev)
    for _ in range(steps):
        lg = 30 * F.linear(m(Xs_t, Ss_t), F.normalize(W)); loss = F.cross_entropy(lg, ys_i)
        opt.zero_grad(); loss.backward(); opt.step()
    m.eval()
    with torch.no_grad():
        lg = F.linear(m(torch.as_tensor(Xq).to(dev), torch.as_tensor(Sq).to(dev)), F.normalize(W))
    pred = np.asarray(classes)[lg.argmax(1).cpu().numpy()]
    return macro_f1(yq, pred, classes), float((pred == yq).mean())
