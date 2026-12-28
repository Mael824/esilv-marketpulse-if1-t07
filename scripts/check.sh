#!/usr/bin/env bash
# Run the same checks as the CI. The virtual environment must be active.
set -euo pipefail

cd "$(dirname "$0")/.."

python -m ruff check .
python -m ruff format --check .
python -m pytest -q
