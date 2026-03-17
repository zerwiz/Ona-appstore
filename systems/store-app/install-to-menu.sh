#!/usr/bin/env bash
# Install ONA Appstore into the user's application menu (desktop entry + icon).
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_ID="org.ona.Store"
APPS_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
ICONS_DIR="$HOME/.local/share/icons/hicolor/scalable/apps"

mkdir -p "$APPS_DIR"
mkdir -p "$ICONS_DIR"

# Resolve python3 and main.py
PYTHON="$(command -v python3)"
MAIN_PY="$SCRIPT_DIR/main.py"
if [ ! -f "$MAIN_PY" ]; then
  echo "Error: main.py not found at $MAIN_PY"
  exit 1
fi

# Install icon
ICON_SRC="$SCRIPT_DIR/icons/$APP_ID.svg"
if [ -f "$ICON_SRC" ]; then
  cp "$ICON_SRC" "$ICONS_DIR/$APP_ID.svg"
  echo "Installed icon: $ICONS_DIR/$APP_ID.svg"
else
  echo "Warning: Icon not found at $ICON_SRC"
fi

# Write .desktop with absolute Exec
DESKTOP="$APPS_DIR/$APP_ID.desktop"
cat > "$DESKTOP" << EOF
[Desktop Entry]
Name=ONA Appstore
Comment=Browse and install apps from GitHub and other sources
Exec=$PYTHON $MAIN_PY
Icon=$APP_ID
Terminal=false
Type=Application
Categories=System;PackageManager;
Keywords=store;app;install;ona;
Path=$SCRIPT_DIR
EOF

echo "Installed desktop entry: $DESKTOP"
echo "ONA Appstore should now appear in your application menu."
