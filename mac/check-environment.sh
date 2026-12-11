#!/bin/bash
set -eu
[ "$(uname -s)" = Darwin ] || { echo "macOS required"; exit 1; }
echo "Host: $(hostname)"
echo "Architecture: $(uname -m)"
command -v python3
python3 --version
echo "Checking existing CDP endpoints (read-only)"
for port in 9555 9777; do
  if curl -fsS --max-time 2 "http://127.0.0.1:$port/json/version" >/dev/null; then
    echo "$port: ready"
  else
    echo "$port: unavailable"
  fi
done
python3 -c 'import sqlite3; print("SQLite:", sqlite3.sqlite_version)'
python3 -c 'import playwright; print("Playwright: installed")' || echo "Playwright: missing in current Python"
