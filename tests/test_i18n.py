# Copyright (C) 2026 Mr-Aurevo-X
# SPDX-License-Identifier: GPL-3.0-or-later
"""The app is complete in French and English.

ui/i18n.js and the donation dialog's own dictionary have the same keys in fr and en, no empty
text, the same {placeholders}, and every key the page asks for exists.
Run: python -m unittest discover -s tests   (needs Node.js on PATH)
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UI = ROOT / "ui"
NODE = shutil.which("node")

_LOAD = """
global.window = global;
require(process.argv[1]);
process.stdout.write(JSON.stringify(window.GameChangelogI18n.I18N));
"""


def _dict() -> dict[str, dict[str, str]]:
    out = subprocess.run(
        [NODE, "-e", _LOAD, str(UI / "i18n.js")],
        capture_output=True, text=True, encoding="utf-8", timeout=60, check=True,
    )
    return json.loads(out.stdout)


def _block(text: str, name: str) -> dict[str, dict[str, str]]:
    """fr / en parts of `const NAME = { fr: {...}, en: {...} };` in a plain script."""
    start = text.index(f"const {name} = {{")
    body = text[start:text.index("\n  };", start)]
    fr, en = body.split("\n    en: {", 1)
    pair = re.compile(r'^ {6}([A-Za-z_]\w*):\s*\n?\s*"((?:[^"\\]|\\.)*)"', re.M)
    return {"fr": dict(pair.findall(fr)), "en": dict(pair.findall(en))}


def _placeholders(text: str) -> set[str]:
    return set(re.findall(r"\{(\w+)\}", text))


@unittest.skipUnless(NODE, "Node.js not found")
class FrenchEnglish(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.d = _dict()
        cls.fr, cls.en = cls.d["fr"], cls.d["en"]

    def test_only_fr_and_en(self) -> None:
        self.assertEqual(sorted(self.d), ["en", "fr"])

    def test_same_keys(self) -> None:
        self.assertEqual(sorted(set(self.fr) - set(self.en)), [], "missing in en")
        self.assertEqual(sorted(set(self.en) - set(self.fr)), [], "missing in fr")

    def test_no_empty_text(self) -> None:
        for lang in ("fr", "en"):
            for key, value in self.d[lang].items():
                with self.subTest(lang=lang, key=key):
                    self.assertTrue(str(value).strip())

    def test_same_placeholders(self) -> None:
        for key in self.fr:
            with self.subTest(key=key):
                self.assertEqual(_placeholders(self.fr[key]), _placeholders(self.en[key]))

    def test_page_keys_exist(self) -> None:
        html = (UI / "index.html").read_text(encoding="utf-8")
        keys = set(re.findall(r'data-i18n(?:-aria|-title|-placeholder)?="([^"]+)"', html))
        app = (UI / "app.js").read_text(encoding="utf-8")
        keys |= set(re.findall(r'\bt\("([A-Za-z_]\w*)"', app))
        keys |= set(re.findall(r'hostMsg\([^,]+, "([A-Za-z_]\w*)"\)', app))
        self.assertEqual(sorted(k for k in keys if k not in self.fr), [])

    def test_service_states_and_host_errors_translated(self) -> None:
        for state in ("ok", "degraded", "down"):
            self.assertIn(f"svc_{state}", self.fr)
        host = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "host").glob("*.py"))
        codes = {"invalid_appid", "entry_not_found", "steam_not_found", "no_steam_account",
                 "library_cache_empty", "steam_detect_timeout"}
        for code in codes:
            with self.subTest(code=code):
                self.assertIn(f'"{code}"', host)
                self.assertIn(f"hostErr_{code}", self.fr)


class DonationDialog(unittest.TestCase):
    def test_same_keys_and_terms(self) -> None:
        text = (UI / "support-crypto.js").read_text(encoding="utf-8")
        d = _block(text, "I18N")
        self.assertEqual(sorted(d["fr"]), sorted(d["en"]))
        self.assertIn("terms", d["fr"])
        self.assertIn("licen", d["en"]["terms"])
        self.assertIn("irreversible", d["en"]["terms"])


class PageLayers(unittest.TestCase):
    def test_layers_over_the_page_are_fixed_by_id(self):
        """The kit (standalone.css) puts the children of <body> back in the page flow, whatever their class says."""
        css = (UI / "styles.css").read_text(encoding="utf-8")
        for layer in ("loadingOverlay",):
            with self.subTest(layer=layer):
                self.assertRegex(css, rf"#{layer} \{{\s*position: fixed;")


if __name__ == "__main__":
    unittest.main()
