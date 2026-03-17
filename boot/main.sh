#!/bin/bash
# ONA Appstore – primary bootstrap script
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

# Load environment
[ -f "$SCRIPT_DIR/env-loader.sh" ] && . "$SCRIPT_DIR/env-loader.sh"

echo "ONA Appstore bootstrap: $ROOT_DIR"
# Add service startup here (e.g. start API, worker) per services.yaml
