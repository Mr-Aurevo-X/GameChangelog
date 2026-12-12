# Security policy — GameChangelog

## Scope

GameChangelog is a local Windows desktop app (Python, interface rendered by Microsoft Edge
WebView2). It runs with normal user rights. There is no Mr-Aurevo-X server, no account and no
telemetry. Your watchlist, changelog cache and bug notes stay in
`%LOCALAPPDATA%\ChangeLog-Central\`. The network calls the app makes are listed in
[PRIVACY.md](PRIVACY.md).

Official builds: only the Releases of <https://github.com/Mr-Aurevo-X/GameChangelog>
(`GameChangelog-Setup-<version>.exe`). Modified copies distributed by others are not covered.

**In scope:** problems in this repository's code or official builds, for example: script
injection through Steam content shown in the app, network calls to hosts other than the ones
listed in `PRIVACY.md`, the page being able to open or run something it should not, reading or
writing local files outside the app's own folders.

**Out of scope:** malware already on the PC, downloads from other sites, SmartScreen warnings on
unsigned builds, outages of Steam, GitHub or the status sites, and actions you start yourself
(opening a store page, syncing your Steam library).

## Reporting

Please report security problems **privately** with a GitHub Security Advisory:
<https://github.com/Mr-Aurevo-X/GameChangelog/security/advisories/new>

Do not open a public issue with exploit details. You can expect a first answer within a few
weeks; this is a one-person project.

## Hardening

- Steam content (news and events) is cleaned on the app side before display: a short list of
  allowed tags, `http(s)` links and images only, no scripts or event attributes. The page also has
  a Content Security Policy that blocks scripts from anywhere but the app.
- The installed app loads its interface only from inside its own executable.
- Links opened from the app go to the default browser. Support, release and status links are
  checked against a fixed list of hosts; the app never downloads or installs anything.
- The donation window copies addresses only from the list built into the app.
