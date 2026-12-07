#!/usr/bin/env bash
# NGAO — Generate weekly risk digest using the Python analytics engine
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "Running anomaly engine..."
python3 analytics/anomaly_engine.py

echo ""
echo "Running exit-risk scorer..."
python3 analytics/exit_risk.py

echo ""
echo "Digest generation complete."
