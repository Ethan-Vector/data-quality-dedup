#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

export PYTHONPYCACHEPREFIX="${PYTHONPYCACHEPREFIX:-.pycache}"

python3 -m py_compile src/data_quality_dedup/*.py tests/test_*.py
PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_*.py' >/dev/null

echo "Lint checks passed (compile + import checks)."
