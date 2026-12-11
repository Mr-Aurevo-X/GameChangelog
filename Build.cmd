:: Copyright (c) 2026 Mr-Aurevo-X. All rights reserved.
:: SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
:: Author: Mr-Aurevo-X

@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean GameChangelog.spec
REM A failed build can leave an older dist\GameChangelog.exe behind: never package it.
if errorlevel 1 (
  echo Build failed.
  exit /b 1
)
if exist "dist\GameChangelog.exe" (
  copy /Y "dist\GameChangelog.exe" "GameChangelog.exe" >nul
  echo OK: GameChangelog.exe
) else (
  echo Build failed.
  exit /b 1
)
REM Optional: "Build.cmd setup" also builds dist\GameChangelog-Setup-<version>.exe (Inno Setup 6, DevTreeTemplates/installer)
if /i "%~1"=="setup" (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0installer\Build-Installer.ps1"
  if errorlevel 1 exit /b 1
)
