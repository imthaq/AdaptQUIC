#!/usr/bin/env bash
# Full pipeline after data is built.  Usage: bash scripts/run_all.sh [profile]   (profile: full | fast | smoke)
set -euo pipefail
P=${1:-full}; export PYTHONPATH=.
for c in train baselines x1 x2 x3 x4 x5 x6 analyze; do echo "=== $c ==="; python -m aq.cli $c --profile $P; done
python -m aq.cli ablate --profile $P
python -m aq.cli stats --profile $P; python -m aq.cli figures --profile $P; python -m aq.cli tables --profile $P
