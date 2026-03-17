#!/usr/bin/env bash
# ONA Appstore – download from GitHub and install (first-time or reinstall).
# Usage: curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/install-from-github.sh | bash
# Or: bash install-from-github.sh [install-dir]
set -e
REPO_URL="${REPO_URL:-https://github.com/zerwiz/Ona-appstore.git}"
BRANCH="${BRANCH:-main}"
INSTALL_DIR="${1:-${INSTALL_DIR:-$HOME/.local/share/ona-appstore}}"

echo "ONA Appstore – install from GitHub"
echo "  Repo: $REPO_URL"
echo "  Dir:  $INSTALL_DIR"

mkdir -p "$(dirname "$INSTALL_DIR")"
if [ -d "$INSTALL_DIR/.git" ]; then
  echo "Already cloned; pulling latest..."
  git -C "$INSTALL_DIR" fetch origin
  git -C "$INSTALL_DIR" checkout "$BRANCH"
  git -C "$INSTALL_DIR" pull --rebase origin "$BRANCH"
else
  echo "Cloning..."
  git clone --depth 1 --branch "$BRANCH" "$REPO_URL" "$INSTALL_DIR"
fi

# Run project install script (deps + menu entry)
if [ -x "$INSTALL_DIR/scripts/install.sh" ]; then
  "$INSTALL_DIR/scripts/install.sh"
else
  echo "Warning: scripts/install.sh not found; skipping app menu install."
fi

# Optional: install Electron app (npm install + desktop entry)
if [ -f "$INSTALL_DIR/systems/store-electron/package.json" ]; then
  if command -v npm >/dev/null 2>&1; then
    (cd "$INSTALL_DIR/systems/store-electron" && npm install --no-audit --no-fund)
    echo "Electron app ready. Run: cd $INSTALL_DIR/systems/store-electron && npm start"
  fi
fi

echo "Done. Installed to $INSTALL_DIR"
echo "  Start store: $INSTALL_DIR/scripts/start.sh"
echo "  Or Electron: cd $INSTALL_DIR/systems/store-electron && npm start"
