# Submit an app to ONA Appstore

To add your app to the aggregator catalog, submit a PR that adds an entry to the store’s **apps** list (or provide the same JSON to the maintainers).

## Entry template

Copy and fill (remove comments before submitting):

```json
{
  "id": "org.yourname.YourApp",
  "name": "Your App Name",
  "developer": "your-github-username",
  "source_type": "github",
  "source": "https://api.github.com/repos/yourname/your-repo/releases/latest",
  "repo": "yourname/your-repo",
  "format": "AppImage",
  "icon": "https://raw.githubusercontent.com/yourname/your-repo/main/icon.png"
}
```

## Fields

| Field | Required | Description |
|-------|----------|-------------|
| **id** | Yes | Reverse-DNS style (e.g. org.example.MyApp). Unique in the catalog. |
| **name** | Yes | Display name in the store. |
| **developer** | No | Your or your team’s name. |
| **source_type** | Yes | `github` or `url`. |
| **source** | For github | `https://api.github.com/repos/OWNER/REPO/releases/latest`. |
| **repo** | For github | `OWNER/REPO` (used for update checks). |
| **url** | For url | Direct download URL when `source_type` is `url`. |
| **format** | Yes | `AppImage`, `deb`, or `flatpak`. |
| **icon** | No | URL to an icon image. |

## Requirements

- **GitHub:** For `source_type: github`, the repo must have **Releases** and at least one release with an asset matching the **format** (e.g. a file ending in `.AppImage` for AppImage).
- **AppStream:** Recommended for store listings elsewhere; see [GETTING_APPS_IN_STORES.md](GETTING_APPS_IN_STORES.md).

## Where to submit

- **This repo:** Open a PR that edits the `apps` array in `systems/store-app/apps.json` (or the catalog file referenced by the store).
- **External catalog:** If the store is configured to use a remote `APPS_JSON_URL`, submit the entry to that repository according to its CONTRIBUTING guidelines.
