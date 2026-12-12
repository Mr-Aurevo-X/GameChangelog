Privacy — GameChangelog
Publisher: Mr-Aurevo-X · Product: GameChangelog

No account, no analytics, no telemetry, no Mr-Aurevo-X server. Mr-Aurevo-X receives nothing from
the app. What it keeps stays on your PC.

Network (each request sends your IP address and a User-Agent to that service):
- store.steampowered.com (Valve): game search (the text you type), game names and update events
  (Steam AppIDs, language, country code FR for search), status check.
- api.steampowered.com (Valve): news for your games, game name list (cached 7 days), status check.
- steamcommunity.com, login.steampowered.com (Valve): status check only.
- Steam image servers and image hosts used inside an update post: icons and post images.
- api.github.com (GitHub, Microsoft): at start-up, if "Check for new versions on GitHub" is on
  (About, on by default). Nothing is downloaded.
No Steam account, password, SteamID or API key is ever sent.
Links you click (Steam, SteamDB, Downdetector, steamstat.us, GitHub, Discord) open in your browser,
under those sites' policies.

Read on your PC, never sent: your local Steam installation (Steam folder from the registry,
library folders, installed game manifests, the list of Steam accounts on this PC used only to find
their library cache, and the file names of that cache). Only the resulting AppIDs leave the PC.
Account names and IDs are neither stored nor sent.

Stored on your PC:
- %LOCALAPPDATA%\ChangeLog-Central\gamechangelog.db: watchlist, cached update posts, read state,
  your bug notes, the path of your Steam folder.
- %LOCALAPPDATA%\ChangeLog-Central\steam_names.json, steam_applist.json: game name cache.
- %LOCALAPPDATA%\Mr-Aurevo-X\user-settings.json: language and update-check choice (shared by
  Mr-Aurevo-X apps).
- GameChangelog.exe.WebView2 next to the app: temporary data, deleted when the app closes.

Delete everything: uninstall the app, delete %LOCALAPPDATA%\ChangeLog-Central, then
user-settings.json if you no longer use other Mr-Aurevo-X apps.

Donations only copy an address to your clipboard. The Discord button opens your browser.

Contact: https://github.com/Mr-Aurevo-X/GameChangelog/issues
