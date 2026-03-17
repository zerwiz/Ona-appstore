"""
ONA Appstore – Update checker: compare GitHub latest release tag with stored version.
"""
import os
import requests

def check_for_updates(repo_owner, repo_name, local_version_path=None, current_version=None):
    """
    Fetch latest release tag from GitHub. If local_version_path is set, read current from file.
    Otherwise use current_version string.
    Returns (has_update: bool, latest_version: str or None).
    """
    url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/releases/latest"
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.json()
        latest = data.get("tag_name", "").strip()
    except Exception:
        return False, None

    if current_version is not None:
        cur = str(current_version).strip()
    elif local_version_path and os.path.exists(local_version_path):
        with open(local_version_path, "r") as f:
            cur = f.read().strip()
    else:
        cur = "0.0.0"

    if latest and latest != cur:
        return True, latest
    return False, cur or latest

def save_version_after_install(version, install_dir):
    """Write .version file in install dir for future update checks."""
    path = os.path.join(install_dir, ".version")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f:
        f.write(version)

def get_all_updates(installed_list=None, db_path=None):
    """
    installed_list: list of dicts with id, repo_url, current_version (or from get_installed).
    Returns list of (app_id, latest_version) for apps that have an update.
    """
    if not installed_list:
        from store_db import get_installed
        installed_list = get_installed(db_path)
    updates = []
    for app in installed_list:
        repo = app.get("repo_url") or ""
        if "/" not in repo:
            continue
        parts = repo.replace("https://github.com/", "").replace(".git", "").strip("/").split("/")
        if len(parts) >= 2:
            owner, repo_name = parts[0], parts[1]
        else:
            owner, repo_name = "", ""
        cur = app.get("current_version") or "0.0.0"
        has_update, latest = check_for_updates(owner, repo_name, current_version=cur)
        if has_update and latest:
            updates.append((app["id"], latest))
    return updates
