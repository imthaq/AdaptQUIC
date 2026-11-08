"""CESNET-QUIC22 extraction, preprocessing, class selection and split construction."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

L = 30  # packets per flow (PPI length in CESNET-QUIC22)

# ----------------------------------------------------------------------------------------------
# 1. Extraction from cesnet-datazoo  (one .npz per week, RAW values, channels = size, dir, ipt_ms)
# ----------------------------------------------------------------------------------------------
def extract_week(cfg, week):
    from cesnet_datazoo.datasets import CESNET_QUIC22
    from cesnet_datazoo.config import DatasetConfig, AppSelection
    d = cfg["data"]
    dataset = CESNET_QUIC22(cfg["paths"]["raw"], size=d["size"])
    dcfg = DatasetConfig(dataset=dataset, apps_selection=AppSelection.ALL_KNOWN,
                         train_period_name=f"W-2022-{week}", need_val_set=False, need_test_set=False,
                         train_size=d["samples_per_week"], return_other_fields=True,
                         train_workers=0, random_state=cfg["seed"])
    dataset.set_dataset_config_and_initialize(dcfg)
    df = dataset.get_train_df(flatten_ppi=True)           # sequential (time) order
    ipt = df[[f"IPT_{i}" for i in range(1, L + 1)]].to_numpy(np.float32)
    dr = df[[f"DIR_{i}" for i in range(1, L + 1)]].to_numpy(np.float32)
    sz = df[[f"SIZE_{i}" for i in range(1, L + 1)]].to_numpy(np.float32)
    seq = np.stack([sz, dr, ipt], axis=-1)                 # (N, 30, 3)
    out = dict(seq=seq, app=df["APP"].astype(str).to_numpy(),
               qver=df["QUIC_VERSION"].astype(str).to_numpy(),
               tpos=np.arange(len(df), dtype=np.float32) / len(df),
               pkts=(df["PACKETS"] + df["PACKETS_REV"]).to_numpy(np.float32))
    p = Path(cfg["paths"]["processed"]) / f"week_{week}.npz"
    np.savez_compressed(p, **out)
    return p, {k: v.shape for k, v in out.items()}


def make_synthetic(cfg, n_classes=24, n_per_class=400, seed=0):
    """Tiny fake dataset with the same layout as the real one, for smoke-testing the pipeline."""
    rng = np.random.default_rng(seed)
    protos = []
    for c in range(n_classes):
        protos.append(dict(sz=rng.uniform(80, 1300, 6), up=rng.uniform(0.2, 0.7), ipt=rng.uniform(0.2, 3.0)))
    for w in cfg["data"]["weeks"]:
        seqs, apps, qv, tp, pk = [], [], [], [], []
        for c, pr in enumerate(protos):
            n = n_per_class if rng.random() > 0.1 else n_per_class // 2
            sz = np.zeros((n, L), np.float32); dr = np.zeros((n, L), np.float32); ipt = np.zeros((n, L), np.float32)
            for i in range(n):
                ln = rng.integers(8, L + 1)
                d = np.where(rng.random(ln) < pr["up"], 1.0, -1.0)
                base = pr["sz"][rng.integers(0, 6, ln)] * (1.0 + 0.1 * rng.standard_normal(ln))
                base = np.clip(base, 40, 1472)
                if w >= 45:                       # synthetic drift: server packets shrink, timing stretches
                    base = np.where(d < 0, base * (0.85 if w == 45 else 0.8), base)
                t = rng.exponential(pr["ipt"] * (1.6 if w >= 45 else 1.0), ln)
                sz[i, :ln] = base; dr[i, :ln] = d; ipt[i, :ln] = t
            seqs.append(np.stack([sz, dr, ipt], -1)); apps += [f"app{c:02d}"] * n
            qv += list(rng.choice(["0x1", "0xff00001d", "0x6b3343cf"], n, p=[0.8, 0.15, 0.05])); tp.append(rng.random(n))
            pk.append((sz > 0).sum(1) * rng.integers(1, 20, n))
        seq = np.concatenate(seqs); app = np.array(apps); qver = np.array(qv); tpos = np.concatenate(tp).astype(np.float32)
        pkts = np.concatenate(pk).astype(np.float32); o = np.argsort(tpos)
        np.savez_compressed(Path(cfg["paths"]["processed"]) / f"week_{w}.npz", seq=seq[o], app=app[o], qver=qver[o], tpos=tpos[o], pkts=pkts[o])

# ----------------------------------------------------------------------------------------------
# 2. Features
# ----------------------------------------------------------------------------------------------
STAT_NAMES = ["n_pkts", "duration_ms", "mean_size_up", "mean_size_down", "std_size_up", "std_size_down", "max_size",
              "min_size", "frac_pkts_up", "frac_bytes_up", "mean_ipt", "std_ipt", "median_ipt", "max_ipt",
              "n_dir_changes", "mean_size"]
_LOG_IDX = [0, 1, 10, 11, 12, 13]


def flow_stats(seq):
    """16 flow-level statistics (E9-style) computed from the first-30-packet sequence. seq: (N,30,3) raw."""
    sz, dr, ipt = seq[..., 0], seq[..., 1], seq[..., 2]
    valid = sz > 0
    up, dn = valid & (dr > 0), valid & (dr < 0)
    n = valid.sum(1).clip(min=1)

    def mean_where(x, m):
        return (x * m).sum(1) / m.sum(1).clip(min=1)

    def std_where(x, m):
        mu = mean_where(x, m)[:, None]
        return np.sqrt((((x - mu) ** 2) * m).sum(1) / m.sum(1).clip(min=1))

    big = np.where(valid, sz, np.inf).min(1)
    big[~np.isfinite(big)] = 0
    ipt_v = np.where(valid, ipt, np.nan)
    with np.errstate(all="ignore"):
        med = np.nan_to_num(np.nanmedian(ipt_v, axis=1))
    flips = ((dr[:, 1:] * dr[:, :-1] < 0) & valid[:, 1:] & valid[:, :-1]).sum(1)
    tot = (sz * valid).sum(1).clip(min=1)
    out = np.stack([n, (ipt * valid).sum(1), mean_where(sz, up), mean_where(sz, dn), std_where(sz, up), std_where(sz, dn),
                    (sz * valid).max(1), big, up.sum(1) / n, (sz * up).sum(1) / tot, mean_where(ipt, valid),
                    std_where(ipt, valid), med, (ipt * valid).max(1), flips, tot / n], axis=1).astype(np.float32)
    out[:, _LOG_IDX] = np.log1p(out[:, _LOG_IDX])
    return out


def fit_scaler(seq_tr, mtu=1500):
    ipt_values = seq_tr[..., 2][seq_tr[..., 0] > 0]
    ipt = np.log1p(np.clip(ipt_values, 0, None))
    st = flow_stats(seq_tr)
    return dict(ipt_max=float(np.percentile(ipt, 99.9)) if ipt.size else 1.0, mtu=float(mtu),
                st_mean=st.mean(0), st_std=st.std(0) + 1e-6)


def apply_scaler(seq, sc):
    """Return X_seq (N,30,3) = [size/MTU, direction(+-1), scaled log-IAT] and standardised 16 stats."""
    valid = seq[..., 0] > 0
    size = np.clip(seq[..., 0] / sc["mtu"], 0, 1)
    ipt = np.clip(np.log1p(np.clip(seq[..., 2], 0, None)) / sc["ipt_max"], 0, 1) * valid
    x = np.stack([size, seq[..., 1] * valid, ipt], -1).astype(np.float32)
    st = ((flow_stats(seq) - sc["st_mean"]) / sc["st_std"]).astype(np.float32)
    return x, st


def save_scaler(sc, path):
    np.savez(path, **sc)


def load_scaler(path):
    z = np.load(path)
    return {k: (z[k] if z[k].ndim else float(z[k])) for k in z.files}

# ----------------------------------------------------------------------------------------------
# 3. Dataset construction: class selection, base/novel partition, per-class caps, split codes
# ----------------------------------------------------------------------------------------------
def build_dataset(cfg):
    d = cfg["data"]; rng = np.random.default_rng(d["split_seed"])
    proc = Path(cfg["paths"]["processed"])
    wk = {}
    for w in d["weeks"]:
        z = np.load(proc / f"week_{w}.npz", allow_pickle=True)
        seq = z["seq"]
        app = z["app"]
        qver = np.array([
            int(x, 0) if isinstance(x, (str, np.str_)) else int(x)
            for x in z["qver"]
        ], dtype=np.int64)
        tpos = z["tpos"]
        pkts = z["pkts"]
        keep = ((seq[..., 0] > 0).sum(1) >= d["min_ppi_len"]) & (np.char.find(app.astype(str), "background") < 0)
        wk[w] = dict(seq=seq[keep], app=app[keep], qver=qver[keep], tpos=tpos[keep], pkts=pkts[keep])
    # --- class selection (frequency + presence in every later week) ---
    cnt = {w: pd.Series(wk[w]["app"]).value_counts() for w in wk}
    ok = cnt[d["weeks"][0]][cnt[d["weeks"][0]] >= d["min_w44"]].index
    for w in d["weeks"][1:]:
        ok = [a for a in ok if cnt[w].get(a, 0) >= d["min_other"]]
    classes = sorted(ok)
    n_novel = min(d["n_novel"], len(classes) - 1)
    perm = rng.permutation(len(classes))
    novel_names = sorted(classes[i] for i in perm[:n_novel])
    base_names = sorted(c for c in classes if c not in novel_names)
    names = base_names + novel_names                      # global id: base first, then novel
    gid = {a: i for i, a in enumerate(names)}
    n_base = len(base_names)

    seqs, ys, wks, spl, qv, tp, pk = [], [], [], [], [], [], []

    def take(w, a, cap, parts, parts_names):
        idx = np.where(wk[w]["app"] == a)[0]
        idx = rng.permutation(idx)[:cap]
        cuts = np.cumsum([int(round(f * len(idx))) for f in parts[:-1]])
        for name, chunk in zip(parts_names, np.split(idx, cuts)):
            seqs.append(wk[w]["seq"][chunk]); ys.append(np.full(len(chunk), gid[a])); wks.append(np.full(len(chunk), w))
            spl.append(np.full(len(chunk), name)); qv.append(wk[w]["qver"][chunk]); tp.append(wk[w]["tpos"][chunk]); pk.append(wk[w]["pkts"][chunk])

    w0 = d["weeks"][0]
    for a in base_names:
        take(w0, a, d["cap_base_w44"], [0.70, 0.15, 0.15], ["b44_train", "b44_val", "b44_test"])
        for w in d["weeks"][1:]:
            take(w, a, d["cap_base_other"], [0.5, 0.5], [f"b{w}_stream", f"b{w}_eval"])
    for a in novel_names:
        take(w0, a, d["cap_novel_w44"], [0.7, 0.3], ["n44_train", "n44_test"])
        for w in d["weeks"][1:]:
            take(w, a, d["cap_novel_other"], [1.0], [f"n{w}"])
    out = dict(seq=np.concatenate(seqs).astype(np.float32), y=np.concatenate(ys).astype(np.int64),
               week=np.concatenate(wks).astype(np.int64), split=np.concatenate(spl), qver=np.concatenate(qv),
               tpos=np.concatenate(tp).astype(np.float32), pkts=np.concatenate(pk).astype(np.float32))
    np.savez_compressed(proc / "dataset.npz", **out)
    sc = fit_scaler(out["seq"][out["split"] == "b44_train"], d["mtu"]); save_scaler(sc, proc / "scaler.npz")
    manifest = dict(n_classes=len(names), n_base=n_base, n_novel=len(novel_names), base=base_names, novel=novel_names,
                    counts={s: int((out["split"] == s).sum()) for s in sorted(set(out["split"]))},
                    classes_per_split={s: int(len(np.unique(out["y"][out["split"] == s]))) for s in sorted(set(out["split"]))},
                    qver_counts=pd.Series(out["qver"]).value_counts().head(10).to_dict(), split_seed=d["split_seed"])
    json.dump(manifest, open(proc / "manifest.json", "w"), indent=2)
    return manifest


class DS:
    """Loaded dataset with scaled tensors; select(...) returns views by split code."""
    def __init__(self, cfg):
        proc = Path(cfg["paths"]["processed"])
        z = np.load(proc / "dataset.npz", allow_pickle=False)
        self.raw, self.y, self.week, self.split, self.qver, self.tpos, self.pkts = z["seq"], z["y"], z["week"], z["split"], z["qver"], z["tpos"], z["pkts"]
        self.man = json.load(open(proc / "manifest.json"))
        self.sc = load_scaler(proc / "scaler.npz")
        self.X, self.S = apply_scaler(self.raw, self.sc)
        self.n_base, self.n_classes = self.man["n_base"], self.man["n_classes"]
        self.novel_ids = np.arange(self.n_base, self.n_classes)

    def idx(self, *splits):
        return np.where(np.isin(self.split, splits))[0]

    def get(self, *splits, order_time=False):
        i = self.idx(*splits)
        if order_time:
            i = i[np.argsort(self.tpos[i], kind="stable")]
        return self.X[i], self.S[i], self.y[i], i
