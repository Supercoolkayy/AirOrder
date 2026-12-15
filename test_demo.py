"""Regression checks for the downloadable Northline example."""
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest

import demo


class DemoTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "snapshot"
        shutil.copytree(demo.EVIDENCE, self.folder)
        self.manifest = self.folder / "evidence.json"
        self.data = json.loads(self.manifest.read_text(encoding="utf-8"))

    def test_clean_export(self):
        demo.check(self.folder)
        output = self.folder.parent / "site"
        demo.build(output)
        self.assertTrue((output / "index.html").is_file())
        self.assertNotIn("data-video", (output / "index.html").read_text(encoding="utf-8"))
        self.assertEqual(demo.checksum(output / "creative.wav"), demo.checksum(demo.AD))
        self.assertFalse((output / "private").exists())

    def test_replaced_recording(self):
        shutil.copyfile(self.folder / "airing-3.wav", self.folder / "airing-1.wav")
        with self.assertRaisesRegex(ValueError, "airing-1.wav"):
            demo.check(self.folder)

    def test_duplicate_payment(self):
        first, second, _ = self.data["campaigns"][0]["slots"]
        second["paymentHash"] = first["paymentHash"]
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "payment hash"):
            demo.check(self.folder)

    def test_extra_credit(self):
        self.data["reconciliation"]["after"]["station"]["local_balance"] = hex(2 * demo.CKB)
        self.manifest.write_text(json.dumps(self.data), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "station channel"):
            demo.check(self.folder)
