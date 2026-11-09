"""Closed-set baselines (Phase 2, Step 6): MLP (E4), 1D-CNN on 16 stats (E9), Random Forest (Tong et al.)."""
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn.ensemble import RandomForestClassifier
from .utils import seed_all, device


class MLPClf(nn.Module):
    def __init__(self, din, n_cls):
        super().__init__(); self.net = nn.Sequential(nn.Linear(din, 512), nn.ReLU(), nn.Dropout(0.2), nn.Linear(512, 256), nn.ReLU(), nn.Linear(256, n_cls))

    def forward(self, x): return self.net(x)


class CNN16(nn.Module):
    """E9-style compact 1D-CNN over the 16-feature vector (treated as a length-16 signal)."""
    def __init__(self, n_cls):
        super().__init__()
        self.c = nn.Sequential(nn.Conv1d(1, 32, 3, padding=1), nn.ReLU(), nn.Conv1d(32, 64, 3, padding=1), nn.ReLU(), nn.AdaptiveMaxPool1d(4))
        self.f = nn.Sequential(nn.Flatten(), nn.Linear(256, 128), nn.ReLU(), nn.Linear(128, n_cls))

    def forward(self, x): return self.f(self.c(x.unsqueeze(1)))


def fit_torch_clf(kind, Ftr, ytr, Fva, yva, n_cls, seed, epochs=20, bs=512, lr=2e-3):
    seed_all(seed); dev = device()
    net = (MLPClf(Ftr.shape[1], n_cls) if kind == "mlp" else CNN16(n_cls)).to(dev)
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=1e-4)
    Xt, yt = torch.as_tensor(Ftr).to(dev), torch.as_tensor(ytr).to(dev); Xv, yv = torch.as_tensor(Fva).to(dev), torch.as_tensor(yva).to(dev)
    best, state, bad = 1e9, None, 0
    for ep in range(epochs):
        net.train(); perm = torch.randperm(len(yt), device=dev)
        for i in range(0, len(yt), bs):
            b = perm[i:i + bs]; l = F.cross_entropy(net(Xt[b]), yt[b]); opt.zero_grad(); l.backward(); opt.step()
        net.eval()
        with torch.no_grad(): vl = F.cross_entropy(net(Xv), yv).item()
        if vl < best - 1e-4: best, bad, state = vl, 0, {k: v.clone() for k, v in net.state_dict().items()}
        else:
            bad += 1
            if bad >= 4: break
    net.load_state_dict(state); net.eval(); return net


@torch.no_grad()
def predict_torch(net, Fx):
    dev = next(net.parameters()).device
    return net(torch.as_tensor(Fx).to(dev)).argmax(1).cpu().numpy()


def fit_rf(Ftr, ytr, seed, n=200):
    return RandomForestClassifier(n_estimators=n, n_jobs=-1, random_state=seed).fit(Ftr, ytr)
