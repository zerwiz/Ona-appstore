# Contributing to ONA Appstore

Thanks for your interest in contributing. This document explains how to report issues, submit changes, and add apps to the catalog.

## Code of conduct

- Be respectful and constructive.
- Focus on what helps the project and its users.

## How to contribute

### Reporting bugs

- Open an [issue](https://github.com/zerwiz/Ona-appstore/issues) with a clear title and description.
- Include: OS, Python version, steps to reproduce, and any error messages.

### Suggesting features

- Open an issue with the **feature** or **enhancement** label (if available) and describe the idea and use case.

### Submitting code changes

1. **Fork** [github.com/zerwiz/Ona-appstore](https://github.com/zerwiz/Ona-appstore) and clone your fork.
2. **Create a branch** from `main` (e.g. `git checkout -b fix/thing` or `feature/my-feature`).
3. **Make your changes.** Keep them focused and consistent with existing style.
4. **Test** that the store still runs (`./scripts/install.sh`, `./scripts/start.sh` or `python3 systems/store-app/main.py`).
5. **Commit** with a clear message (e.g. `Fix margin API for GTK4 ListBox`).
6. **Push** to your fork and open a **Pull Request** against `main`.
7. In the PR, describe what you changed and why.

Maintainers will review and may ask for updates. Once approved, your PR can be merged.

### Adding an app to the catalog

To list your app in the store:

1. Ensure your project has **Releases** on GitHub (for the store’s “latest” download).
2. Add an entry to the catalog. See **[docs/SUBMIT_APP_TEMPLATE.md](docs/SUBMIT_APP_TEMPLATE.md)** for the JSON format and required fields.
3. Open a PR that edits `systems/store-app/apps.json` (or the catalog file in use) with your new entry.

Your app will appear in the store after the PR is merged and users refresh or update.

## Project structure

- **systems/store-app/** — GTK4 store UI, installer, updater, SQLite (Python).
- **systems/store-api/** — FastAPI backend (products, ratings, optional auth).
- **docs/** — Planning, architecture, API map, and guides.
- **scripts/** — `install.sh`, `start.sh`, `stop.sh`, `update.sh`.

Keep changes in the right place and update docs if you change behaviour or add options.

## License

By contributing, you agree that your contributions will be licensed under the same license as the project: the **MIT License** (see [LICENSE](LICENSE)).
