# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""The page reaches only the listed Api methods (bridge guard in window_chrome)."""

from __future__ import annotations

import inspect
import re
import sys
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "host"))

import window_chrome  # noqa: E402

with mock.patch.dict(sys.modules):
    import host  # noqa: E402

PAGE_API = window_chrome.WINDOW_API + host.PAGE_API


def _guarded():
    return mock.patch.object(window_chrome, "_bridge_names", set(PAGE_API))


def test_private_and_dotted_names_are_refused() -> None:
    with _guarded():
        for name in ("_window.load_url", "_window", "__class__", "a.b", "unknown", None, 3):
            assert window_chrome.bridge_call_allowed(name, None) is False


def test_listed_names_and_window_move_are_allowed() -> None:
    with _guarded():
        assert window_chrome.bridge_call_allowed(host.PAGE_API[0], None) is True
        assert window_chrome.bridge_call_allowed("pywebviewMoveWindow", [1, 2]) is True
        assert window_chrome.bridge_call_allowed("pywebviewMoveWindow", ["1", 2]) is False


def test_page_api_names_are_public_methods_of_api() -> None:
    api_methods = {n for n, _ in inspect.getmembers(host.Api, inspect.isfunction) if not n.startswith("_")}
    assert set(PAGE_API) <= api_methods
    assert len(PAGE_API) == len(set(PAGE_API))


def test_every_method_the_ui_calls_is_listed() -> None:
    api_methods = {n for n, _ in inspect.getmembers(host.Api, inspect.isfunction) if not n.startswith("_")}
    ui = "\n".join(
        p.read_text(encoding="utf-8") for p in (ROOT / "ui").rglob("*.js") if "node_modules" not in p.parts
    )
    used = {n for n in api_methods if re.search(r"\b%s\b" % re.escape(n), ui)}
    assert used - set(PAGE_API) == set()
