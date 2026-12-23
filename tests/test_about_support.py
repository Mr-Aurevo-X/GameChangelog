# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""About: source checkouts are detected by their files; donations come from the bundled list."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "host"))

import about_support  # noqa: E402
import donations  # noqa: E402


class CheckoutTests(unittest.TestCase):
    def test_source_checkout_detection(self) -> None:
        self.assertTrue(about_support._looks_like_clone(ROOT))
        self.assertTrue(about_support._looks_like_clone(ROOT / "dist"))
        with tempfile.TemporaryDirectory() as tmp:
            self.assertFalse(about_support._looks_like_clone(Path(tmp)))
            (Path(tmp) / "GameChangelog.spec").write_text("", encoding="utf-8")
            self.assertTrue(about_support._looks_like_clone(Path(tmp) / "dist"))


class DonationTests(unittest.TestCase):
    def test_only_catalogued_assets_are_copied(self) -> None:
        ids = {row["id"] for row in donations.load_crypto_donations()}
        self.assertEqual(
            ids, {"btc", "eth", "hype", "sol", "usdt", "usdc", "bch", "ltc", "doge", "xrp", "xlm"}
        )
        self.assertFalse(donations.copy_crypto_address("not-an-asset")["ok"])
        self.assertFalse(donations.copy_crypto_address("")["ok"])


class SharedSettingsTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self._old = os.environ.get("LOCALAPPDATA")
        os.environ["LOCALAPPDATA"] = self._tmp.name

        def restore() -> None:
            if self._old is None:
                os.environ.pop("LOCALAPPDATA", None)
            else:
                os.environ["LOCALAPPDATA"] = self._old

        self.addCleanup(restore)
        self.path = about_support.user_settings_path()
        self.path.parent.mkdir(parents=True)

    def test_unreadable_file_is_left_untouched(self) -> None:
        for broken in (b'{"accent": "#e03545",', b'["not", "an", "object"]'):
            self.path.write_bytes(broken)
            self.assertFalse(about_support.set_suite_language("en")["ok"])
            self.assertFalse(about_support.set_github_update_check(False)["ok"])
            self.assertEqual(self.path.read_bytes(), broken)

    def test_empty_file_is_filled_again(self) -> None:
        for empty in (b"", b"\xef\xbb\xbf\r\n"):
            self.path.write_bytes(empty)
            self.assertTrue(about_support.set_suite_language("en")["ok"])
            self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"language": "en"})

    def test_merge_keeps_unknown_keys_and_leaves_no_temp_file(self) -> None:
        self.path.write_text('{"accent": "#e03545"}', encoding="utf-8")
        self.assertTrue(about_support.set_suite_language("en")["ok"])
        self.assertEqual(
            json.loads(self.path.read_text(encoding="utf-8")),
            {"accent": "#e03545", "language": "en"},
        )
        self.assertEqual([p.name for p in self.path.parent.iterdir()], ["user-settings.json"])


if __name__ == "__main__":
    unittest.main()
