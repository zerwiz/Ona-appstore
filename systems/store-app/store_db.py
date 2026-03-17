"""
ONA Appstore – SQLite backend for installed apps.
Tracks id, name, version, install_path, repo for update check and uninstall.
"""
import os
import sqlite3

def _db_path():
    config = os.environ.get("XDG_CONFIG_HOME", os.path.expanduser("~/.config"))
    path = os.path.join(config, "ona-store", "ona_store.db")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    return path

def get_db_path():
    return _db_path()

def init_db(db_path=None):
    db_path = db_path or _db_path()
    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS installed_apps (
                id TEXT PRIMARY KEY,
                name TEXT,
                current_version TEXT,
                install_path TEXT,
                repo_url TEXT,
                install_date DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

def record_installation(app_id, name, version, install_path, repo_url, db_path=None):
    db_path = db_path or _db_path()
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        conn.execute("""
            INSERT OR REPLACE INTO installed_apps
            (id, name, current_version, install_path, repo_url)
            VALUES (?, ?, ?, ?, ?)
        """, (app_id, name, version, install_path, repo_url or ""))

def get_installed(db_path=None):
    db_path = db_path or _db_path()
    if not os.path.exists(db_path):
        return []
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT id, name, current_version, install_path, repo_url FROM installed_apps"
        )
        return [dict(row) for row in cur.fetchall()]

def get_app_path(app_id, db_path=None):
    db_path = db_path or _db_path()
    if not os.path.exists(db_path):
        return None
    with sqlite3.connect(db_path) as conn:
        row = conn.execute(
            "SELECT install_path FROM installed_apps WHERE id = ?", (app_id,)
        ).fetchone()
        return row[0] if row else None

def uninstall_app(app_id, db_path=None):
    """Remove DB record and delete binary + .desktop file."""
    import os
    db_path = db_path or _db_path()
    with sqlite3.connect(db_path) as conn:
        row = conn.execute(
            "SELECT install_path FROM installed_apps WHERE id = ?", (app_id,)
        ).fetchone()
        path = row[0] if row else None

    if path and os.path.exists(path):
        try:
            os.remove(path)
        except OSError:
            pass
    desktop = os.path.expanduser(
        f"~/.local/share/applications/{app_id.lower().replace('.', '-')}.desktop"
    )
    if os.path.exists(desktop):
        try:
            os.remove(desktop)
        except OSError:
            pass

    with sqlite3.connect(db_path) as conn:
        conn.execute("DELETE FROM installed_apps WHERE id = ?", (app_id,))
