# Privacy — GameChangelog

Publisher: Mr-Aurevo-X · Product: GameChangelog

## Summary

GameChangelog has no account, no analytics, no telemetry and no Mr-Aurevo-X server. Mr-Aurevo-X
receives nothing from the app. Everything it keeps stays on your PC, in the folders listed below.

The app does contact third-party services to do its job (Steam, GitHub). Like any internet
request, each one sends your **IP address** and a technical **User-Agent** to that service, which
handles it under its own privacy policy.

## Network: who the app contacts, and what is sent

| Service | When | What is sent |
|---|---|---|
| `store.steampowered.com` (Valve) | Searching a game, adding a game, loading game names and update events, the status check | The search text you type, Steam AppIDs, the language (`french`/`english`) and country code `FR` for search results |
| `api.steampowered.com` (Valve) | Loading news for your games, resolving game names (game list download, cached 7 days), the status check | Steam AppIDs |
| `steamcommunity.com`, `login.steampowered.com` (Valve) | Status tab: "Steam services" check | Nothing beyond a plain page request (first bytes read only) |
| Steam image servers (`*.steamstatic.com`, and image hosts used inside a publisher's update post) | Showing game icons and the images of an update post | The image address |
| `api.github.com` (GitHub, Microsoft) | At start-up, if "Check for new versions on GitHub" is on (About; on by default) | A request for the latest release of `Mr-Aurevo-X/GameChangelog`. Nothing is downloaded |

No Steam account, password, SteamID or API key is ever sent. The app reads public Steam data
without signing in.

Links you click (Steam store and news, Steam Discussions, SteamDB, Downdetector, steamstat.us,
GitHub, Discord) open in your default browser, under the policies of those sites.

## Read on your PC (never sent)

To fill your list on first launch, or when you click **Sync Steam**, the app reads your local Steam
installation: the Steam folder (from the registry key `HKCU\Software\Valve\Steam`), the library
folders, the manifests of installed games, the list of Steam accounts signed in on this PC
(`config\loginusers.vdf`, used only to find each account's library cache) and the file names of
the library cache (`userdata\<account>\config\librarycache`). Only the resulting AppIDs leave the
PC, to Steam, to get game names and updates. Account names and IDs are neither stored nor sent.

## Stored on your PC

| What | Where |
|---|---|
| Watchlist (games, favourites, hidden games), cached update posts, read/unread state, your bug notes, the path of your Steam folder | `%LOCALAPPDATA%\ChangeLog-Central\gamechangelog.db` |
| Cache of Steam game names | `%LOCALAPPDATA%\ChangeLog-Central\steam_names.json`, `steam_applist.json` |
| Language and the update-check choice (shared by Mr-Aurevo-X apps) | `%LOCALAPPDATA%\Mr-Aurevo-X\user-settings.json` |
| Temporary WebView2 data (private mode, deleted when the app closes) | `GameChangelog.exe.WebView2` next to the app |

## Delete everything

1. Uninstall GameChangelog (Settings → Apps).
2. Delete the folder `%LOCALAPPDATA%\ChangeLog-Central`.
3. Delete `%LOCALAPPDATA%\Mr-Aurevo-X\user-settings.json`, unless you still use other Mr-Aurevo-X
   apps (they share it).

## Donations and Discord

The donation window only copies an address to your clipboard; nothing is sent. The Discord button
opens Discord in your browser.

## Contact

<https://github.com/Mr-Aurevo-X/GameChangelog/issues> · security: see `SECURITY.md`.
