#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DIST_DIR="$REPO_ROOT/dist"

mkdir -p "$DIST_DIR"

cd "$REPO_ROOT"
if [ -d .venv ]; then
  .venv/bin/python -m build >/dev/null 2>&1 || true
fi

tar -czf "$DIST_DIR/release.tar.gz" \
  --exclude='.venv' \
  --exclude='__pycache__' \
  --exclude='.pytest_cache' \
  --exclude='.ruff_cache' \
  .

echo "Created package at $DIST_DIR/release.tar.gz"
