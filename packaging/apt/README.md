# APT repository for ONA Appstore

This folder is used to build and host an APT repo so users can install and upgrade ONA Appstore with `apt update` and `apt upgrade`.

## For users: add repo and install/upgrade

One-time add the repo (then `apt update` / `apt upgrade` will see the package):

```bash
curl -sL https://raw.githubusercontent.com/zerwiz/Ona-appstore/main/scripts/add-apt-repo.sh | sudo bash
sudo apt update
sudo apt install ona-appstore
```

Upgrade later:

```bash
sudo apt update
sudo apt upgrade
```

If you host the repo at a different URL:

```bash
sudo bash add-apt-repo.sh https://your-server.com/apt
sudo apt update && sudo apt install ona-appstore
```

## For maintainers: build .deb and generate repo

1. **Build the .deb** (Electron app):

   ```bash
   cd systems/store-electron
   npm install
   npm run dist
   ```

   The .deb is in `systems/store-electron/dist/` (e.g. `ona-appstore_1.0.0_amd64.deb`).

2. **Generate the APT repo layout** in a directory (e.g. `apt-repo/`):

   ```bash
   bash packaging/apt/generate-repo.sh path/to/ona-appstore_1.0.0_amd64.deb apt-repo/
   ```

   This creates `apt-repo/dists/`, `apt-repo/pool/`, and `apt-repo/Release`.

3. **Host the contents of `apt-repo/`** at a URL (e.g. GitHub Pages: put `apt-repo/` contents in a branch or in `docs/apt/` and set base URL to `https://user.github.io/Ona-appstore/apt` or similar).

4. **When releasing a new version**: build a new .deb, run `generate-repo.sh` again with the new .deb (and existing ones if you keep old versions), re-upload. Then users get the update on `apt update && apt upgrade`.

## Repo layout (generated)

- `dists/stable/Release` – APT metadata
- `dists/stable/main/binary-amd64/Packages.gz` – package index
- `pool/main/o/ona-appstore/*.deb` – .deb files
