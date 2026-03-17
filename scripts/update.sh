#!/usr/bin/env bash
# ONA Appstore – update: pull latest (if git repo), reinstall deps, refresh menu/icon.
set -e
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STORE_APP="$ROOT/systems/store-app"

echo "Updating ONA Appstore..."

# Optional: git pull
if [ -d "$ROOT/.git" ]; then
  git -C "$ROOT" pull --rebase 2>/dev/null || true
fi

# Reinstall Python deps
PYTHON="${PYTHON:-$(command -v python3)}"
for req in "$STORE_APP/requirements.txt"; do
  if [ -f "$req" ]; then
    echo "Installing dependencies from $req"
    "$PYTHON" -m pip install --user -r "$req" 2>/dev/null || "$PYTHON" -m pip install -r "$req"
  fi
done

# Refresh desktop entry and icon
if [ -x "$STORE_APP/install-to-menu.sh" ]; then
  "$STORE_APP/install-to-menu.sh"
fi

# Refresh icon cache
if command -v gtk-update-icon-cache >/dev/null 2>&1; then
  ICONS="$HOME/.local/share/icons/hicolor"
  [ -d "$ICONS" ] && gtk-update-icon-cache -f -q "$ICONS" 2>/dev/null || true
fi

echo "Update complete."
