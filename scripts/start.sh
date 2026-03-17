#!/usr/bin/env bash
# ONA Appstore – start the store app (GUI). Runs in background; use stop.sh to stop.
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STORE_APP="$ROOT/systems/store-app"
PID_FILE="$ROOT/scripts/.store-app.pid"

if [ -f "$PID_FILE" ]; then
  OLD_PID=$(cat "$PID_FILE")
  if kill -0 "$OLD_PID" 2>/dev/null; then
    echo "ONA Appstore is already running (PID $OLD_PID). Use ./scripts/stop.sh to stop it."
    exit 0
  fi
  rm -f "$PID_FILE"
fi

cd "$STORE_APP"
if [ ! -f main.py ]; then
  echo "Error: store-app not found at $STORE_APP"
  exit 1
fi

PYTHON="${PYTHON:-$(command -v python3)}"
nohup "$PYTHON" main.py </dev/null >/dev/null 2>&1 &
echo $! > "$PID_FILE"
echo "ONA Appstore started (PID $(cat "$PID_FILE")). Use ./scripts/stop.sh to stop."
