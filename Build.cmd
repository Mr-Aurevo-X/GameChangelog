:: Copyright (C) 2026 Mr-Aurevo-X
:: SPDX-License-Identifier: GPL-3.0-or-later

@echo off
setlocal EnableExtensions
cd /d "%~dp0"

REM Build from a dedicated venv (.venv, gitignored) so only GameChangelog's own
REM dependencies get bundled, never whatever is installed in the global Python.
set "VENV_PY=%~dp0.venv\Scripts\python.exe"
if not exist "%VENV_PY%" (
  echo Creating .venv ...
  python -m venv "%~dp0.venv"
  if errorlevel 1 (
    echo Could not create .venv - is Python 3.13 on PATH?
    exit /b 1
  )
)
"%VENV_PY%" -m pip install --disable-pip-version-check -q -r requirements.txt
if errorlevel 1 (
  echo pip install failed.
  exit /b 1
)

REM Repo-local PyInstaller cache (under build\, gitignored): parallel builds of
REM other apps cannot corrupt it.
set "PYINSTALLER_CONFIG_DIR=%~dp0build\pyinstaller-cache"

if exist "dist\GameChangelog.exe" del /q "dist\GameChangelog.exe"
REM PyInstaller looks for DLLs on PATH: keep it to Windows so other tools' copies never ship.
set "SAVED_PATH=%PATH%"
set "PATH=%SystemRoot%\System32;%SystemRoot%"
"%VENV_PY%" -m PyInstaller --noconfirm --clean GameChangelog.spec
set "BUILD_ERR=%ERRORLEVEL%"
set "PATH=%SAVED_PATH%"
REM A failed build can leave an older dist\GameChangelog.exe behind: never package it.
if not "%BUILD_ERR%"=="0" (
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
REM Optional: "Build.cmd setup" also builds dist\GameChangelog-Setup-<version>.exe (Inno Setup 6, installer-kit)
if /i "%~1"=="setup" (
  powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0installer\Build-Installer.ps1"
  if errorlevel 1 exit /b 1
)
endlocal
