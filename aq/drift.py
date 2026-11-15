"""M4: two-tier concept-drift monitor (MMD permutation test -> ADWIN) with uncertainty-sampled LoRA adapter updates."""
import copy
import numpy as np
import torch
from river.drift import ADWIN
from .data import apply_scaler
from .fewshot import class_prototypes, proto_predict
from .metrics import macro_f1
from .models import inject_lora, set_trainable
from .train import embed, to_t, train_backbone
from .utils import seed_all, device


# ----------------------------------- Tier 1: MMD permutation test -----------------------------------
def median_sigma(Z, rng, n=400):
    s = Z[rng.choice(len(Z), min(n, len(Z)), replace=False)]
    d = torch.cdist(torch.as_tensor(s), torch.as_tensor(s)).numpy(); d = d[np.triu_indices(len(s), 1)]
    return float(np.median(d)) + 1e-8


def mmd_perm_test(ref, batch, sigma, n_perm, rng):
    """Unbiased MMD^2 (RBF) between embedding sets; p-value from label permutations. Returns (mmd2, p)."""
    Z = torch.as_tensor(np.concatenate([ref, batch]))
    K = torch.exp(-torch.cdist(Z, Z) ** 2 / (2 * sigma ** 2)).numpy().astype(np.float64)
    n, m = len(ref), len(batch); N = n + m

    def stat(U):  # U: (P, N) indicator of group A
        V = 1.0 - U
        kaa = ((U @ K) * U).sum(1) - n; kbb = ((V @ K) * V).sum(1) - m; kab = ((U @ K) * V).sum(1)
        return kaa / (n * (n - 1)) + kbb / (m * (m - 1)) - 2 * kab / (n * m)

    u0 = np.r_[np.ones(n), np.zeros(m)][None]
    obs = float(stat(u0)[0])
    perms = np.stack([rng.permutation(u0[0]) for _ in range(n_perm)])
    null = stat(perms)
    return obs, float((1 + (null >= obs).sum()) / (1 + n_perm))


# ----------------------------------- helpers ---------------------------------------------------------
INJ_IAT, INJ_SIZE = 5.0, 0.5   # positive-control strength: strong enough to cost a static model about 30 F1 points (an earlier 1.8 / 0.85 cost ~1.4)


def perturb_raw(raw):
    """Controlled drift for the positive-control test: slower timing, shorter server packets."""
    r = raw.copy(); v = r[..., 0] > 0
    r[..., 2] = r[..., 2] * INJ_IAT
    srv = v & (r[..., 1] < 0); r[..., 0] = np.where(srv, r[..., 0] * INJ_SIZE, r[..., 0])
    return r


def entropy_scores(D, temp=0.1):
    lg = torch.as_tensor(-D / temp); p = torch.softmax(lg, 1)
    return (-(p * torch.log(p + 1e-12)).sum(1)).numpy()


def mmd_calibrate(model, Xva, Sva, ref_idx, Xcal, Scal, B, d, rng):
    """Reference set = W44 validation flows `ref_idx` (embedded with the CURRENT model).
    Alarm threshold = largest MMD^2 seen on clean, time-ordered W44 blocks (`Xcal`, held out from the control batches),
    so the threshold already contains the normal within-week variation of a block of consecutive flows.
    Returns (ref, sigma, tau)."""
    zv = embed(model, Xva, Sva); ref = zv[ref_idx]; sigma = median_sigma(ref, rng)
    zc = embed(model, Xcal, Scal) if len(Xcal) else np.zeros((0, ref.shape[1]), dtype=ref.dtype)
    if len(zc) < 40: return ref, sigma, float("inf")
    blk = min(B, len(zc)); m = min(blk, d["ref_size"]); stats = []
    for i in range(0, len(zc) - blk + 1, blk):
        stats.append(mmd_perm_test(ref, zc[i:i + blk][rng.choice(blk, m, replace=False)], sigma, 20, rng)[0])
    return ref, sigma, float(max(stats)) * float(d.get("mmd_margin", 1.0))


