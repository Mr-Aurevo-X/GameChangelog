# Changelog

All notable changes to GameChangelog. Downloads: https://github.com/Mr-Aurevo-X/GameChangelog/releases

## 1.0.8

- Smaller build: the exe is now built from a dedicated virtual environment and bundles only what GameChangelog uses (pywebview and its Windows backend), no unrelated Python packages.
- `NOTICE` lists every third-party component bundled in the exe, with its license.
- Installer: closes a running GameChangelog before upgrading or uninstalling, and stops without changing anything if it cannot close it.
- Update check: no longer looks for a `GameChangelog.zip` asset (releases ship the setup only); it compares versions as before.

## 1.0.7

- Legal texts (terms, privacy, notices, legal mentions, disclaimer) resynced, with the product name "GameChangelog".
- Single English README; PolyForm Noncommercial 1.0.0 `LICENSE` and `NOTICE`.
- Installer: installing over an old hand-copied GameChangelog folder removes its leftover `host\`, `ui\`, `version.json` and `Lancer.cmd`.

## 1.0.6

- Windows installer (Inno Setup, per-user, no admin rights) replaces the zip.
