#!/usr/bin/env bash
# ONA Appstore – install: dependencies + desktop entry and icon (application menu).
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STORE_APP="$ROOT/systems/store-app"

echo "Installing ONA Appstore..."

# Python deps (store-app)
PYTHON="${PYTHON:-$(command -v python3)}"
if ! "$PYTHON" -c "import requests" 2>/dev/null; then
  echo "Installing Python dependency: requests"
  "$PYTHON" -m pip install --user requests 2>/dev/null || "$PYTHON" -m pip install requests
fi

# Install to application menu (desktop + icon)
if [ -x "$STORE_APP/install-to-menu.sh" ]; then
  "$STORE_APP/install-to-menu.sh"
else
  echo "Warning: $STORE_APP/install-to-menu.sh not found or not executable"
fi

# Optional: refresh icon cache so menu shows icon immediately
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
  ICONS="$HOME/.local/share/icons/hicolor"
  if [ -d "$ICONS" ]; then
    gtk-update-icon-cache -f -q "$ICONS" 2>/dev/null || true
  fi
fi

echo "Install complete. Run ./scripts/start.sh to start the store, or launch 'ONA Appstore' from your application menu."
