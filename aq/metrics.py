import numpy as np
from sklearn.metrics import f1_score, accuracy_score, cohen_kappa_score, roc_auc_score, average_precision_score


def macro_f1(y, p, labels=None):
    return float(f1_score(y, p, labels=labels, average="macro", zero_division=0))


def closed_metrics(y, p):
    return dict(macro_f1=macro_f1(y, p), accuracy=float(accuracy_score(y, p)), kappa=float(cohen_kappa_score(y, p)))


def fpr_at_tpr(score_known, score_unknown, tpr=0.95):
    """score = distance (larger = more unknown). Threshold accepts `tpr` of known; return fraction of unknown accepted."""
    tau = np.quantile(score_known, tpr)
    return float((score_unknown <= tau).mean()), float(tau)


def openset_metrics(score_known, score_unknown, tpr=0.95):
    s = np.concatenate([score_known, score_unknown]); lab = np.r_[np.zeros(len(score_known)), np.ones(len(score_unknown))]
    fpr, tau = fpr_at_tpr(score_known, score_unknown, tpr)
    return dict(auroc=float(roc_auc_score(lab, s)), aupr=float(average_precision_score(lab, s)), fpr95=fpr)
