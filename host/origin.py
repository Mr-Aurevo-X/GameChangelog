# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later

"""Where this build comes from: shown in About and sent as the User-Agent of every request."""

from __future__ import annotations

import json
import sys
from pathlib import Path

BUILD_ORIGIN = "Mr-Aurevo-X/GameChangelog"
SOURCE_URL = f"https://github.com/{BUILD_ORIGIN}"


def _version() -> str:
    root = Path(getattr(sys, "_MEIPASS", "")) if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent
    try:
        return str(json.loads((root / "version.json").read_text(encoding="utf-8"))["version"])
    except (OSError, ValueError, KeyError, TypeError):
        return "0"


USER_AGENT = f"GameChangelog/{_version()} (+{SOURCE_URL})"
