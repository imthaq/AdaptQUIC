"""Shared helpers: config loading, seeding, result logging."""
import copy, json, os, random
from pathlib import Path
import numpy as np
import pandas as pd
import torch
import yaml


def deep_update(base, upd):
    out = copy.deepcopy(base)
    for k, v in upd.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_update(out[k], v)
        else:
            out[k] = v
    return out


def load_cfg(path="config.yaml", profile="full"):
    cfg = yaml.safe_load(open(path))
    profiles = cfg.pop("profiles", {})
    if profile not in profiles:
        raise SystemExit(f"unknown profile {profile!r}; choose from {list(profiles)}")
    cfg = deep_update(cfg, profiles[profile])
    cfg["profile"] = profile
    # smoke profile writes into its own folders so it never mixes with real results
    if profile == "smoke":
        for k in ("raw", "processed", "results", "figures", "ckpt"):
            cfg["paths"][k] = cfg["paths"][k].replace("data/", "data_smoke/").replace("results", "results_smoke") \
                .replace("figures", "figures_smoke").replace("checkpoints", "checkpoints_smoke")
    for k in ("processed", "results", "figures", "ckpt"):
        Path(cfg["paths"][k]).mkdir(parents=True, exist_ok=True)
    return cfg


def seed_all(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def device():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def log_rows(cfg, exp, rows):
    """Append long-format rows (exp, method, setting, seed, metric, value) to results/<exp>.csv."""
    if not rows:
        return
    path = Path(cfg["paths"]["results"]) / f"{exp}.csv"
    df = pd.DataFrame(rows)
    df.to_csv(path, mode="a", header=not path.exists(), index=False)


def reset_results(cfg, exp):
    path = Path(cfg["paths"]["results"]) / f"{exp}.csv"
    if path.exists():
        path.unlink()


def read_results(cfg, exp):
    return pd.read_csv(Path(cfg["paths"]["results"]) / f"{exp}.csv")


def save_json(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    json.dump(obj, open(path, "w"), indent=2, default=str)
