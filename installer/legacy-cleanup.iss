[InstallDelete]
; Copyright (c) 2026 Mr-Aurevo-X. All rights reserved.
; SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
; App-specific (installer.json "customIss"), not part of the shared kit.
; Before the Inno installer, GameChangelog was copied by hand into the same
; folder with external host\ and ui\ sources and a version.json. The frozen
; exe prefers an external ui\ and version.json next to it, so these leftovers
; would make 1.0.6+ run the old UI and report the old version. User data lives
; in %LOCALAPPDATA%\ChangeLog-Central and is never touched here.
Type: filesandordirs; Name: "{app}\host"
Type: filesandordirs; Name: "{app}\ui"
Type: files; Name: "{app}\Lancer.cmd"
Type: files; Name: "{app}\README.md"
Type: files; Name: "{app}\RELEASES.md"
Type: files; Name: "{app}\requirements.txt"
Type: files; Name: "{app}\version.json"

[UninstallDelete]
; {app} may predate the installer (legacy copy), so Inno did not create it and would leave it empty.
Type: dirifempty; Name: "{app}"
