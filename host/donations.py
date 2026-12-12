# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later

"""Donation addresses: read from the bundled list and copied to the clipboard, never typed."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

_CRYPTO_JSON_NAME = "crypto_donations.json"
_CRYPTO_CACHE: list[dict[str, Any]] | None = None


def _crypto_json_path() -> Path:
    # A frozen build reads only its bundled copy, never a file dropped next to it.
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", "")) / _CRYPTO_JSON_NAME
    return Path(__file__).resolve().parent / _CRYPTO_JSON_NAME


def load_crypto_donations() -> list[dict[str, Any]]:
    """Load the donation addresses shipped with the app (crypto_donations.json)."""
    global _CRYPTO_CACHE
    if _CRYPTO_CACHE is not None:
        return list(_CRYPTO_CACHE)
    for path in (_crypto_json_path(),):
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            continue
        assets = data.get("assets") if isinstance(data, dict) else None
        if not isinstance(assets, list):
            continue
        out: list[dict[str, Any]] = []
        for row in assets:
            if not isinstance(row, dict):
                continue
            aid = str(row.get("id") or "").strip().lower()
            addr = str(row.get("address") or "").strip()
            if not aid or not addr:
                continue
            item: dict[str, Any] = {
                "id": aid,
                "symbol": str(row.get("symbol") or "").strip(),
                "name": str(row.get("name") or "").strip(),
                "network": str(row.get("network") or "").strip(),
                "address": addr,
            }
            note = str(row.get("note") or "").strip()
            if note:
                item["note"] = note
            out.append(item)
        if out:
            _CRYPTO_CACHE = out
            return list(out)
    _CRYPTO_CACHE = []
    return []


def list_crypto_donations() -> dict[str, Any]:
    assets = load_crypto_donations()
    return {"ok": True, "assets": assets, "count": len(assets)}


def _copy_text_windows(text: str) -> None:
    """Copy unicode text to the Windows clipboard (no third-party dep)."""
    import ctypes
    from ctypes import wintypes

    user32 = ctypes.WinDLL("user32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    CF_UNICODETEXT = 13
    GMEM_MOVEABLE = 0x0002

    user32.OpenClipboard.argtypes = [wintypes.HWND]
    user32.OpenClipboard.restype = wintypes.BOOL
    user32.EmptyClipboard.argtypes = []
    user32.EmptyClipboard.restype = wintypes.BOOL
    user32.CloseClipboard.argtypes = []
    user32.CloseClipboard.restype = wintypes.BOOL
    user32.SetClipboardData.argtypes = [wintypes.UINT, wintypes.HANDLE]
    user32.SetClipboardData.restype = wintypes.HANDLE

    kernel32.GlobalAlloc.argtypes = [wintypes.UINT, ctypes.c_size_t]
    kernel32.GlobalAlloc.restype = wintypes.HGLOBAL
    kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalLock.restype = ctypes.c_void_p
    kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalUnlock.restype = wintypes.BOOL
    kernel32.GlobalFree.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalFree.restype = wintypes.HGLOBAL

    if not user32.OpenClipboard(None):
        raise OSError(f"OpenClipboard failed ({ctypes.get_last_error()})")
    try:
        if not user32.EmptyClipboard():
            raise OSError(f"EmptyClipboard failed ({ctypes.get_last_error()})")
        raw = text.encode("utf-16-le") + b"\x00\x00"
        h_global = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(raw))
        if not h_global:
            raise OSError(f"GlobalAlloc failed ({ctypes.get_last_error()})")
        locked = kernel32.GlobalLock(h_global)
        if not locked:
            kernel32.GlobalFree(h_global)
            raise OSError(f"GlobalLock failed ({ctypes.get_last_error()})")
        try:
            ctypes.memmove(locked, raw, len(raw))
        finally:
            kernel32.GlobalUnlock(h_global)
        if not user32.SetClipboardData(CF_UNICODETEXT, h_global):
            kernel32.GlobalFree(h_global)
            raise OSError(f"SetClipboardData failed ({ctypes.get_last_error()})")
    finally:
        user32.CloseClipboard()


def copy_crypto_address(asset_id: str) -> dict[str, Any]:
    """Copy a catalogued donation address to the clipboard. Never accepts raw addresses."""
    key = (asset_id or "").strip().lower()
    if not key:
        return {"ok": False, "error": "missing asset id"}
    match: dict[str, Any] | None = None
    for row in load_crypto_donations():
        if row.get("id") == key:
            match = row
            break
    if not match:
        return {"ok": False, "error": f"unknown asset: {asset_id!r}"}
    address = str(match.get("address") or "")
    if not address:
        return {"ok": False, "error": "empty address"}
    try:
        if sys.platform.startswith("win"):
            _copy_text_windows(address)
        else:
            return {"ok": False, "error": "unsupported platform", "asset": key}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc), "asset": key}
    return {
        "ok": True,
        "asset": key,
        "symbol": match.get("symbol"),
        "network": match.get("network"),
        "preview": address[:8] + "..." + address[-6:] if len(address) > 16 else address,
    }
