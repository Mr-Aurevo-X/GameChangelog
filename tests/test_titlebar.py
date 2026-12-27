# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""Title bar: app name then version, no subtitle, no MX logo or Mr-Aurevo-X."""

from __future__ import annotations

import re
from pathlib import Path

UI = Path(__file__).resolve().parents[1] / "ui"


def test_title_bar_shows_name_and_version_only() -> None:
    body = re.search(r"<body[^>]*>", (UI / "index.html").read_text(encoding="utf-8")).group(0)
    assert 'data-tool-title="Game Changelog"' in body
    assert 'data-tool-subtitle=""' in body
    assert "data-tool-version" not in body
    assert "Mr-Aurevo-X" not in body
    app = (UI / "app.js").read_text(encoding="utf-8")
    assert "`${TOOL_NAME} ${version}`" in app
