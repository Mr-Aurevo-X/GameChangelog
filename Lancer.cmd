:: Copyright (C) 2026 Mr-Aurevo-X
:: SPDX-License-Identifier: GPL-3.0-or-later

@echo off
setlocal EnableExtensions
cd /d "%~dp0"

REM From source when Python is available, else the built GameChangelog.exe.
where python >nul 2>&1
if not errorlevel 1 (
  if exist "%~dp0host\host.py" (
    python "%~dp0host\host.py" %*
    endlocal
    exit /b %ERRORLEVEL%
  )
)

if exist "%~dp0GameChangelog.exe" (
  start "" "%~dp0GameChangelog.exe"
  endlocal
  exit /b 0
)

echo [ERROR] Python not found and GameChangelog.exe missing.
echo Install Python 3.13 or run Build.cmd to build the exe.
pause
endlocal
exit /b 1
