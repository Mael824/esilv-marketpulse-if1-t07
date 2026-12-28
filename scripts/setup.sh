#!/usr/bin/env bash
# Create the virtual environment and install the dependencies.
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

echo "Environment ready. Activate it with: source .venv/bin/activate"