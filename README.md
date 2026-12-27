# GameChangelog

Follow the Steam patch notes of your games on Windows: one update feed, favourites, hidden games, bug notes and a server status check, all kept on your PC.

> **Unofficial app.** GameChangelog is not affiliated with, endorsed or sponsored by Valve, Steam, SteamDB or any game publisher.

[![Latest release](https://img.shields.io/github/v/release/MrAurevo/GameChangelog?style=flat-square&label=&color=e53935)](https://github.com/MrAurevo/GameChangelog/releases/latest)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=flat-square)](LICENSE)
![Platform: Windows 10/11](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-informational?style=flat-square)

![GameChangelog](docs/screenshots/ui.png)

## Features

- Fills your list from the local Steam library on first launch (**Sync Steam** later), or add any game by name or AppID, installed or not.
- One feed of Steam updates for all your games (Steam news and events), with read/unread state and the full post, its source and a link to the original on Steam.
- Filter by name or AppID, favourites, and hidden games kept out of the feed.
- Local bug notes per game, with a link to the game's Steam Discussions.
- Status tab: a quick check of Steam services, plus links to steamstat.us and Downdetector when you think the servers are down.
- French and English interface, chosen in the app.
- No account, no telemetry.

## Download

Get the latest version from [Releases](https://github.com/MrAurevo/GameChangelog/releases/latest):

- **`GameChangelog-Setup-<version>.exe`**: the installer. It installs for the current user, without administrator rights, in `%LOCALAPPDATA%\Programs\GameChangelog\`, and adds a Start menu shortcut. The installer shows the GPL before installing. Uninstall it from Windows Settings › Apps. To update, run the newer installer: your data is kept.

Check the download against the SHA-256 published with the release:

```powershell
Get-FileHash .\GameChangelog-Setup-1.1.0.exe -Algorithm SHA256
```

```bash
sha256sum GameChangelog-Setup-1.1.0.exe
```

GameChangelog needs the Microsoft Edge WebView2 runtime, which Windows 11 and up-to-date Windows 10 include; if it is missing, install it from Microsoft ("Evergreen" runtime).

> [!NOTE]
> **SmartScreen or antivirus warning?** The app is not code-signed, so Windows SmartScreen may warn about an unknown publisher, and an antivirus may flag it by mistake (false positive). Check that the file comes from the [releases](https://github.com/MrAurevo/GameChangelog/releases) and that its SHA-256 matches the one published there, then choose "More info" › "Run anyway". If it does not match, do not run it. Never turn off your antivirus for it: when in doubt, build it from source.

Requirements: Windows 10 or 11, 64-bit.

## Privacy

- No account, no analytics, no telemetry, no Mr-Aurevo-X server.
- To do its job the app reads public Steam data without signing in: game names, icons and update posts from Valve's servers, for the AppIDs in your list. No Steam account, password, SteamID or API key is ever sent.
- To fill your list, it reads your local Steam installation (library folders, installed games, library cache). Only the resulting AppIDs leave the PC; account names and IDs are neither stored nor sent.
- The optional version check reads the latest release from `api.github.com`. Turn it off in **About**. The app never downloads or installs anything by itself.
- Everything stays on this PC: your list, cached posts and bug notes in `%LOCALAPPDATA%\ChangeLog-Central\`, your language and update-check choice in `%LOCALAPPDATA%\Mr-Aurevo-X\user-settings.json` (shared with other Mr-Aurevo-X apps). **About** lists these paths.

Details: [PRIVACY.md](PRIVACY.md).

## Build from source

GameChangelog is a Python 3.13 app: a [pywebview](https://pywebview.flowrl.com) host in `host/` and an HTML/JS interface in `ui/`, rendered by WebView2. You need Python 3.13 (64-bit) on PATH, and Node.js to run the translation test.

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m unittest discover -s tests
.venv\Scripts\python host\host.py
```

Executable and installer:

```powershell
.\Build.cmd
.\Build.cmd setup
```

`Build.cmd` builds `dist\GameChangelog.exe` with PyInstaller from the dedicated `.venv`; `Build.cmd setup` also builds `dist\GameChangelog-Setup-<version>.exe` with [Inno Setup 6](https://jrsoftware.org/isinfo.php). `Lancer.cmd` starts the app from source when Python is on PATH, otherwise the built exe.

`ui/vendor/pc-command-kit/` is a copy of the Mr-Aurevo-X UI kit; `ui/legal/` holds the legal texts shown in **About**. More: [RELEASES.md](RELEASES.md), [ISOLATION.md](ISOLATION.md).

## Steam

GameChangelog uses the public Steam Web API and Steam store pages. Game names, images and update posts belong to Valve or to each game's publisher; the app shows where each post comes from and links to the original. Steam and the Steam logo are trademarks of Valve Corporation. GameChangelog is not affiliated with or endorsed by Valve, SteamDB, steamstat.us or Downdetector. See [TERMS.md](TERMS.md) and [TRADEMARK.md](TRADEMARK.md).

## Support the project

If GameChangelog is useful to you, you can support the author: https://mraurevo.com/#support. Donations are voluntary, not a license fee, and buy no support, update or right; see [TERMS.md](TERMS.md).

## Security

Please report vulnerabilities privately: see [SECURITY.md](SECURITY.md).

## Contributing

Issues are welcome (bugs, ideas); pull requests are not accepted. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

> [!IMPORTANT]
> **Provided as is, without warranty of any kind.** You use it at your own risk. To the extent permitted by law, the author is not liable for any damage or loss of data.
>
> **The only official downloads are the [releases of this repository](https://github.com/MrAurevo/GameChangelog/releases).** The author is not responsible for copies, modified versions or downloads offered anywhere else.

## License

GameChangelog is free software under the GNU General Public License, version 3 or later: GPL-3.0-or-later, see [LICENSE](LICENSE) (unofficial French summary: [LICENSE.fr.md](LICENSE.fr.md)). Third-party components are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); name and icon in [TRADEMARK.md](TRADEMARK.md).

Versions 1.0.8 and earlier were released under the PolyForm Noncommercial License 1.0.0 and stay under that licence.

---

https://mraurevo.com
