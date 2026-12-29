#!/usr/bin/env bash
# Start the dashboard. Use "--source sample" to work without internet.
set -euo pipefail

cd "$(dirname "$0")/.."
.venv/bin/python -m src.app.dashboard "$@"