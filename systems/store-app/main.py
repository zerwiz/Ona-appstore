"""
ONA Appstore – GTK4/Libadwaita store controller.
Connects catalog (apps.json), SQLite DB, installer and updater.
"""
import json
import os
import threading
import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, GLib

from store_db import init_db, record_installation, get_installed, get_app_path, uninstall_app, get_db_path
from installer import install_app
from updater import get_all_updates

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
APPS_JSON = os.environ.get("APPS_JSON_URL") or os.path.join(SCRIPT_DIR, "apps.json")


def load_catalog():
    if os.path.exists(APPS_JSON):
        with open(APPS_JSON) as f:
            return json.load(f).get("apps", [])
    if APPS_JSON.startswith("http"):
        import requests
        try:
            r = requests.get(APPS_JSON, timeout=10)
            r.raise_for_status()
            return r.json().get("apps", [])
        except Exception:
            pass
    return []


class OnaStore(Adw.Application):
    def __init__(self):
        super().__init__(application_id="org.ona.Store")
        self.db_path = get_db_path()
        init_db(self.db_path)
        self.catalog = []
        self.installed = {}

    def do_activate(self):
        self.win = Adw.ApplicationWindow(application=self)
        self.win.set_title("ONA Appstore")
        self.win.set_default_size(800, 600)

        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.win.set_child(content)

        header = Adw.HeaderBar()
        content.append(header)

        self.list_box = Gtk.ListBox()
        self.list_box.set_margin_start(20)
        self.list_box.set_margin_end(20)
        self.list_box.set_margin_top(20)
        self.list_box.set_margin_bottom(20)
        self.list_box.set_selection_mode(Gtk.SelectionMode.NONE)
        content.append(self.list_box)

        self.refresh()
        self.win.present()

    def refresh(self):
        for child in self.list_box:
            self.list_box.remove(child)
        self.catalog = load_catalog()
        installed_rows = {r["id"]: r for r in get_installed(self.db_path)}
        self.installed = installed_rows
        updates = {app_id: ver for app_id, ver in get_all_updates(list(installed_rows.values()), self.db_path)}

        for app in self.catalog:
            row = Adw.ActionRow(title=app.get("name", app.get("id", "")), subtitle=app.get("repo", app.get("id", "")))
            if app["id"] in installed_rows:
                if app["id"] in updates:
                    btn = Gtk.Button(label="Update")
                    btn.connect("clicked", self._on_update, app)
                else:
                    btn = Gtk.Button(label="Open")
                    btn.connect("clicked", self._on_open, app)
            else:
                btn = Gtk.Button(label="Install")
                btn.connect("clicked", self._on_install, app)
            btn.set_valign(Gtk.Align.CENTER)
            row.add_suffix(btn)
            self.list_box.append(row)

    def _on_install(self, btn, app):
        btn.set_sensitive(False)
        btn.set_label("Installing…")

        def do_install():
            path, version = install_app(app)
            if path:
                record_installation(
                    app["id"],
                    app.get("name", app["id"]),
                    version or "unknown",
                    path,
                    app.get("repo") or app.get("source", ""),
                    self.db_path,
                )
            GLib.idle_add(self._install_done, btn, app, bool(path))

        threading.Thread(target=do_install, daemon=True).start()

    def _install_done(self, btn, app, ok):
        btn.set_sensitive(True)
        btn.set_label("Update" if ok else "Install")
        self.refresh()

    def _on_update(self, btn, app):
        self._on_install(btn, app)

    def _on_open(self, btn, app):
        path = self.installed.get(app["id"], {}).get("install_path") or get_app_path(app["id"], self.db_path)
        if path and os.path.exists(path):
            import subprocess
            subprocess.Popen([path], cwd=os.path.expanduser("~"), start_new_session=True)


def main():
    app = OnaStore()
    return app.run(None)


if __name__ == "__main__":
    main()
