#!/bin/bash
set -eu
[ "$(uname -s)" = Darwin ] || exit 1
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$HOME/HITEL-NaverPlace-Collector"
curl -fsS --max-time 3 http://127.0.0.1:9555/json/version >/dev/null
mkdir -p "$ROOT"
python3 -m venv "$ROOT/.venv"
"$ROOT/.venv/bin/python" -m pip install -r "$HERE/requirements.txt"
"$ROOT/.venv/bin/python" "$HERE/preflight.py"
