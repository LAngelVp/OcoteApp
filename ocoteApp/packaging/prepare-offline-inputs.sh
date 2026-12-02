#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="$ROOT/backend/.venv/Scripts/python.exe"
if [[ ! -f "$PYTHON" ]]; then
  printf '%s\n' 'Falta backend/.venv con Python3.13.12 y el lock instalado.' >&2
  exit 1
fi
unset PGPASSWORD
export PYTHONDONTWRITEBYTECODE=1
exec "$PYTHON" -I -B "$ROOT/packaging/ocote_release_tools.py" prepare-inputs "$@"