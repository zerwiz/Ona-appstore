#!/usr/bin/env bash
# Generate APT repo layout (dists + pool) from one or more .deb files.
# Usage: ./generate-repo.sh file.deb [file2.deb ...] output-dir/
# Example: ./generate-repo.sh ../../systems/store-electron/dist/*.deb apt-repo/
set -e
if [ $# -lt 2 ]; then
  echo "Usage: $0 file.deb [file2.deb ...] output-dir/"
  exit 1
fi
OUTDIR="${*: -1}"
mkdir -p "$OUTDIR"
# All args except last are .deb files
DEBS=("${@:1:$#-1}")

POOL="$OUTDIR/pool/main/o/ona-appstore"
DISTS="$OUTDIR/dists/stable/main/binary-amd64"
mkdir -p "$POOL"
mkdir -p "$DISTS"

for deb in "${DEBS[@]}"; do
  [ -f "$deb" ] || continue
  cp "$deb" "$POOL/"
done

cd "$OUTDIR"
dpkg-scanpackages -m pool/main/ /dev/null | gzip -9c > "$DISTS/Packages.gz"

# Release file (minimal so apt doesn't complain)
cat > "$OUTDIR/dists/stable/Release" << EOF
Origin: ONA Appstore
Label: ona-appstore
Codename: stable
Architectures: amd64
Components: main
Description: ONA Appstore desktop app
EOF

echo "Repo generated in $OUTDIR. Serve this directory over HTTPS and use add-apt-repo.sh with that base URL."
