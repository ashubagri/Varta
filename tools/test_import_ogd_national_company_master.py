import gzip
import http.client
import json
import importlib.util
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("import_ogd_national_company_master.py")
SPEC = importlib.util.spec_from_file_location("national_mca_importer", MODULE_PATH)
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


class NationalMCAImporterTests(unittest.TestCase):
    def test_page_export_is_allowlisted_and_hashable(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "page.csv.gz"
            digest, size, blank = mod.write_page(path, [{
                "CIN": "U12345RJ2020PTC000001",
                "CompanyName": "EXAMPLE PRIVATE LIMITED",
                "Listingstatus": "Unlisted",
                "Registered_Office_Address": "MUST NOT BE EXPORTED",
                "DirectorName": "MUST NOT BE EXPORTED",
            }])
            self.assertEqual(len(digest), 64)
            self.assertGreater(size, 0)
            self.assertEqual(blank, 0)
            with gzip.open(path, "rt", encoding="utf-8", newline="") as handle:
                data = handle.read()
            self.assertIn("EXAMPLE PRIVATE LIMITED", data)
            self.assertNotIn("MUST NOT BE EXPORTED", data)
            self.assertNotIn("Registered_Office_Address", data)

    def test_manifest_write_is_atomic_and_resume_checks_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pages = root / "pages"
            pages.mkdir()
            page = pages / "page-000000000000.csv.gz"
            page.write_bytes(b"fixture")
            import hashlib
            manifest = {
                "resource_id": mod.RESOURCE_ID,
                "page_size": 1000,
                "pages": [{"file": page.name, "csv_gzip_sha256": hashlib.sha256(b"fixture").hexdigest()}],
                "next_offset": 1,
                "status": "in_progress",
            }
            path = root / "manifest.json"
            mod.atomic_json(path, manifest)
            self.assertTrue(path.is_file())
            self.assertFalse(path.with_suffix(".json.tmp").exists())
            self.assertEqual(mod.load_manifest(path, pages, 1000)["next_offset"], 1)
            page.write_bytes(b"tampered")
            with self.assertRaises(mod.ImportErrorSafe):
                mod.load_manifest(path, pages, 1000)


    def test_resume_accepts_legacy_sha256_manifest_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pages = root / "pages"
            pages.mkdir()
            page = pages / "page-000000000000.csv.gz"
            page.write_bytes(b"legacy-fixture")
            import hashlib
            manifest = {
                "resource_id": mod.RESOURCE_ID,
                "page_size": 1000,
                "pages": [{"file": page.name, "sha256": hashlib.sha256(b"legacy-fixture").hexdigest()}],
                "next_offset": 1,
                "status": "in_progress",
            }
            path = root / "manifest.json"
            mod.atomic_json(path, manifest)
            self.assertEqual(mod.load_manifest(path, pages, 1000)["next_offset"], 1)

    def test_incomplete_http_read_is_retried(self):
        payload = {"status": "ok", "records": [{"CIN": "U1", "CompanyName": "EXAMPLE"}]}
        raw = json.dumps(payload).encode("utf-8")

        class Response:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self):
                return raw

        with patch.object(mod, "urlopen", side_effect=[
            http.client.IncompleteRead(b'{"records":', 100), Response(),
        ]) as mocked, patch.object(mod.time, "sleep"):
            result, response_bytes = mod.request_page(0, 10, "test-key", 1, 1, 0)
        self.assertEqual(result["records"][0]["CompanyName"], "EXAMPLE")
        self.assertEqual(response_bytes, raw)
        self.assertEqual(mocked.call_count, 2)
    def test_safe_schema_excludes_personal_or_address_fields(self):
        self.assertNotIn("Registered_Office_Address", mod.SAFE_FIELDS)
        self.assertNotIn("DirectorName", mod.SAFE_FIELDS)
        self.assertTrue({"CIN", "CompanyName"}.issubset(set(mod.SAFE_FIELDS)))


if __name__ == "__main__":
    unittest.main()
