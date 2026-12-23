import os
from pathlib import Path
import sys
import tempfile
import unittest

from tools.varta_research.tesseract_adapter import run_tesseract_ocr


class TesseractAdapterTests(unittest.TestCase):
    def make_fake_tesseract(self, directory, body=None):
        executable = Path(directory) / "tesseract"
        script = body or """
import sys
if "--version" in sys.argv:
    print("tesseract 5.3.0")
elif "--list-langs" in sys.argv:
    print("List of available languages in fake tessdata:\\neng\\nhin\\nmar")
else:
    print("SYNTHETIC OCR TEXT")
"""
        executable.write_text(f"#!{sys.executable}\n" + script, encoding="utf-8")
        executable.chmod(0o700)
        return str(executable)

    def test_fake_engine_invocation_is_shell_free_and_returns_untrusted_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "synthetic.png"
            image.write_bytes(b"\x89PNG\r\n\x1a\nsynthetic")
            executable = self.make_fake_tesseract(tmp)
            result = run_tesseract_ocr(
                image, languages=("eng", "hin"), executable=executable
            )
            self.assertEqual(result["text"].strip(), "SYNTHETIC OCR TEXT")
            self.assertEqual(result["engine_version"], "tesseract 5.3.0")
            self.assertEqual(result["languages"], ["eng", "hin"])
            self.assertEqual(result["review_status"], "needs_review")
            self.assertEqual(len(result["image_sha256"]), 64)
            self.assertIn("Marathi, not Marwari", result["warning"])

    def test_marwari_is_not_mislabelled_as_tesseract_mar(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "synthetic.png"
            image.write_bytes(b"\x89PNG\r\n\x1a\nsynthetic")
            executable = self.make_fake_tesseract(tmp)
            with self.assertRaisesRegex(ValueError, "Marathi, not Marwari"):
                run_tesseract_ocr(
                    image, languages=("marwari",), executable=executable
                )

    def test_missing_language_pack_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "synthetic.png"
            image.write_bytes(b"\x89PNG\r\n\x1a\nsynthetic")
            script = """
import sys
if "--version" in sys.argv:
    print("tesseract 5.3.0")
elif "--list-langs" in sys.argv:
    print("eng")
else:
    print("should not execute")
"""
            executable = self.make_fake_tesseract(tmp, script)
            with self.assertRaisesRegex(ValueError, "not installed: hin"):
                run_tesseract_ocr(
                    image, languages=("hin",), executable=executable
                )

    def test_oversized_and_unsupported_images_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "synthetic.png"
            image.write_bytes(b"\x89PNG\r\n\x1a\n" + b"x" * 100)
            executable = self.make_fake_tesseract(tmp)
            with self.assertRaisesRegex(ValueError, "size limit"):
                run_tesseract_ocr(
                    image, executable=executable, max_image_bytes=32
                )
            other = Path(tmp) / "synthetic.pdf"
            other.write_bytes(b"%PDF-")
            with self.assertRaisesRegex(ValueError, "PNG or JPEG"):
                run_tesseract_ocr(other, executable=executable)

    def test_invalid_resource_bounds_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            image = Path(tmp) / "synthetic.png"
            image.write_bytes(b"\x89PNG\r\n\x1a\nsynthetic")
            executable = self.make_fake_tesseract(tmp)
            with self.assertRaises(ValueError):
                run_tesseract_ocr(
                    image, executable=executable, timeout_seconds=True
                )


if __name__ == "__main__":
    unittest.main()
