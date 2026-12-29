# Changelog

All notable changes to GameChangelog. Downloads: https://github.com/MrAurevo/GameChangelog/releases

## 1.1.7

- **The app works again.** In versions 1.1.2 to 1.1.6 the window opened, but the followed games, the patch notes and the
  settings never loaded, and no update notice could appear. If you have one of these versions, install this one by hand;
  your followed games are kept.
- About shows the project's new address: github.com/MrAurevo/GameChangelog.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.6

- Long links in a patch note no longer push the Detail panel out of the window.
- The app now says clearly that it is unofficial: it is not affiliated with Valve, Steam, SteamDB or any game publisher.
- The title bar shows the app name and version.
- The author's name is now shown as Mr-Aurevo.
- Updates: release pages are also accepted from the project's new GitHub home, MrAurevo. Install this version so that the
  button of an update notice keeps opening the release page after the move; earlier versions refuse the new address.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.5

- New app icon.
- Close button translated.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.4

- **The loading screen now covers the app** instead of pushing the page down.
- A patch note already read no longer comes back as new when Steam publishes it again through another source.
  Duplicates that are already in the list stay there.
- A settings file that cannot be read is no longer replaced when you change the language or an option, which erased
  the settings shared with the other Mr-Aurevo-X apps. The "check for updates" box in About says when a choice cannot
  be saved.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.3

Security patch release.

- Build: the executable is no longer compressed with UPX, which some antivirus engines wrongly flag as suspicious packing.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.2

Security patch release.

- Security: the interface can call only the app's own listed functions; Steam news is rebuilt from a list of allowed HTML tags before display.
- Crypto tips: the dialog now works the same way in every app; the Discord and tips buttons no longer open twice per click; XRP and XLM are shown with no destination tag or memo.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.1

- About and the shared interface files carry the GPL notice; the window resize edges no longer get in the way of the window buttons, and dialogs are centred.
- English: "Crypto tips", "Copy URL", "Open release"; French: « Notes de patch ».
- Legal: the in-app terms now say they are governed by Belgian law, like `TERMS.md`.

Windows builds are not code-signed; SmartScreen may warn. Each asset is listed with its SHA-256 in `SHA256SUMS.txt`.

## 1.1.0

- License changed to GPL-3.0-or-later: GameChangelog is now free software with public source code. Versions 1.0.8 and earlier stay under the PolyForm Noncommercial License 1.0.0.
- About shows the licence, the "without warranty" line, a link to the source code and the Steam / Valve notice. New `TERMS.md`, `PRIVACY.md`, `SECURITY.md`, `CONTRIBUTING.md`, `TRADEMARK.md` and `THIRD_PARTY_NOTICES.md`; the legal texts in the app are in French and English.
- Every screen, error message and legal text is in French and English, including placeholder game names, service and bug states and the title bar buttons.
- Each update post names its source and links to the original on Steam.
- Security: strict Content-Security-Policy, Steam posts sanitised again before display, links in posts open in the browser only if they are http(s), the app serves only its bundled interface, and Steam account names are no longer kept on disk.
- Title bar: minimise, maximise/restore and close work reliably, a maximised window keeps its place, the normal size comes back after restore, and dialogs are centred.
- Donations: full legal text (voluntary, not a licence fee, irreversible), XRP without destination tag and XLM without memo, addresses checked against the published list.
- Requests identify themselves as `GameChangelog/1.1.0` instead of a browser string.
- The executable's file properties show the product name, publisher, copyright and version; the installer shows the GPL before installing and ships the licence and notices.
- Removed unused code and files.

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
