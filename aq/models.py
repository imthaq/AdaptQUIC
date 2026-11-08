"""M1: 1D-ResNet backbone (+ stats branch), ArcFace head, LoRA adapters."""
import math
import torch
import torch.nn as nn
import torch.nn.functional as F


class Block(nn.Module):
    def __init__(self, cin, cout, stride=1):
        super().__init__()
        self.c1 = nn.Conv1d(cin, cout, 3, stride, 1, bias=False); self.b1 = nn.BatchNorm1d(cout)
        self.c2 = nn.Conv1d(cout, cout, 3, 1, 1, bias=False); self.b2 = nn.BatchNorm1d(cout)
        self.sc = None
        if stride != 1 or cin != cout:
            self.sc = nn.Sequential(nn.Conv1d(cin, cout, 1, stride, bias=False), nn.BatchNorm1d(cout))

    def forward(self, x):
        y = F.relu(self.b1(self.c1(x)))
        y = self.b2(self.c2(y))
        return F.relu(y + (x if self.sc is None else self.sc(x)))


class Backbone(nn.Module):
    """Input: seq (B,30,3) = [size/MTU, direction, scaled log-IAT]  +  stats (B,16).  Output: L2-normalised z in R^256 (~1M params)."""
    def __init__(self, widths=(64, 128, 256), embed_dim=256, n_stats=16):
        super().__init__()
        w1, w2, w3 = widths
        self.stem = nn.Sequential(nn.Conv1d(3, w1, 5, 1, 2, bias=False), nn.BatchNorm1d(w1), nn.ReLU())
        self.layers = nn.Sequential(Block(w1, w1), Block(w1, w2, 2), Block(w2, w3, 2), Block(w3, w3))
        self.stat = nn.Sequential(nn.Linear(n_stats, 64), nn.ReLU())
        self.fc = nn.Linear(w3 + 64, embed_dim)
        self.embed_dim = embed_dim

    def features(self, seq, stat):
        h = self.layers(self.stem(seq.transpose(1, 2))).mean(-1)
        return self.fc(torch.cat([h, self.stat(stat)], 1))

    def forward(self, seq, stat):
        return F.normalize(self.features(seq, stat), dim=1)


class ArcMargin(nn.Module):
    """Additive angular margin (ArcFace) classification head; weight rows double as class centres."""
    def __init__(self, n_cls, dim, s=30.0, m=0.3):
        super().__init__()
        self.W = nn.Parameter(torch.empty(n_cls, dim)); nn.init.xavier_uniform_(self.W)
        self.s, self.m = s, m

    def cos(self, z):
        return F.linear(z, F.normalize(self.W))

    def forward(self, z, y):
        cos = self.cos(z).clamp(-1 + 1e-6, 1 - 1e-6)
        phi = torch.cos(torch.acos(cos) + self.m)
        phi = torch.where(cos > math.cos(math.pi - self.m), phi, cos - math.sin(math.pi - self.m) * self.m)
        onehot = F.one_hot(y, cos.shape[1]).bool()
        logits = self.s * torch.where(onehot, phi, cos)
        return F.cross_entropy(logits, y), self.s * cos


class LinearHead(nn.Module):
    def __init__(self, n_cls, dim):
        super().__init__(); self.fc = nn.Linear(dim, n_cls)

    def forward(self, z, y):
        lg = self.fc(z)
        return F.cross_entropy(lg, y), lg


def triplet_batch_hard(z, y, margin=0.3):
    d = 1 - z @ z.t()
    same = y[:, None] == y[None, :]
    eye = torch.eye(len(y), dtype=torch.bool, device=z.device)
    pos = (d.masked_fill(~same | eye, -1)).max(1).values
    neg = (d.masked_fill(same, 9)).min(1).values
    has = (same & ~eye).any(1)
    return F.relu(pos - neg + margin)[has].mean() if has.any() else z.sum() * 0


# ------------------------------- LoRA (Phase 2, Module M1) -------------------------------------
class LoRAConv1d(nn.Module):
    """W = W0 + BA with W0 frozen: A = conv(in->r, same kernel), B = 1x1 conv(r->out) initialised at 0."""
    def __init__(self, base: nn.Conv1d, r=4, alpha=8):
        super().__init__()
        self.base = base
        self.A = nn.Conv1d(base.in_channels, r, base.kernel_size, base.stride, base.padding, bias=False)
        self.B = nn.Conv1d(r, base.out_channels, 1, bias=False)
        nn.init.kaiming_uniform_(self.A.weight, a=math.sqrt(5)); nn.init.zeros_(self.B.weight)
        self.scale = alpha / r

    def forward(self, x):
        return self.base(x) + self.scale * self.B(self.A(x))


def inject_lora(model, r=4, alpha=8):
    """Replace every Conv1d with kernel>=3 by a LoRA-wrapped copy. Returns the list of trainable LoRA parameters."""
    for name, mod in list(model.named_modules()):
        for cname, child in list(mod.named_children()):
            if isinstance(child, nn.Conv1d) and child.kernel_size[0] >= 3:
                setattr(mod, cname, LoRAConv1d(child, r, alpha))
    return [p for n, p in model.named_parameters() if ".A." in n or ".B." in n]


def set_trainable(model, mode, lora_params=None):
    """mode: 'lora' (only adapters) | 'full' (everything) | 'last' (only the final projection layer fc)."""
    for p in model.parameters():
        p.requires_grad = False
    if mode == "lora":
        for p in lora_params:
            p.requires_grad = True
        trainable = list(lora_params)
    elif mode == "full":
        for p in model.parameters(): p.requires_grad = True
        trainable = list(model.parameters())
    elif mode == "last":
        for p in model.fc.parameters(): p.requires_grad = True
        trainable = list(model.fc.parameters())
    else:
        raise ValueError(mode)
    return trainable


def n_params(m, trainable_only=False):
    return sum(p.numel() for p in m.parameters() if (p.requires_grad or not trainable_only))
