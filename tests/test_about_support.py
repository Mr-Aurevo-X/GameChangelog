# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""About: source checkouts are detected by their files; donations come from the bundled list."""

from __future__ import annotations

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


if __name__ == "__main__":
    unittest.main()
