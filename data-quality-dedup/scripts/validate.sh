#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

[ -f README.md ]
[ -f .env.example ]
[ -f configs/default.json ]
[ -f examples/sample_records.json ]
[ -f src/data_quality_dedup/cli.py ]

if rg -n "(API_KEY|SECRET|TOKEN|PASSWORD)\s*=\s*['\"][^'\"]+['\"]" src tests README.md >/dev/null 2>&1; then
  echo "Potential secret found"
  exit 1
fi

for path in configs/default.json examples/sample_records.json scripts/validate.sh; do
  if ! rg -F "${path}" README.md >/dev/null; then
    echo "README missing reference to ${path}"
    exit 1
  fi
done

echo "Validation checklist passed"
