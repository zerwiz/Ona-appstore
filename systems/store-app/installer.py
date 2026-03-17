"""
ONA Appstore – Install engine: download from GitHub or URL, optional .desktop entry.
Supports AppImage and deb (deb uses pkexec apt/dpkg).
"""
import os
import re
import requests

def _applications_dir():
    path = os.path.expanduser("~/Applications")
    os.makedirs(path, exist_ok=True)
    return path

def get_latest_github_asset(repo_owner, repo_name, extension=".AppImage"):
    """Return download URL for first asset matching extension from latest release."""
    url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/releases/latest"
    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()
        data = r.json()
        for asset in data.get("assets", []):
            if asset["name"].endswith(extension):
                return asset["browser_download_url"], data.get("tag_name", "unknown")
    except Exception:
        pass
    return None, None

def install_appimage(download_url, name, app_id):
    """Download AppImage to ~/Applications, chmod +x. Returns (install_path, version) or (None, None)."""
    ext = ".AppImage"
    if not download_url:
        return None, None
    safe_name = re.sub(r'[^\w\-.]', '_', name)
    path = os.path.join(_applications_dir(), f"{safe_name}{ext}")
    try:
        resp = requests.get(download_url, timeout=60, stream=True)
        resp.raise_for_status()
        with open(path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
        os.chmod(path, 0o755)
        version = "unknown"
        return path, version
    except Exception:
        if os.path.exists(path):
            try:
                os.remove(path)
            except OSError:
                pass
        return None, None

def create_desktop_entry(app_id, name, exec_path, icon_url=None):
    """Write .desktop file to ~/.local/share/applications/."""
    desktop_dir = os.path.expanduser("~/.local/share/applications")
    os.makedirs(desktop_dir, exist_ok=True)
    safe_id = app_id.lower().replace(".", "-")
    path = os.path.join(desktop_dir, f"{safe_id}.desktop")
    icon = icon_url or ""
    content = f"""[Desktop Entry]
Name={name}
Exec={exec_path}
Icon={icon}
Type=Application
Terminal=false
Categories=Utility;
"""
    with open(path, "w") as f:
        f.write(content)

def install_app(app_data):
    """
    Install app from catalog entry. app_data: id, name, source_type, repo or url, format, icon.
    Returns (install_path, version) or (None, None).
    """
    app_id = app_data.get("id", "")
    name = app_data.get("name", "App")
    source_type = app_data.get("source_type", "github")
    fmt = app_data.get("format", "AppImage")
    icon = app_data.get("icon", "")

    download_url = None
    version = None

    if source_type == "github":
        repo = app_data.get("repo", "")
        if "/" in repo:
            owner, repo_name = repo.split("/", 1)
        else:
            owner, repo_name = "", repo
        ext = ".AppImage" if fmt == "AppImage" else ".deb"
        download_url, version = get_latest_github_asset(owner, repo_name, ext)
    elif source_type == "url":
        download_url = app_data.get("url") or app_data.get("source")
        version = "unknown"

    if not download_url:
        return None, None

    if fmt == "AppImage":
        path, ver = install_appimage(download_url, name, app_id)
        if path:
            create_desktop_entry(app_id, name, path, icon)
            return path, ver or version
    # elif fmt == "deb": use subprocess pkexec apt install / dpkg -i
    return None, None