def evaluate(model, protos, classes, X, S, y):
    z = embed(model, X, S); pred, _, _ = proto_predict(z, protos, classes)
    return macro_f1(y, pred, labels=list(classes))


def make_adwin(delta, err_rate, rng, n=1000):
    a = ADWIN(delta=delta)
    for e in (rng.random(n) < err_rate).astype(float):
        a.update(float(e))
    return a


def adapt_step(cfg, model, head, trainable, Xq, Sq, yq, Xr, Sr, yr, seed, lr):
    d = cfg["drift"]; dev = device(); g = np.random.default_rng(seed)
    X = np.concatenate([Xq, Xr]); S = np.concatenate([Sq, Sr]); y = np.concatenate([yq, yr])
    Xt, St, yt = to_t(X, S, y, dev=dev)
    opt = torch.optim.Adam(trainable, lr=lr)
    model.eval()
    for _ in range(d["lora_steps"]):
        b = torch.as_tensor(g.choice(len(y), min(128, len(y)), replace=False)).to(dev)
        z = model(Xt[b], St[b]); l, _ = head(z, yt[b])
        opt.zero_grad(); l.backward(); opt.step()


# ----------------------------------- the stream experiment ---------------------------------------------
def run_stream(cfg, ds, ck, seed, mode="full", adapt="lora", query="entropy", replay="balanced", buffer_batches=None,
               inject=False, tag=None):
    """mode: static | full (MMD->ADWIN) | mmd_only | adwin_only.   Returns (per-batch log rows, per-week eval rows, summary)."""
    d = cfg["drift"]; dev = device(); rng = np.random.default_rng(seed); seed_all(seed)
    assert 1.0 / (d["n_perm"] + 1) < d["alpha"], "n_perm too small: the smallest attainable p-value must be below alpha"
    buffer_batches = buffer_batches or d["buffer_batches"]; B = d["batch"]
    model = copy.deepcopy(ck["model"]).to(dev); head = ck["head"]; classes = np.arange(ds.n_base)
    update = mode != "static"; lora_params = None
    if update and adapt == "lora":
        lora_params = inject_lora(model, d["lora_rank"], d["lora_alpha"]); model.to(dev)
    trainable = set_trainable(model, adapt, lora_params) if update else []
    if head is not None:
        for p in head.parameters(): p.requires_grad = False
    lr = d["lora_lr"] if adapt == "lora" else 2e-4
    model.eval()
    # reference state (labelled W44 data)
    Xtr, Str, ytr, _ = ds.get("b44_train"); Xva, Sva, yva, _ = ds.get("b44_val"); Xte, Ste, yte, _ = ds.get("b44_test")
    protos = class_prototypes(embed(model, Xtr, Str), ytr, classes)
    rp = []
    for c in classes:
        ii = np.where(ytr == c)[0]; rp.append(rng.choice(ii, min(d["replay_per_class"], len(ii)), replace=False))
    rp = np.concatenate(rp)
    if replay == "random": rp = rng.choice(len(ytr), len(rp), replace=False)
    Xr, Sr, yr = Xtr[rp], Str[rp], ytr[rp]
    zva = embed(model, Xva, Sva); pva, _, _ = proto_predict(zva, protos, classes)
    ref_idx = rng.choice(len(zva), min(d["ref_size"], len(zva)), replace=False)
    ref = zva[ref_idx]; sigma = median_sigma(ref, rng); tau = float("inf")   # tau is calibrated below, once the stream phases exist
    adwin = make_adwin(d["adwin_delta"], float((pva != yva).mean()), rng)
    f1_before = evaluate(model, protos, classes, Xte, Ste, yte)

    # stream definition: control (held-out W44) then W45, W46, W47 stream pools in time order
    phases = []
    Xc, Sc, yc, _ = ds.get("b44_test", order_time=True)
    # Split the time-ordered W44 test set into blocks of B flows and interleave them:
    # even blocks = control batches, odd blocks = threshold calibration. Both then cover the whole week equally.
    nbk = len(yc) // B
    ev = list(range(0, nbk, 2))[: d["control_batches"]]; od = list(range(1, nbk, 2))
    blk_idx = lambda ks: np.concatenate([np.arange(k * B, (k + 1) * B) for k in ks]) if ks else np.zeros(0, dtype=int)
    ci, oi = blk_idx(ev), blk_idx(od)
    phases.append(("w44_control", Xc[ci], Sc[ci], yc[ci]))
    for w in cfg["data"]["weeks"][1:]:
        Xs, Ss, ys, ii = ds.get(f"b{w}_stream", order_time=True); n = d["max_stream_batches_per_week"] * B
        if inject and w == 46:
            Xs, Ss = apply_scaler(perturb_raw(ds.raw[ii]), ds.sc)
        phases.append((f"w{w}", Xs[:n], Ss[:n], ys[:n]))

    Xcal, Scal = Xc[oi], Sc[oi]   # odd W44 test blocks: clean, time-ordered, same temporal density as stream batches, disjoint from the control batches
    if mode in ("full", "mmd_only"):
        ref, sigma, tau = mmd_calibrate(model, Xva, Sva, ref_idx, Xcal, Scal, B, d, rng)
    rows, week_rows, buf, labels_cum, flows_cum = [], [], [], 0, 0
    week_rows.append(dict(phase="start", f1_w44_test=f1_before, f1_week_eval=np.nan))
    for ph, Xp, Sp, yp in phases:
        for bi in range(0, len(yp) - B + 1, B):
            Xb, Sb, yb = Xp[bi:bi + B], Sp[bi:bi + B], yp[bi:bi + B]; flows_cum += B
            z = embed(model, Xb, Sb); pred, dmin, D = proto_predict(z, protos, classes)
            err = (pred != yb); acc = 1 - float(err.mean())
            row = dict(phase=ph, batch=bi // B, flows=flows_cum, acc=acc, mmd=np.nan, p=np.nan, mmd_alarm=0, adwin=0, confirmed=0, updated=0,
                       labels_audit=0, labels_query=0)
            buf.append((Xb, Sb, yb, D)); buf = buf[-buffer_batches:]
            confirmed = False
            if mode in ("full", "mmd_only"):
                stat = mmd_perm_test(ref, z[rng.choice(B, min(B, d["ref_size"]), replace=False)], sigma, 20, rng)[0]
                row.update(mmd=stat, p=np.nan, mmd_tau=tau, mmd_alarm=int(stat > tau))
            if mode == "mmd_only": confirmed = bool(row["mmd_alarm"])
            if (mode == "full" and row["mmd_alarm"]) or mode == "adwin_only":
                a_idx = rng.choice(B, min(d["audit"], B), replace=False); row["labels_audit"] = len(a_idx); labels_cum += len(a_idx)
                hit = False
                for e in err[a_idx].astype(float):
                    adwin.update(float(e)); hit = hit or adwin.drift_detected
                row["adwin"] = int(hit); confirmed = hit
            row["confirmed"] = int(confirmed)
            if confirmed and update:
                Xc_ = np.concatenate([b[0] for b in buf]); Sc_ = np.concatenate([b[1] for b in buf])
                yc_ = np.concatenate([b[2] for b in buf]); Dc_ = np.concatenate([b[3] for b in buf])
                M = min(d["query_m"], len(yc_))
                qi = np.argsort(-entropy_scores(Dc_))[:M] if query == "entropy" else rng.choice(len(yc_), M, replace=False)
                row["labels_query"] = M; labels_cum += M
                adapt_step(cfg, model, head, trainable, Xc_[qi], Sc_[qi], yc_[qi], Xr, Sr, yr, seed + bi, lr)
                # refresh prototypes (replay + queried labels), reference set and ADWIN baseline under the adapted model
                Za = embed(model, np.concatenate([Xr, Xc_[qi]]), np.concatenate([Sr, Sc_[qi]])); ya = np.concatenate([yr, yc_[qi]])
                protos = class_prototypes(Za, ya, classes)
                zb = embed(model, Xb, Sb); pb, _, _ = proto_predict(zb, protos, classes)
                if mode in ("full", "mmd_only"):   # same W44 reference and clean blocks, re-embedded with the adapted model
                    ref, sigma, tau = mmd_calibrate(model, Xva, Sva, ref_idx, Xcal, Scal, B, d, rng)
                adwin = make_adwin(d["adwin_delta"], float((pb != yb).mean()), rng); row["updated"] = 1
            rows.append(row)
        if ph != "w44_control":
            w = int(ph[1:]); Xe, Se, ye, ie = ds.get(f"b{w}_eval")
            if inject and w == 46:   # evaluate W46 on the same perturbed distribution that was streamed
                Xe, Se = apply_scaler(perturb_raw(ds.raw[ie]), ds.sc)
            week_rows.append(dict(phase=ph, f1_w44_test=evaluate(model, protos, classes, Xte, Ste, yte),
                                  f1_week_eval=evaluate(model, protos, classes, Xe, Se, ye), labels_cum=labels_cum))
    lg = [r for r in rows]
    onset = [r for r in lg if r["phase"] == "w45" and r["confirmed"]]
    ctrl = [r for r in lg if r["phase"] == "w44_control"]
    # in the injected run W46 is the positive control, so only W47 counts as "stable"
    stable = [r for r in lg if r["phase"] in (("w47",) if inject else ("w46", "w47"))]
    on46 = [r for r in lg if r["phase"] == "w46" and r["confirmed"]]
    flows_stable = max(1, len(stable) * B)
    summary = dict(detect_delay_flows=(onset[0]["batch"] + 1) * B if onset else np.nan, detected=int(bool(onset)),
                   far_control=float(np.mean([r["confirmed"] for r in ctrl])) if ctrl else np.nan,
                   far_stable=float(np.mean([r["confirmed"] for r in stable])) if stable else np.nan,
                   far_per_10k=float(sum(r["confirmed"] for r in ctrl + stable) / max(1, (len(ctrl) + len(stable)) * B) * 1e4),
                   n_updates=int(sum(r["updated"] for r in lg)), labels_total=labels_cum,
                   labels_audit=int(sum(r["labels_audit"] for r in lg)), labels_query=int(sum(r["labels_query"] for r in lg)),
                   mmd_alarm_rate_control=float(np.mean([r["mmd_alarm"] for r in ctrl])) if (ctrl and mode in ("full", "mmd_only")) else np.nan,
                   w46_detected=int(bool(on46)), w46_delay_flows=(on46[0]["batch"] + 1) * B if on46 else np.nan,
                   f1_w44_after=week_rows[-1]["f1_w44_test"], f1_w44_before=f1_before,
                   bwt=week_rows[-1]["f1_w44_test"] - f1_before,
                   **{f"f1_{r['phase']}": r["f1_week_eval"] for r in week_rows if r["phase"] != "start"})
    return rows, week_rows, summary


def retrain_baseline(cfg, ds, seed):
    """Periodic full retraining from scratch on W44 plus the newly labelled week (what an operator would do);
    evaluated on that week's eval set. An upper-bound reference that uses every label of the new week."""
    out = {}; classes = np.arange(ds.n_base)
    X0, S0, y0, _ = ds.get("b44_train")
    for w in cfg["data"]["weeks"][1:]:
        Xw, Sw, yw, _ = ds.get(f"b{w}_stream")
        X, S, y = np.concatenate([X0, Xw]), np.concatenate([S0, Sw]), np.concatenate([y0, yw])
        rng = np.random.default_rng(seed); p = rng.permutation(len(y)); k = int(0.85 * len(y))
        res = train_backbone(cfg, (X[p[:k]], S[p[:k]], y[p[:k]]), (X[p[k:]], S[p[k:]], y[p[k:]]), ds.n_base, "arcface", seed)
        protos = class_prototypes(embed(res["model"], X, S), y, classes)
        Xe, Se, ye, _ = ds.get(f"b{w}_eval"); out[f"f1_w{w}"] = evaluate(res["model"], protos, classes, Xe, Se, ye)
        out["labels_total"] = out.get("labels_total", 0) + len(yw)   # only the new week's labels are new cost
    return out
