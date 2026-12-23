# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later

"""GameChangelog About helpers — support URLs, update opt-out, labeled local paths."""
from __future__ import annotations

import json
import os
import sys
import urllib.parse
from pathlib import Path
from typing import Any

import donations
from origin import SOURCE_URL

SUPPORT_URLS: dict[str, str] = {
    "discord": "https://discord.com/users/406891052516114442",
}
_ALLOWED_SUPPORT_HOSTS = frozenset({"discord.com"})

GAMECHANGELOG_REPO = SOURCE_URL
DATA_DIR_NAME = "ChangeLog-Central"
SETTINGS_DIR_NAME = "Mr-Aurevo-X"
# A folder that holds these (or sits below one that does) is a source checkout.
_SOURCE_MARKERS = (".git", "GameChangelog.spec")


def localappdata_root() -> Path:
    return Path(os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local"))


def user_settings_path() -> Path:
    return localappdata_root() / SETTINGS_DIR_NAME / "user-settings.json"


def data_dir_path() -> Path:
    return localappdata_root() / DATA_DIR_NAME


def programs_install_dir() -> Path:
    return localappdata_root() / "Programs" / "GameChangelog"


def _looks_like_clone(path: Path) -> bool:
    try:
        folder = path.resolve()
    except OSError:
        folder = path
    for candidate in (folder, *folder.parents):
        try:
            if any((candidate / marker).exists() for marker in _SOURCE_MARKERS):
                return True
        except OSError:
            continue
    return False


class SettingsUnreadable(Exception):
    """user-settings.json exists but could not be parsed. Writing would erase it."""


def _parse_settings(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        text = path.read_text(encoding="utf-8-sig")
        data = json.loads(text) if text.strip() else {}  # an empty file holds nothing to lose
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SettingsUnreadable(str(exc)) from exc
    if not isinstance(data, dict):
        raise SettingsUnreadable("user-settings.json is not an object")
    return data


def read_user_settings() -> dict[str, Any]:
    try:
        return _parse_settings(user_settings_path())
    except SettingsUnreadable:
        return {}


def write_user_settings_merge(patch: dict[str, Any]) -> dict[str, Any]:
    """Merge `patch` into the shared settings file.

    The file is shared by every Mr-Aurevo-X app. A file that cannot be parsed is left
    untouched (SettingsUnreadable) rather than replaced by `patch` alone, and the new
    content goes through a temp file + os.replace so a crash never leaves half a file.
    """
    path = user_settings_path()
    current = _parse_settings(path)
    current.update(patch or {})
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(current, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, path)
    finally:
        try:
            tmp.unlink()
        except OSError:
            pass
    return current


def _settings_error(exc: Exception) -> dict[str, Any]:
    return {"ok": False, "error": f"user-settings.json non modifié ({exc})", "path": str(user_settings_path())}


def is_github_update_check_enabled() -> bool:
    val = read_user_settings().get("checkGithubUpdates")
    if val is None:
        return True
    return bool(val)


def set_github_update_check(enabled: bool) -> dict[str, Any]:
    try:
        write_user_settings_merge({"checkGithubUpdates": bool(enabled)})
    except (SettingsUnreadable, OSError) as exc:
        return _settings_error(exc)
    return {
        "ok": True,
        "checkGithubUpdates": bool(enabled),
        "path": str(user_settings_path()),
    }


def set_suite_language(language: str) -> dict[str, Any]:
    lang = str(language or "").strip().lower()
    if lang not in ("fr", "en"):
        return {"ok": False, "error": "language must be fr or en"}
    try:
        write_user_settings_merge({"language": lang})
    except (SettingsUnreadable, OSError) as exc:
        return _settings_error(exc)
    return {
        "ok": True,
        "language": lang,
        "path": str(user_settings_path()),
    }


def get_update_check_pref() -> dict[str, Any]:
    return {
        "ok": True,
        "checkGithubUpdates": is_github_update_check_enabled(),
        "path": str(user_settings_path()),
        "repoUrl": GAMECHANGELOG_REPO,
    }


def open_support_url(kind: str) -> dict[str, Any]:
    key = (kind or "").strip().lower()
    url = SUPPORT_URLS.get(key)
    if not url:
        return {"ok": False, "error": f"unknown support kind: {kind!r}"}
    parsed = urllib.parse.urlparse(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme != "https" or host not in _ALLOWED_SUPPORT_HOSTS:
        return {"ok": False, "error": "support URL rejected"}
    try:
        os.startfile(url)  # type: ignore[attr-defined]
        return {"ok": True, "kind": key, "url": url}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc), "url": url}


def list_crypto_donations() -> dict[str, Any]:
    return donations.list_crypto_donations()


def copy_crypto_address(asset_id: str) -> dict[str, Any]:
    return donations.copy_crypto_address(asset_id)


def _resolve_install_dir() -> Path | None:
    """Frozen exe parent, or Programs install — never a source checkout."""
    if getattr(sys, "frozen", False):
        try:
            parent = Path(sys.executable).resolve().parent
        except OSError:
            parent = None
        if parent is not None and not _looks_like_clone(parent):
            return parent

    programs = programs_install_dir()
    try:
        exe = programs / "GameChangelog.exe"
        if exe.is_file() and not _looks_like_clone(programs):
            return programs.resolve()
    except OSError:
        return None
    return None


def about_local_paths(app_dir: Path | None = None) -> dict[str, Any]:
    """Absolute paths for About (the page labels them by id); never a source checkout."""
    _ = app_dir
    entries: list[dict[str, Any]] = []

    install_dir = _resolve_install_dir()
    if install_dir is not None:
        entries.append(
            {
                "id": "app",
                "path": str(install_dir),
            }
        )

    entries.append(
        {
            "id": "data",
            "path": str(data_dir_path()),
        }
    )
    entries.append(
        {
            "id": "settings",
            "path": str(user_settings_path()),
        }
    )
    return {"ok": True, "paths": entries, "repoUrl": GAMECHANGELOG_REPO}
