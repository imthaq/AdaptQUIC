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
       "protonet_mlp": "#5aa469", "finetune_full": "#d1495b", "triplet_proto_cdtf_stp": "#00798c", "supervised_upper": "#000000",
       "adaptquic_gate": "#1b6ca8", "msp": "#e6a23c", "knn_dist_ce": "#5aa469", "mmd_only": "#8e6bbf", "adwin_only": "#c0504d", "driftguard_style": "#d1495b"}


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
        if res:
            p = holm([r["p"] for r in res])
            for r, pa in zip(res, p): r["p_holm"] = pa; r["significant_holm"] = bool(pa < 0.05) if not np.isnan(pa) else False
            out.extend(res)
    ks = cfg["fewshot"]["k_list"]
    add("x1", [("gap", "f1_gap", m, None) for m in ("rf", "adaptquic")])
    add("x2", [(f"5way_k{k}", "macro_f1", "adaptquic", b) for k in ks for b in ("protonet_raw", "protonet_mlp", "ce_proto", "triplet_proto_cdtf_stp", "finetune_full")] +
              [(f"all_k{k}", "macro_f1", "adaptquic", b) for k in ks for b in ("protonet_raw", "ce_proto", "triplet_proto_cdtf_stp")])
    add("x3", [(f"{s}_u{int(f*100)}", "auroc", "adaptquic_gate", b) for s in ("indist", "temporal") for f in cfg["openset"]["fractions"] for b in ("msp", "knn_dist_ce")] +
              [(f"{s}_u{int(f*100)}", "fpr95", "adaptquic_gate", b) for s in ("indist", "temporal") for f in cfg["openset"]["fractions"] for b in ("msp", "knn_dist_ce")])
    add("x4", [("stream", m, "adaptquic", b) for m in ("f1_w45", "f1_w46", "f1_w47", "f1_w44_after", "labels_total", "far_stable", "far_control", "detect_delay_flows")
               for b in ("static", "mmd_only", "adwin_only", "driftguard_style")] + [("stream_injected", "f1_w46", "adaptquic", "static")])
    add("a1", [("fewshot", m, "arcface", b) for m in ("f1_5way_k5", "f1_all_k5", "auroc_u30") for b in ("cross_entropy", "triplet", "random_init")])
    add("a2", [("stream", m, "adapt_lora", b) for m in ("f1_w45", "f1_w46", "f1_w47", "bwt") for b in ("adapt_full", "adapt_last")])
    add("a5", [(f"M{M}", m, "query_entropy", "query_random") for M in (25, 50, 100, 200) for m in ("f1_w45", "f1_w46")])
    add("a6", [("robustness", m, "jitter_on", "jitter_off") for m in ("f1_w45", "f1_w46", "f1_w47", "f1_server_perturbed", "f1_5way_k5")])
    add("baselines", [(sp, "macro_f1", "adaptquic_proto", b) for sp in ("b44_test", "b45_eval", "b46_eval", "b47_eval") for b in ("rf", "mlp", "cnn1d_e9", "resnet_ce", "arcface_knn_e2")])
    g = rd(cfg, "x3")
    if g is not None:                                                   # A3 gate on/off
        res = [compare(g, "a3", f"indist_u{u}", "openset_f1", "gate_on", "gate_off") for u in (10, 30, 50)]
        p = holm([r["p"] for r in res]); [r.update(p_holm=pa, significant_holm=bool(pa < 0.05)) for r, pa in zip(res, p)]; out.extend(res)
    pd.DataFrame(out).to_csv(Path(cfg["paths"]["results"]) / "stats_table.csv", index=False); print(f"[stats] {len(out)} comparisons -> stats_table.csv")

