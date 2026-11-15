"""Statistics report, figures and markdown tables built only from results/*.csv (never hand-edited)."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .stats import compare, holm

plt.rcParams.update({"figure.dpi": 130, "font.size": 9, "axes.grid": True, "grid.alpha": 0.3, "axes.spines.top": False, "axes.spines.right": False})
COL = {"adaptquic": "#1b6ca8", "static": "#999999", "rf": "#c0504d", "ce_proto": "#e6a23c", "random_proto": "#bbbbbb", "protonet_raw": "#8e6bbf",
       "protonet_mlp": "#5aa469", "finetune_full": "#d1495b", "triplet_proto": "#00798c", "supervised_upper": "#000000",
       "adaptquic_gate": "#1b6ca8", "msp": "#e6a23c", "knn_dist_ce": "#5aa469", "mmd_only": "#8e6bbf", "adwin_only": "#c0504d", "random_query_replay": "#d1495b"}


def rd(cfg, name):
    p = Path(cfg["paths"]["results"]) / f"{name}.csv"
    return pd.read_csv(p) if p.exists() else None


def ms(df, metric, groupby):
    g = df[df.metric == metric].groupby(groupby).value
    return g.mean(), g.std(ddof=1)


def fmt(m, s): return f"{m:.3f} ± {s:.3f}" if not np.isnan(s) else f"{m:.3f}"


# ======================================= STATS ========================================================
def cmd_stats(cfg):
    out = []
    def add(exp, comps):
        df = rd(cfg, exp)
        if df is None: return
        res = []
        for (setting, metric, a, b) in comps:
            try:
                if ((df.setting == setting) & (df.metric == metric) & (df.method == a)).any(): res.append(compare(df, exp, setting, metric, a, b))
            except Exception as e: print("skip", exp, setting, a, b, e)
        dropped = [r for r in res if r.get("test") == "n/a"]; res = [r for r in res if r.get("test") != "n/a"]   # identical methods carry no information
        if dropped: print(f"[stats] {exp}: dropped {len(dropped)} comparison(s) with identical results")
        if res:
            p = holm([r["p"] for r in res])
            for r, pa in zip(res, p): r["p_holm"] = pa; r["significant_holm"] = bool(pa < 0.05) if not np.isnan(pa) else False
            out.extend(res)
    ks = cfg["fewshot"]["k_list"]
    add("x1", [("gap", "f1_gap", m, None) for m in ("rf", "adaptquic")])
    add("x2", [(f"5way_k{k}", "macro_f1", "adaptquic", b) for k in ks for b in ("protonet_raw", "protonet_mlp", "ce_proto", "triplet_proto", "finetune_full")] +
              [(f"5way_k{k}_w46", "macro_f1", "adaptquic", b) for k in ks for b in ("protonet_mlp", "ce_proto", "triplet_proto")] +
              [(f"all_k{k}", "macro_f1", "adaptquic", b) for k in ks for b in ("protonet_raw", "ce_proto", "triplet_proto")])
    add("x3", [(f"{s}_u{int(f*100)}", "auroc", "adaptquic_gate", b) for s in ("indist", "temporal") for f in cfg["openset"]["fractions"] for b in ("msp", "knn_dist_ce")] +
              [(f"{s}_u{int(f*100)}", "fpr95", "adaptquic_gate", b) for s in ("indist", "temporal") for f in cfg["openset"]["fractions"] for b in ("msp", "knn_dist_ce")])
    add("x4", [("stream", m, "adaptquic", b) for m in ("f1_w45", "f1_w46", "f1_w47", "f1_w44_after", "labels_total", "far_stable", "far_control", "detect_delay_flows")
               for b in ("static", "mmd_only", "adwin_only", "random_query_replay")] + [("stream_injected", "f1_w46", "adaptquic", "static")])
    add("a1", [("fewshot", m, "arcface", b) for m in ("f1_5way_k5", "f1_all_k5", "auroc_u30_dist", "auroc_u30_protomsp") for b in ("cross_entropy", "triplet", "random_init")])
    add("a2", [("stream", m, "adapt_lora", b) for m in ("f1_w46", "f1_w47", "bwt") for b in ("adapt_full", "adapt_last")])
    add("a5", [(f"M{M}", m, "query_entropy", "query_random") for M in (25, 50, 100, 200) for m in ("f1_w46", "f1_w47")])
    add("a6", [("robustness", m, "jitter_on", "jitter_off") for m in ("f1_w45", "f1_w46", "f1_w47", "f1_server_perturbed", "f1_5way_k5")])
    add("baselines", [(sp, "macro_f1", "adaptquic_proto", b) for sp in ("b44_test", "b45_eval", "b46_eval", "b47_eval") for b in ("rf", "rf_raw", "hgb", "mlp", "cnn1d_e9", "resnet_ce", "arcface_knn")])
    g = rd(cfg, "x3")
    if g is not None:                                                   # A3 gate on/off
        res = [compare(g, "a3", f"indist_u{u}", "openset_f1", "gate_on", "gate_off") for u in (10, 30, 50)]
        p = holm([r["p"] for r in res]); [r.update(p_holm=pa, significant_holm=bool(pa < 0.05)) for r, pa in zip(res, p)]; out.extend(res)
    pd.DataFrame(out).to_csv(Path(cfg["paths"]["results"]) / "stats_table.csv", index=False); print(f"[stats] {len(out)} comparisons -> stats_table.csv")


# ======================================= FIGURES =======================================================
def save(cfg, fig, name):
    p = Path(cfg["paths"]["figures"]); fig.tight_layout(); fig.savefig(p / f"{name}.png"); fig.savefig(p / f"{name}.pdf"); plt.close(fig)


def band(ax, x, df, method, label=None, **kw):
    g = df.groupby("x").value; m, s = g.mean(), g.std(ddof=1).fillna(0); n = g.count()
    ci = 1.96 * s / np.sqrt(n); ax.plot(m.index, m.values, marker="o", label=label or method, color=COL.get(method), **kw)
    ax.fill_between(m.index, m - ci, m + ci, alpha=0.18, color=COL.get(method))


def drift_fig(cfg, b, setting, name):
    """Accuracy per stream batch for each detector tier, MMD^2 against its alarm threshold, and confirmed drift / adapter updates."""
    b = b[b.setting == setting].copy(); b["t"] = b.groupby(["method", "seed"]).cumcount()
    a = b[b.method == "adaptquic"]; fig, ax = plt.subplots(3, 1, figsize=(10, 7), sharex=True, gridspec_kw=dict(height_ratios=[2, 1.3, 1]))
    for m in ("static", "adaptquic", "mmd_only", "adwin_only"):
        if (b.method == m).any(): g = b[b.method == m].groupby("t").acc.mean(); ax[0].plot(g.index, g.values, label=m, color=COL.get(m), lw=1.3)
    g = a.groupby("t")
    if "mmd" in a and a.mmd.notna().any(): ax[1].plot(g.mmd.mean().index, g.mmd.mean().values, label="MMD^2 (mean over seeds)")
    if "mmd_tau" in a and a.mmd_tau.notna().any(): ax[1].plot(g.mmd_tau.mean().index, g.mmd_tau.mean().values, "r--", label="alarm threshold")
    ax[2].bar(g.confirmed.mean().index, g.confirmed.mean().values, label="confirmed drift"); ax[2].bar(g.updated.mean().index, g.updated.mean().values, width=0.5, alpha=0.6, label="adapter update")
    first = a[a.seed == a.seed.min()].reset_index(drop=True)
    for i in range(1, len(first)):
        if first.phase[i] != first.phase[i - 1]:
            for x in ax: x.axvline(first.t[i] - 0.5, color="k", lw=0.8, ls="--")
            ax[0].text(first.t[i], ax[0].get_ylim()[1], first.phase[i], va="top", fontsize=7)
    ax[0].set_ylabel("batch accuracy"); ax[0].set_title(f"X4 ({'injected W46 shift' if setting == 'stream_injected' else 'natural drift'}): mean over seeds"); ax[1].set_ylabel("MMD^2"); ax[2].set_xlabel("stream batch")
    for x in ax: x.legend(fontsize=7)
    save(cfg, fig, name)


def cmd_figures(cfg):
    man = json.load(open(Path(cfg["paths"]["processed"]) / "manifest.json"))
    # fig01 dataset / split timeline
    fig, ax = plt.subplots(figsize=(8, 2.6)); c = man["counts"]; y = 0
    ax.barh(["W44 base"], [c.get("b44_train", 0)], color="#1b6ca8", label="train"); ax.barh(["W44 base"], [c.get("b44_val", 0)], left=c.get("b44_train", 0), color="#5aa469", label="val")
    ax.barh(["W44 base"], [c.get("b44_test", 0)], left=c.get("b44_train", 0) + c.get("b44_val", 0), color="#e6a23c", label="test (control)")
    for w in (45, 46, 47): ax.barh([f"W{w} base"], [c.get(f"b{w}_stream", 0)], color="#8e6bbf", label="stream pool" if w == 45 else None); ax.barh([f"W{w} base"], [c.get(f"b{w}_eval", 0)], left=c.get(f"b{w}_stream", 0), color="#c0504d", label="held-out eval" if w == 45 else None)
    ax.barh(["novel (all weeks)"], [sum(v for k, v in c.items() if k.startswith("n"))], color="#00798c", label="novel services"); ax.set_xlabel("flows"); ax.legend(ncol=3, fontsize=7); ax.set_title("Forward-chained split of CESNET-QUIC22 (W44 → W47)")
    save(cfg, fig, "fig01_splits")
    h = rd(cfg, "train_history")
    if h is not None:
        fig, ax = plt.subplots(1, 2, figsize=(8, 3))
        for loss, g in h.groupby("loss"):
            m = g.groupby("epoch").val_loss.mean(); ax[0].plot(m.index, m.values, label=loss); m = g.groupby("epoch").train_loss.mean(); ax[1].plot(m.index, m.values, label=loss)
        ax[0].set_title("validation loss (mean over seeds)"); ax[1].set_title("training loss"); ax[0].set_xlabel("epoch"); ax[1].set_xlabel("epoch"); ax[0].legend(); save(cfg, fig, "fig02_training")
    d = rd(cfg, "x1")
    if d is not None:
        fig, ax = plt.subplots(figsize=(5, 3.2)); d = d[(d.metric == "macro_f1")]; d = d.assign(grp=np.where(d.setting == "random", "random 80/20", "forward-chained (W45-47)"))
        t = d.groupby(["method", "grp", "seed"]).value.mean().reset_index(); w = 0.35
        for i, grp in enumerate(["random 80/20", "forward-chained (W45-47)"]):
            q = t[t.grp == grp].groupby("method").value; ax.bar(np.arange(len(q.mean())) + i * w, q.mean().values, w, yerr=q.std(ddof=1).fillna(0).values, label=grp, capsize=3)
        ax.set_xticks(np.arange(len(q.mean())) + w / 2); ax.set_xticklabels(q.mean().index); ax.set_ylabel("macro-F1"); ax.set_title("X1: random vs temporal split"); ax.legend(fontsize=7); save(cfg, fig, "fig03_x1_split_gap")
    d = rd(cfg, "x2")
    if d is not None:
        fig, ax = plt.subplots(1, 3, figsize=(12, 3.4)); ks = cfg["fewshot"]["k_list"]
        for j, (pat, title) in enumerate((("5way_k{}", "5-way, same week (W44)"), ("5way_k{}_w46", "5-way, query from W46 (cross-week)"), ("all_k{}", "22-way, same week"))):
            for m in d.method.unique():
                if m == "supervised_upper": continue
                g = d[(d.metric == "macro_f1") & (d.method == m) & (d.setting.isin([pat.format(k) for k in ks]))].copy()
                if len(g): g["x"] = g.setting.str.extract(r"k(\d+)")[0].astype(int); band(ax[j], g.x, g, m)
            up = d[(d.method == "supervised_upper") & (d.metric == "macro_f1")].value
            if j == 2 and len(up): ax[j].axhline(up.mean(), color="k", ls="--", label="supervised upper bound"); ax[j].axhline(up.mean() - 0.05, color="k", ls=":", label="upper bound − 5 pts (Target 1)")
            ax[j].set_title(title); ax[j].set_xlabel("K support flows per class"); ax[j].set_ylabel("macro-F1")
        ax[2].legend(fontsize=6, loc="lower right"); save(cfg, fig, "fig04_x2_fewshot")
    d = rd(cfg, "x3")
    if d is not None:
        fig, ax = plt.subplots(1, 4, figsize=(14, 3.2)); fr = cfg["openset"]["fractions"]
        for j, (met, ttl) in enumerate((("auroc", "AUROC"), ("fpr95", "FPR@95%TPR (lower = better)"))):
            for m in ("adaptquic_gate", "msp", "knn_dist_ce"):
                g = d[(d.method == m) & (d.metric == met) & (d.setting.str.startswith("indist"))].copy(); g["x"] = g.setting.str.extract(r"u(\d+)")[0].astype(int); band(ax[j], g.x, g, m)
            ax[j].set_title(ttl + " (in-distribution)"); ax[j].set_xlabel("% unknown flows")
        ax[0].legend(fontsize=7)
        for m in ("adaptquic_gate", "msp", "knn_dist_ce"):
            p = Path(cfg["paths"]["results"]) / f"x3_roc_{m}.npz"
            if p.exists(): z = np.load(p); ax[2].plot(z["fpr"], z["tpr"], label=m, color=COL[m])
        ax[2].plot([0, 1], [0, 1], "k:", lw=0.8); ax[2].set_title("ROC (seed 0, 30% unknown)"); ax[2].set_xlabel("FPR (unknown→known)"); ax[2].set_ylabel("TPR"); ax[2].legend(fontsize=7)
        g = d[d.method.isin(["gate_on", "gate_off"]) & (d.metric == "openset_f1") & d.setting.str.startswith("indist")].copy(); g["x"] = g.setting.str.extract(r"u(\d+)")[0].astype(int)
        for m, c in (("gate_on", "#1b6ca8"), ("gate_off", "#999999")): band(ax[3], g[g.method == m].x, g[g.method == m], "adaptquic" if m == "gate_on" else "static", label=m)
        ax[3].set_title("A3: open-set macro-F1, gate on vs off"); ax[3].set_xlabel("% unknown flows"); ax[3].legend(fontsize=7); save(cfg, fig, "fig05_x3_openset")
    b = rd(cfg, "x4_batches"); wk = rd(cfg, "x4_weeks")
    if b is not None:
        drift_fig(cfg, b, "stream", "fig06_x4_drift_stream")
        if (b.setting == "stream_injected").any(): drift_fig(cfg, b, "stream_injected", "fig06b_x4_injected_stream")
    if wk is not None:
        wk = wk[(wk.setting == "stream") & (wk.phase != "start")]; fig, ax = plt.subplots(figsize=(6, 3.2)); ms_ = wk.method.unique(); w = 0.8 / max(1, len(ms_))
        for i, m in enumerate(ms_):
            q = wk[wk.method == m].groupby("phase").f1_week_eval; ax.bar(np.arange(len(q.mean())) + i * w, q.mean().values, w, yerr=q.std(ddof=1).fillna(0).values, label=m, color=COL.get(m), capsize=2)
        ax.set_xticks(np.arange(len(q.mean())) + 0.4 - w / 2); ax.set_xticklabels(q.mean().index); ax.set_ylabel("macro-F1 on held-out week eval"); ax.legend(fontsize=6); ax.set_title("X4: macro-F1 at the end of each week"); save(cfg, fig, "fig07_x4_week_f1")
    fig, ax = plt.subplots(1, 3, figsize=(12, 3.2)); k = 0
    for exp, metric, title in (("a1", "f1_5way_k5", "A1: pre-training objective (5-way, K=5)"), ("a2", "f1_w46", "A2: adaptation mechanism (F1 on W46)"), ("a5", "f1_w46", "A5: entropy vs random query (F1 on injected W46)")):
        d = rd(cfg, exp)
        if d is None: ax[k].axis("off"); k += 1; continue
        g = d[d.metric == metric]
        if exp == "a5":
            g = g.copy(); g["x"] = g.setting.str.extract(r"M(\d+)")[0].astype(int)
            for m in g.method.unique(): band(ax[k], g[g.method == m].x, g[g.method == m], "adaptquic" if "entropy" in m else "static", label=m)
            ax[k].set_xlabel("labels per update (M)")
        else:
            q = g.groupby("method").value; ax[k].bar(range(len(q.mean())), q.mean().values, yerr=q.std(ddof=1).fillna(0).values, capsize=3); ax[k].set_xticks(range(len(q.mean()))); ax[k].set_xticklabels(q.mean().index, rotation=20, fontsize=7)
        ax[k].set_title(title, fontsize=8); ax[k].set_ylabel("macro-F1"); k += 1
    ax[2].legend(fontsize=7); save(cfg, fig, "fig08_ablations")
    d = rd(cfg, "x5")
    if d is not None and (d.metric == "macro_f1").any():
        f = d[d.metric == "macro_f1"].copy(); sp = f.setting.str.split("|", expand=True); f["split"], f["grp"] = sp[0], sp[1]
        nc = d[d.metric == "n_classes"].copy(); nc["key"] = nc.method + "|" + nc.setting; ncm = nc.groupby("key").value.mean()
        splits = list(dict.fromkeys(f.split)); fig, ax = plt.subplots(figsize=(8, 3.4)); w = 0.2; i = 0
        for m in ("adaptquic", "rf"):
            for grp, hatch in (("main_version", ""), ("other_versions", "//")):
                g = f[(f.method == m) & (f.grp == grp)].groupby("split").value; xs = np.arange(len(splits)) + i * w
                ax.bar(xs, [g.mean().get(s_, np.nan) for s_ in splits], w, yerr=[g.std(ddof=1).get(s_, 0) for s_ in splits], color=COL.get(m), hatch=hatch, alpha=0.9 if not hatch else 0.55, label=f"{m}, {grp}", capsize=2)
                for x_, s_ in zip(xs, splits):
                    k = f"{m}|{s_}|{grp}"
                    if k in ncm.index: ax.text(x_, 0.01, f"{int(round(ncm[k]))}", ha="center", fontsize=6, color="white")
                i += 1
        ax.set_xticks(np.arange(len(splits)) + 1.5 * w); ax.set_xticklabels(splits); ax.set_ylabel("macro-F1"); ax.set_title("X5: QUIC-version shift (number on bar = classes scored)"); ax.legend(fontsize=6, ncol=2)
        save(cfg, fig, "fig13_x5_versions")
    z = Path(cfg["paths"]["results"]) / "x6_raw.npz"
    if z.exists():
        r = np.load(z); fig, ax = plt.subplots(figsize=(4.5, 3)); ax.boxplot([r[k] for k in r.files], showfliers=False); ax.set_xticklabels(r.files); ax.axhline(5, color="r", ls="--", label="5 ms target"); ax.set_ylabel("ms / flow (1 thread, batch 1)"); ax.legend(); ax.set_title("X6: per-flow CPU latency"); save(cfg, fig, "fig09_x6_latency")
    a = rd(cfg, "analysis")
    cm = Path(cfg["paths"]["results"]) / "confusion_b45_eval.npy"
    if cm.exists():
        c = np.load(cm).astype(float); c = c / c.sum(1, keepdims=True).clip(1); fig, ax = plt.subplots(figsize=(5, 4.4)); im = ax.imshow(c, cmap="viridis"); plt.colorbar(im); ax.set_title("Row-normalised confusion, W45 eval (seed 0)"); ax.set_xlabel("predicted"); ax.set_ylabel("true"); save(cfg, fig, "fig10_confusion")
    if a is not None:
        fig, ax = plt.subplots(1, 2, figsize=(9, 3)); g = a[(a.analysis == "occlusion") & (a.split == "b44_test")]; ax[0].bar(g.a, g.value); ax[0].set_title("F1 drop when input is occluded (W44 test)", fontsize=8); ax[0].tick_params(axis="x", rotation=20)
        g = a[(a.analysis == "flow_length") & (a.split == "b44_test")]; ax[1].bar(g.a, g.value); ax[1].set_title("macro-F1 by total flow length", fontsize=8); ax[1].tick_params(axis="x", rotation=15); save(cfg, fig, "fig11_error_analysis")
    print("[figures] saved to", cfg["paths"]["figures"])


# ======================================= TABLES ========================================================
def md_table(df): return df.to_markdown(index=False) if hasattr(df, "to_markdown") else df.to_string(index=False)


def cmd_tables(cfg):
    out = []; P = Path(cfg["paths"]["results"]); man = json.load(open(Path(cfg["paths"]["processed"]) / "manifest.json"))
    out += ["# Auto-generated result tables\n", "## Dataset / splits\n", f"Classes: {man['n_classes']} ({man['n_base']} base / {man['n_novel']} novel).\n"]
    out.append(md_table(pd.DataFrame([dict(split=k, flows=v, classes=man["classes_per_split"][k]) for k, v in man["counts"].items()])) + "\n")
    def summary(exp, metrics, by=("method", "setting"), title=None, filt=None):
        d = rd(cfg, exp)
        if d is None: return
        d = d[d.metric.isin(metrics)]; d = d if filt is None else filt(d)
        g = d.groupby(list(by) + ["metric"]).value.agg(["mean", "std", "count"]).reset_index(); g["value"] = [fmt(m, s) for m, s in zip(g["mean"], g["std"])]
        t = g.pivot_table(index=list(by), columns="metric", values="value", aggfunc="first").reset_index(); out.append(f"## {title or exp}\n"); out.append(md_table(t) + "\n")
    summary("baselines", ["macro_f1", "accuracy", "kappa"], title="Baselines (closed set; mean ± sd over seeds)")
    summary("x1", ["macro_f1", "f1_gap"], title="X1: random vs forward-chained split")
    summary("x2", ["macro_f1"], title="X2: few-shot macro-F1", filt=lambda d: d[d.setting.isin([f"5way_k{k}" for k in cfg["fewshot"]["k_list"]] + [f"all_k{k}" for k in cfg["fewshot"]["k_list"]] + [f"5way_k{k}_w46" for k in cfg["fewshot"]["k_list"]] + ["all_full"])])
    summary("x3", ["auroc", "aupr", "fpr95", "openset_f1"], title="X3: open-set rejection", filt=lambda d: d[d.setting.str.endswith("u30")])
    summary("x4", ["detected", "detect_delay_flows", "far_control", "far_stable", "far_per_10k", "n_updates", "labels_total", "f1_w44_before", "f1_w44_after", "bwt", "f1_w45", "f1_w46", "f1_w47"], by=("method", "setting"), title="X4: drift detection and recovery")
    summary("x5", ["macro_f1", "n_classes"], title="X5: QUIC-version shift (both groups scored on the same classes)")
    summary("x6", ["median_ms", "p95_ms", "p99_ms", "pre_median_ms", "embed_median_ms", "decide_median_ms", "throughput_fps", "size_mb", "process_rss_mb", "ms"], title="X6: CPU latency (1 thread)")
    for e in ("a1", "a2", "a5", "a6"):
        d = rd(cfg, e)
        if d is not None: summary(e, sorted(d.metric.unique()), title=f"Ablation {e.upper()}")
    s = rd(cfg, "stats_table")
    if s is not None:
        cols = [c for c in ["exp", "comparison", "setting", "metric", "n", "mean_diff", "ci_lo", "ci_hi", "cohen_d", "test", "p", "p_holm", "significant_holm"] if c in s.columns]
        out.append("## Significance tests (paired over seeds, Holm-corrected within experiment)\n"); out.append(md_table(s[cols].round(4)) + "\n")
    # ---- targets
    t = []
    x2 = rd(cfg, "x2")
    if x2 is not None:
        up = x2[(x2.method == "supervised_upper") & (x2.metric == "macro_f1")].value.mean(); a = x2[(x2.method == "adaptquic") & (x2.metric == "macro_f1") & (x2.setting == "all_k15")].value.mean()
        t.append(dict(target="T1 few-shot within 5 pts of supervised upper bound (22-way, K=15)", value=f"{a:.3f} vs {up:.3f} (gap {100*(up-a):.1f} pts)", met=bool(up - a <= 0.05)))
    x4 = rd(cfg, "x4")
    if x4 is not None:
        g = x4[(x4.method == "adaptquic") & (x4.setting == "stream")].pivot_table(index="seed", columns="metric", values="value")
        if "f1_w45" in g: t.append(dict(target="T2a macro-F1 on W45 within 5 pts of W44 baseline after adaptation", value=f"{g.f1_w45.mean():.3f} vs {g.f1_w44_before.mean():.3f}", met=bool(g.f1_w44_before.mean() - g.f1_w45.mean() <= 0.05)))
        if "far_stable" in g: t.append(dict(target="T2b false-alarm rate < 5% on stable weeks (and W44 control)", value=f"stable {g.far_stable.mean():.3f} / control {g.far_control.mean():.3f}", met=bool(max(g.far_stable.mean(), g.far_control.mean()) < 0.05)))
    x6 = rd(cfg, "x6")
    if x6 is not None:
        g = x6[(x6.method == "eager") & (x6.setting == "per_flow_b1")].pivot_table(index="seed", columns="metric", values="value")
        t.append(dict(target="T3 median per-flow latency <= 5 ms (1 CPU thread)", value=f"{g.median_ms.mean():.2f} ms (p95 {g.p95_ms.mean():.2f})", met=bool(g.median_ms.mean() <= 5)))
    if t: out += ["## Phase 2 targets\n", md_table(pd.DataFrame(t)) + "\n"]
    # ---- comparison with published numbers
    lit = [dict(paper="E2 Universal Embedding (Luxemburk 2025)", reported="94.83% acc., unseen domains (SNI), 33.7M flows", ours="", caveat="different task (domain recognition), data scale, class set"),
           dict(paper="E4 Taming Volatility (Jozsa 2025)", reported="95.2% macro-F1 (federated, 7 classes); 97.5% centralised", ours="", caveat="7 service classes, 2 weeks, federated"),
           dict(paper="E5 CL-MetaFlow (Li 2025)", reported="0.620 macro-F1, 5-way 5-shot", ours="", caveat="VPN/Tor TCP data, not QUIC; different classes"),
           dict(paper="E9 Pettorru (2025)", reported="91.55% acc., compact CNN, 5 classes", ours="", caveat="UC Davis QUIC, 5 Google services, random split")]
    b = rd(cfg, "baselines"); x2 = rd(cfg, "x2"); ours = {}
    if b is not None:
        v = b[(b.method == "adaptquic_proto") & (b.setting == "b44_test")].pivot_table(index="seed", columns="metric", values="value"); ours[0] = f"closed-set b44_test: acc {v.accuracy.mean():.3f}, F1 {v.macro_f1.mean():.3f}"
        v = b[(b.method == "cnn1d_e9") & (b.setting == "b44_test")].pivot_table(index="seed", columns="metric", values="value"); ours[3] = f"our E9-style CNN, b44_test: acc {v.accuracy.mean():.3f}"
        v = b[(b.method == "mlp") & (b.setting == "b44_test")].pivot_table(index="seed", columns="metric", values="value"); ours[1] = f"our MLP baseline, b44_test: F1 {v.macro_f1.mean():.3f}"
    if x2 is not None:
        v = x2[(x2.method == "adaptquic") & (x2.setting == "5way_k5") & (x2.metric == "macro_f1")].value; ours[2] = f"AdaptQUIC 5-way 5-shot (novel QUIC services): F1 {v.mean():.3f}"
    for i, r in enumerate(lit): r["ours"] = ours.get(i, "")
    out += ["## Comparison with existing research (not like-for-like; see caveats)\n", md_table(pd.DataFrame(lit)) + "\n"]
    (P / "tables.md").write_text("\n".join(out)); print("[tables] written to", P / "tables.md")
