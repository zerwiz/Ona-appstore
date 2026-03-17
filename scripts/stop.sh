#!/usr/bin/env bash
# ONA Appstore – stop the store app (kill process started by start.sh).
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PID_FILE="$ROOT/scripts/.store-app.pid"

if [ ! -f "$PID_FILE" ]; then
  echo "ONA Appstore is not running (no PID file)."
  exit 0
fi

PID=$(cat "$PID_FILE")
rm -f "$PID_FILE"

if kill -0 "$PID" 2>/dev/null; then
  kill "$PID" 2>/dev/null || kill -9 "$PID" 2>/dev/null
  echo "ONA Appstore stopped (PID $PID)."
else
  echo "ONA Appstore was not running (stale PID $PID)."
fi
