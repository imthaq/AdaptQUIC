"""python -m aq.cli <command> [--profile smoke|fast|full] [--synthetic]"""
import argparse, json
import numpy as np
from .utils import load_cfg


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--profile", default="full"); ap.add_argument("--config", default="config.yaml")
    ap.add_argument("--synthetic", action="store_true", help="use fake data (smoke test only)"); ap.add_argument("--weeks", type=int, nargs="*")
    ap.add_argument("--which", nargs="*"); ap.add_argument("--inject", action="store_true")
    a = ap.parse_args(); cfg = load_cfg(a.config, a.profile)
    from . import data, experiments as E, reporting as Rp
    c = a.cmd
    if c == "verify":                                       # inspect the real dataset BEFORE the big extraction
        from cesnet_datazoo.datasets import CESNET_QUIC22
        from cesnet_datazoo.config import DatasetConfig, AppSelection
        ds = CESNET_QUIC22(cfg["paths"]["raw"], size=cfg["data"]["size"]); print("metadata other fields:", ds.metadata.other_fields)
        dc = DatasetConfig(dataset=ds, apps_selection=AppSelection.ALL_KNOWN, train_period_name="W-2022-44", need_val_set=False, need_test_set=False,
                           train_size=5000, return_other_fields=True, train_workers=0); ds.set_dataset_config_and_initialize(dc)
        df = ds.get_train_df(flatten_ppi=True); print(df.shape); print(list(df.columns[:6]), "...", list(df.columns[90:]))
        print(df[["APP", "QUIC_VERSION", "PACKETS", "PACKETS_REV", "PPI_LEN"]].head()); print("QUIC_VERSION values:", df.QUIC_VERSION.value_counts().to_dict())
        print("first flow  IPT:", df.iloc[0][[f"IPT_{i}" for i in range(1, 11)]].tolist()); print("            DIR:", df.iloc[0][[f"DIR_{i}" for i in range(1, 11)]].tolist())
        print("            SIZE:", df.iloc[0][[f"SIZE_{i}" for i in range(1, 11)]].tolist()); print("apps:", df.APP.nunique(), "background:", [x for x in df.APP.unique() if "background" in x])
    elif c == "extract":
        if a.synthetic: data.make_synthetic(cfg); print("synthetic weeks written")
        else:
            for w in (a.weeks or cfg["data"]["weeks"]): print(w, data.extract_week(cfg, w))
    elif c == "build": print(json.dumps(data.build_dataset(cfg), indent=1)[:2500])
    else:
        ds = data.DS(cfg)
        if c == "train": E.cmd_train(cfg, ds)
        elif c == "baselines": E.cmd_baselines(cfg, ds)
        elif c == "x1": E.cmd_x1(cfg, ds)
        elif c == "x2": E.cmd_x2(cfg, ds)
        elif c == "x3": E.cmd_x3(cfg, ds)
        elif c == "x4": E.cmd_x4(cfg, ds)
        elif c == "x5": E.cmd_x5(cfg, ds)
        elif c == "x6": E.cmd_x6(cfg, ds)
        elif c == "ablate": E.cmd_ablate(cfg, ds, tuple(a.which) if a.which else ("a1", "a2", "a5", "a6"))
        elif c == "analyze": E.cmd_analyze(cfg, ds)
        elif c == "stats": Rp.cmd_stats(cfg)
        elif c == "figures": Rp.cmd_figures(cfg)
        elif c == "tables": Rp.cmd_tables(cfg)
        else: raise SystemExit(f"unknown command {c}")


if __name__ == "__main__":
    main()
