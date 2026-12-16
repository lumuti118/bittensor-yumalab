#!/usr/bin/env bash
# YumaLab 60-second demo — $0, offline, no wallet, no TAO, stdlib only.
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONPATH=src
echo "== 1) Tests =="; python3 -m unittest discover -s tests -v
echo "== 2) Analyze bundled synthetic snapshot (planted copycat: validator 5) =="
python3 -m yumalab analyze data/sample_metagraph.json --out /tmp/yumalab-report.html --json-out /tmp/yumalab-analysis.json
echo "== 3) Stress scenario: collusion pumps miner 0 =="
python3 -m yumalab scenario data/sample_metagraph.json --name collusion | head -40
echo "Report: /tmp/yumalab-report.html  JSON: /tmp/yumalab-analysis.json"
