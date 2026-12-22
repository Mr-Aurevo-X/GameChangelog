# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""Store: a patch note that changes source stays one row, and keeps its read state."""

from __future__ import annotations

import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "host"))

from store import GameStore  # noqa: E402


def _entry(entry_id: str, source: str, content: str = "x") -> dict:
    return {
        "entry_id": entry_id,
        "appid": 10,
        "title": "Patch 1.2",
        "published_at": 1_700_000_000,
        "source": source,
        "content_raw": content,
    }


class UpsertEntriesTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "changelog.db"
        self.store = GameStore(self.db)
        self.store.add_game(10, "Jeu")

    def _rows(self) -> list[sqlite3.Row]:
        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row
        try:
            return conn.execute("SELECT entry_id, source, is_read, content_raw FROM changelogs").fetchall()
        finally:
            conn.close()

    def test_same_patch_from_another_source_updates_the_row(self) -> None:
        self.store.upsert_entries(10, [_entry("news:10:1", "steam_news")])
        self.store.mark_read("news:10:1")
        self.store.upsert_entries(10, [_entry("event:10:9", "steam_event", "plus long")])
        rows = self._rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["source"], "steam_event")
        self.assertEqual(rows[0]["content_raw"], "plus long")
        self.assertEqual(rows[0]["is_read"], 1)

    def test_other_game_with_same_title_is_not_a_duplicate(self) -> None:
        self.store.add_game(11, "Autre")
        self.store.upsert_entries(10, [_entry("news:10:1", "steam_news")])
        other = _entry("news:11:1", "steam_news")
        other["appid"] = 11
        self.store.upsert_entries(11, [other])
        self.assertEqual(len(self._rows()), 2)


if __name__ == "__main__":
    unittest.main()
