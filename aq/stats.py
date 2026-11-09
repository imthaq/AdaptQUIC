"""Phase 2, Step 9: Shapiro-Wilk -> paired t / Wilcoxon, Holm-Bonferroni, Cohen's d, bootstrap CI."""
import numpy as np
import pandas as pd
from scipy import stats as st


def bootstrap_ci(x, n=1000, seed=0):
    rng = np.random.default_rng(seed); x = np.asarray(x)
    m = [rng.choice(x, len(x), replace=True).mean() for _ in range(n)]
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


def paired_test(a, b=None):
    """a, b: arrays paired by seed. b=None -> one-sample test of a against 0."""
    a = np.asarray(a, float); d = a if b is None else a - np.asarray(b, float)
    n = len(d); out = dict(n=n, mean_diff=float(d.mean()), cohen_d=float(d.mean() / d.std(ddof=1)) if n > 1 and d.std(ddof=1) > 0 else np.nan)
    out["ci_lo"], out["ci_hi"] = bootstrap_ci(d) if n > 1 else (np.nan, np.nan)
    if n < 3 or np.allclose(d, 0):
        out.update(test="n/a", p=1.0 if np.allclose(d, 0) else np.nan); return out
    sw = st.shapiro(d).pvalue if n >= 3 and d.std() > 0 else 1.0
    if sw > 0.05:
        out.update(test="paired t", p=float(st.ttest_1samp(d, 0).pvalue))
    else:
        try: out.update(test="Wilcoxon", p=float(st.wilcoxon(d).pvalue))
        except ValueError: out.update(test="Wilcoxon", p=1.0)
    out["shapiro_p"] = float(sw)
    return out


def holm(pvals, alpha=0.05):
    p = np.asarray(pvals, float); order = np.argsort(np.where(np.isnan(p), 2, p)); m = int(np.sum(~np.isnan(p)))
    adj = np.full(len(p), np.nan); run = 0.0
    for rank, i in enumerate(order[:m]):
        run = max(run, (m - rank) * p[i]); adj[i] = min(1.0, run)
    return adj


def compare(df, exp, setting, metric, a, b=None, label=None):
    """df: long results. Pair `a` vs `b` (methods) over seeds for one setting/metric."""
    g = df[(df.setting == setting) & (df.metric == metric)]
    va = g[g.method == a].set_index("seed").value
    if b is None:
        r = paired_test(va.values)
    else:
        vb = g[g.method == b].set_index("seed").value; common = va.index.intersection(vb.index)
        r = paired_test(va.loc[common].values, vb.loc[common].values)
    r.update(exp=exp, setting=setting, metric=metric, method_a=a, method_b=b if b else "0", comparison=label or f"{a} vs {b or 0}",
             mean_a=float(va.mean()))
    return r
