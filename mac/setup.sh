#!/bin/bash
set -eu
[ "$(uname -s)" = Darwin ] || { echo "macOS required"; exit 1; }
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$HOME/HITEL-NaverPlace-mac"
mkdir -p "$ROOT/database-v1"
python3 -m venv "$ROOT/.venv"
"$ROOT/.venv/bin/python" -m pip install -r "$HERE/requirements.txt"
"$ROOT/.venv/bin/python" "$HERE/init-db.py"
bash "$HERE/check-environment.sh"
