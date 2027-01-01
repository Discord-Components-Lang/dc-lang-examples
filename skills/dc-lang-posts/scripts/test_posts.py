"""Offline smoke tests. Run with python -B scripts/test_posts.py."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import dc_lang as dc
from check import verify

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"


class Posts(unittest.TestCase):
    def test_reminder(self):
        result = verify('message Note { text("Захватите карандаш.") }', "Note", {}, REF)
        self.assertEqual(result["files"], [])
        self.assertEqual(result["payload"]["components"][0]["content"], "Захватите карандаш.")

    def test_workshop(self):
        args = json.loads((REF / "club.json").read_text(encoding="utf-8"))
        result = verify((REF / "club.dc").read_text(encoding="utf-8"), "Club", args, REF)
        blocks = result["payload"]["components"][0]["components"]
        self.assertEqual([x["content"] for x in blocks[1:3]], ["• " + s for s in args["topics"]])
        self.assertEqual(blocks[-1]["components"][0]["url"], args["schedule"])

    def test_long_copy(self):
        source = "message Part(copy: String) { text(copy) }"
        paragraphs = [
            "## Подготовка\n" + "Промойте кисть и снимите лишнюю воду. " * 65 + "\n\n",
            "## Цвет\n" + "Сравните образцы при дневном свете. " * 65,
        ]
        copy = "".join(paragraphs)
        with self.assertRaises(dc.RenderError):
            verify(source, "Part", {"copy": copy}, REF)
        pages = [verify(source, "Part", {"copy": p}, REF) for p in paragraphs]
        self.assertEqual("".join(p["payload"]["components"][0]["content"] for p in pages), copy)

    def test_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "post.json"
            dst = src.with_suffix(".dc")
            src.write_text('{"flags":32768,"components":[{"type":10,"content":"Старт"}]}',
                           encoding="utf-8")
            check = [sys.executable, str(ROOT / "scripts" / "check.py")]
            first = subprocess.check_output(check + [src, "--import-to", dst])
            second = subprocess.check_output(check + [dst])
            self.assertEqual(json.loads(first), json.loads(second))
            self.assertEqual(json.loads(second)["payload"]["components"][0]["content"], "Старт")

    def test_attachment(self):
        source = (REF / "moon.dc").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            with self.assertRaisesRegex(ValueError, "moon.png"):
                verify(source, "Moon", {}, directory)
            # Only file resolution is tested here. Inspect actual art separately.
            (directory / "moon.png").write_bytes(b"fixture")
            result = verify(source, "Moon", {}, directory)
            self.assertEqual(result["files"], ["moon.png"])
            gallery = result["payload"]["components"][0]["components"][-1]
            self.assertEqual(gallery["items"][0]["media"]["url"], "attachment://moon.png")


if __name__ == "__main__":
    unittest.main()
