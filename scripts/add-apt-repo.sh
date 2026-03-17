#!/usr/bin/env bash
# ONA Appstore – add APT repository so apt update / apt upgrade install/upgrade the app.
# Run with sudo or as root.
# Usage: sudo bash add-apt-repo.sh [base-url]
# Example: sudo bash add-apt-repo.sh https://zerwiz.github.io/Ona-appstore/apt
set -e
BASE_URL="${1:-https://zerwiz.github.io/Ona-appstore/apt}"
LIST_FILE="/etc/apt/sources.list.d/ona-appstore.list"
CODENAME="${APT_CODENAME:-stable}"

echo "Adding ONA Appstore APT repo: $BASE_URL"

echo "deb [trusted=yes] $BASE_URL $CODENAME main" > "$LIST_FILE"
echo "Wrote $LIST_FILE"

echo "Running apt update..."
apt-get update

echo "Done. Install or upgrade with:"
echo "  sudo apt install ona-appstore   # first time"
echo "  sudo apt upgrade                # upgrade all (including ona-appstore)"
