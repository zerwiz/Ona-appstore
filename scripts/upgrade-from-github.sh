#!/usr/bin/env bash
# ONA Appstore – upgrade existing install from GitHub (pull latest, reinstall deps and menu).
# Usage: curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/upgrade-from-github.sh | bash
# Or: bash upgrade-from-github.sh [install-dir]
set -e
REPO_URL="${REPO_URL:-https://github.com/zerwiz/Ona-appstore.git}"
BRANCH="${BRANCH:-main}"
INSTALL_DIR="${1:-${INSTALL_DIR:-$HOME/.local/share/ona-appstore}}"

echo "ONA Appstore – upgrade from GitHub"
echo "  Dir: $INSTALL_DIR"

if [ ! -d "$INSTALL_DIR" ]; then
  echo "No existing install at $INSTALL_DIR. Running first-time install..."
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd)"
  if [ -x "$SCRIPT_DIR/install-from-github.sh" ]; then
    exec "$SCRIPT_DIR/install-from-github.sh" "$INSTALL_DIR"
  fi
  curl -sL "https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/install-from-github.sh" | bash -s "$INSTALL_DIR"
  exit 0
fi

if [ ! -d "$INSTALL_DIR/.git" ]; then
  echo "Not a git clone; cannot upgrade. Re-run install-from-github.sh to reinstall."
  exit 1
fi

echo "Pulling latest from $BRANCH..."
git -C "$INSTALL_DIR" fetch origin
git -C "$INSTALL_DIR" checkout "$BRANCH"
git -C "$INSTALL_DIR" pull --rebase origin "$BRANCH"

# Re-run project update script (deps, menu, icon cache)
if [ -x "$INSTALL_DIR/scripts/update.sh" ]; then
  "$INSTALL_DIR/scripts/update.sh"
fi

# Reinstall Electron deps if present
if [ -f "$INSTALL_DIR/systems/store-electron/package.json" ] && command -v npm >/dev/null 2>&1; then
  (cd "$INSTALL_DIR/systems/store-electron" && npm install --no-audit --no-fund)
fi

echo "Upgrade complete."
