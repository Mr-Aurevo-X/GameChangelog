# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-only GitHub Latest check on this product's own repo. Opens a browser link. Never downloads a zip.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from origin import USER_AGENT

_ALLOWED_API_HOSTS = frozenset({"api.github.com"})
_ALLOWED_RELEASE_HOSTS = frozenset({"github.com", "www.github.com"})
# The repositories are moving from Mr-Aurevo-X to MrAurevo. GitHub redirects the old address, and
# html_url then names the new owner. Exact names only, compared in lower case.
_ALLOWED_RELEASE_ORGS = frozenset({"mr-aurevo-x", "mraurevo"})
_ALLOWED_REPOS = frozenset({"Mr-Aurevo-X/GameChangelog"})


def normalize_version(raw: str | None) -> str:
    s = (raw or "").strip()
    if not s:
        return ""
    if s.lower().startswith("v") and len(s) > 1 and s[1].isdigit():
        return s
    if s and s[0].isdigit():
        return f"v{s}"
    return s


def _version_tuple(raw: str | None) -> tuple[int, ...]:
    s = normalize_version(raw)
    if s.lower().startswith("v"):
        s = s[1:]
    parts: list[int] = []
    for piece in s.replace("-", ".").split("."):
        if not piece:
            continue
        digits = ""
        for ch in piece:
            if ch.isdigit():
                digits += ch
            else:
                break
        if not digits:
            break
        parts.append(int(digits))
    return tuple(parts) if parts else (0,)


def is_remote_newer(remote: str | None, local: str | None) -> bool:
    return _version_tuple(remote) > _version_tuple(local)


def read_local_version(app_dir: Path) -> str | None:
    # A frozen build reads only its own bundled copy, never a file dropped next to the exe.
    if getattr(sys, "frozen", False):
        roots = [Path(getattr(sys, "_MEIPASS", ""))]
    else:
        roots = [Path(app_dir)]
    for root in roots:
        path = root / "version.json"
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        tag = str(
            data.get("suiteVersion") or data.get("tag") or data.get("version") or ""
        ).strip()
        if tag:
            return normalize_version(tag) or tag
    return None


def _assert_api_url(url: str) -> None:
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https":
        raise ValueError(f"non-HTTPS URL rejected: {url!r}")
    host = (parsed.hostname or "").lower()
    if host not in _ALLOWED_API_HOSTS:
        raise ValueError(f"host not allowlisted: {host!r}")


def _api_latest_release(repo: str) -> dict[str, Any]:
    if repo not in _ALLOWED_REPOS:
        raise ValueError(f"release repo not allowlisted: {repo!r}")
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    _assert_api_url(url)
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": USER_AGENT,
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=8) as resp:  # nosec B310
        return json.loads(resp.read().decode("utf-8"))


def check_latest(
    app_dir: Path,
    *,
    source_repo: str,
    zip_name: str | None = None,
) -> dict[str, Any]:
    """Compare local version.json to GitHub Latest on source_repo. Never downloads."""
    local = read_local_version(app_dir)
    last_err = None
    try:
        raw = _api_latest_release(source_repo)
        tag = str(raw.get("tag_name") or "").strip()
        html = str(raw.get("html_url") or "").strip() or (
            f"https://github.com/{source_repo}/releases/latest"
        )
        names = [str(a.get("name") or "") for a in (raw.get("assets") or [])]
        has_zip = bool(zip_name and zip_name in names)
        chosen = {
            "repo": source_repo,
            "tag": tag,
            "remote": normalize_version(tag) or tag,
            "releaseUrl": html,
            "hasZip": has_zip,
            "asset": zip_name,
        }
        if not chosen["remote"]:
            chosen = None
    except urllib.error.HTTPError as exc:
        last_err = f"HTTP {exc.code}"
        chosen = None
    except Exception as exc:  # noqa: BLE001
        last_err = str(exc)
        chosen = None

    if not chosen:
        return {
            "ok": False,
            "updateAvailable": False,
            "error": last_err or "no release",
            "local": local,
        }

    remote = str(chosen.get("remote") or "")
    available = bool(remote) and is_remote_newer(remote, local)
    return {
        "ok": True,
        "error": None,
        "updateAvailable": available,
        "local": local,
        "remote": remote,
        "repo": chosen.get("repo"),
        "asset": chosen.get("asset"),
        "hasZip": chosen.get("hasZip"),
        "releaseUrl": chosen.get("releaseUrl"),
        "message": (
            f"New version {remote} (installed: {local or '?'})"
            if available
            else None
        ),
    }


def open_release_url(url: str) -> dict[str, Any]:
    raw = (url or "").strip()
    parsed = urllib.parse.urlparse(raw)
    host = (parsed.hostname or "").lower()
    parts = [p for p in (parsed.path or "").split("/") if p]
    org = (parts[0].lower() if parts else "")
    if (
        parsed.scheme != "https"
        or host not in _ALLOWED_RELEASE_HOSTS
        or org not in _ALLOWED_RELEASE_ORGS
        or "/releases" not in (parsed.path or "").lower()
    ):
        return {"ok": False, "error": "release URL rejected"}
    try:
        os.startfile(raw)  # type: ignore[attr-defined]
        return {"ok": True, "url": raw}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc), "url": raw}
