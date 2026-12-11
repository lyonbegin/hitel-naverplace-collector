#!/bin/bash
set -eu
PORT=9555
ROOT="$HOME/HITEL-NaverPlace-mac"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if [ "$(uname -s)" != Darwin ]; then echo "macOS required"; exit 1; fi
if [ ! -x "$CHROME" ]; then echo "Google Chrome not found"; exit 1; fi
if curl --fail --silent --max-time 2 "http://127.0.0.1:$PORT/json/version" >/dev/null; then echo "Existing local CDP is ready"; exit 0; fi
if lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then echo "Port $PORT already in use; inspect before proceeding"; exit 1; fi
mkdir -p "$ROOT/chrome-profile"
"$CHROME" --remote-debugging-address=127.0.0.1 --remote-debugging-port="$PORT" --user-data-dir="$ROOT/chrome-profile" about:blank >"$ROOT/chrome.log" 2>&1 &
for i in $(seq 1 20); do
  if curl --fail --silent --max-time 1 "http://127.0.0.1:$PORT/json/version" >/dev/null; then
    echo "Local CDP ready on $PORT"; exit 0
  fi
  sleep 1
done
echo "CDP not ready; inspect $ROOT/chrome.log"; exit 1
