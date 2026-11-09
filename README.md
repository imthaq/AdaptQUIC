# AdaptQUIC - Phase 3 (Computer Networks research project, FAST-NUCES)
Adaptive protocol learning for QUIC: ArcFace 1D-ResNet backbone + prototypical few-shot head + open-set gate + MMD->ADWIN drift monitor with LoRA adapters.
Data: CESNET-QUIC22 (weeks 44-47) through `cesnet-datazoo`.

## Environment
Python 3.13.16
cesnet-datazoo                        0.2.0
cesnet-models                         0.4.1
numpy                                 2.4.6
pandas                                2.2.3
pandas-datareader                     0.11.1
pandas-gbq                            0.30.0
pandas-stubs                          2.2.3.250527
river                                 0.26.1
scikit-image                          0.25.2
scikit-learn                          1.6.1
torch                                 2.14.1+cu130
torchao                               0.10.0
torchaudio                            2.11.0+cu130
torchcodec                            0.17.0+cu130
torchdata                             0.11.0
torchsummary                          1.5.1
torchtune                             0.6.1
torchvision                           0.29.1+cu130
Tesla T4


## Reproduce
```bash
pip install -r requirements.txt
export PYTHONPATH=.
python -m aq.cli verify                 # inspect the real dataset (downloads the XS size once)
python -m aq.cli extract                # 4 weekly .npz files
python -m aq.cli build                  # classes, base/novel split, splits manifest, scaler
bash scripts/run_all.sh full            # train -> baselines -> X1..X6 -> ablations -> stats -> figures -> tables
```
Smoke test of the whole pipeline on synthetic data (minutes, CPU): `python -m aq.cli extract --synthetic --profile smoke && python -m aq.cli build --profile smoke && bash scripts/run_all.sh smoke`

Seeds are 0..9 (`seeds` in `config.yaml`); all settings live in `config.yaml`. Every number in the report comes from `results/*.csv` (`results/tables.md` is generated).

## 1. Scope decisions and "Changes from Phase 2" (required by Phase 3 item 1)

Copy this table into the report. Add your instructor's feedback in the last row; I could not see it.

| # | Phase 2 plan | What Phase 3 implements | Reason |
|---|---|---|---|
| 1 | M1 backbone: ArcFace 1D-ResNet (+ LoRA) | Implemented (≈0.92 M params, 20.5 k LoRA params at r=4) | — |
| 2 | M2 prototypical few-shot head | Implemented, 5-way episodic and 22-way | — |
| 3 | M3 open-set gate (τ at 95 % TPR) | Implemented, calibrated on validation known flows | — |
| 4 | M4 drift monitor (MMD → ADWIN) + uncertainty-sampled LoRA update | Implemented (`aq/drift.py`) | — |
| 5 | M5 class-conditioned PPO controller (Stage C), Mininet/aioquic | **Descoped to future work** | Phase 2 marked it optional; it cannot be made reproducible in 2 days |
| 6 | Pipeline B (public E2 pre-trained weights) | Not used; Pipeline A (ArcFace trained by us, W44 only) | Weight-isolation is cleaner and avoids W44/45 leakage |
| 7 | CDTF-style baseline | **Triplet-loss backbone + prototypes** ("STP only"; no dual-branch masking) | Cheap, honest approximation |
| 8 | MLP on 283 features (E4) | MLP on 16 stats + flattened 30×3 sequence (106 features) | The 283 E4 features need raw handshake fields not kept here |
| 9 | E9 CNN | 1D-CNN over the 16-stat vector | Mirrors E9's input |
| 10 | SHAP | Channel / packet-position **occlusion** attribution (`analyze`) | Dependency-free, cheap |
| 11 | Mice/elephant by >100 pkts | Flow-length bins from `PACKETS+PACKETS_REV` | Only first 30 packets are in the PPI; total count is a separate datazoo column |
| 12 | X5 version split | Runs only if enough non-main QUIC versions exist (else writes `x5_skipped.txt`) | Depends on the real version mix |
| 13 | X7/X8 | Not run | Need Stage C / hardware |
| 14 | Dataset | Random per-class **subsample** of the XS size (caps in `config.yaml`) | Compute/time |
| 15 | Periodic-retrain baseline | Run for `retrain_seeds` (=3) seeds only | Cost |
| 16 | *Instructor feedback from class* | **← write it here and how you addressed it** | Required wording of Phase 3 item 1 |

---