#!/bin/bash
# Load environment configs from /configs. Safe to source from main.sh.
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIGS_DIR="$ROOT_DIR/configs"
if [ -d "$CONFIGS_DIR" ]; then
  for f in "$CONFIGS_DIR"/*.env; do
    [ -f "$f" ] && set -a && . "$f" && set +a
  done
fi
