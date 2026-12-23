import copy
import unittest

from tools.varta_research.manifest_chain import (
    ZERO_HASH,
    build_evidence_chain,
    verify_evidence_chain,
)


class EvidenceManifestChainTests(unittest.TestCase):
    def record(self, page=1, text="Synthetic page text"):
        return {
            "source_id": "SYNTH-CHAIN-01",
            "publisher": "Synthetic archive",
            "source_url": "https://example.org/synthetic.pdf",
            "retrieved_at": "2026-12-23T12:00:00+05:30",
            "source_sha256": "b" * 64,
            "page_number": page,
            "content_kind": "extracted_text",
            "confidence": 0.0,
            "citation_anchor": f"p{page}:text",
            "review_status": "needs_review",
            "source_file": "synthetic.pdf",
            "text": text,
            "extraction_status": "TEXT_EXTRACTED",
            "review_note": "Synthetic test only",
        }

    def test_builds_and_verifies_ordered_chain(self):
        chain = build_evidence_chain([self.record(1), self.record(2)])
        self.assertEqual(chain[0]["previous_hash"], ZERO_HASH)
        self.assertEqual(chain[1]["previous_hash"], chain[0]["chain_hash"])
        self.assertEqual(verify_evidence_chain(chain), [])

    def test_text_tampering_is_detected(self):
        chain = build_evidence_chain([self.record()])
        changed = copy.deepcopy(chain)
        changed[0]["record"]["text"] = "Changed after extraction"
        self.assertIn("entry 1 chain hash mismatch", verify_evidence_chain(changed))

    def test_reordering_or_previous_hash_tampering_is_detected(self):
        chain = build_evidence_chain([self.record(1), self.record(2)])
        changed = copy.deepcopy(chain)
        changed[1]["previous_hash"] = ZERO_HASH
        self.assertTrue(verify_evidence_chain(changed))

    def test_sequence_and_record_metadata_are_validated(self):
        chain = build_evidence_chain([self.record()])
        changed = copy.deepcopy(chain)
        changed[0]["sequence"] = True
        self.assertTrue(verify_evidence_chain(changed))
        with self.assertRaisesRegex(ValueError, "invalid"):
            build_evidence_chain([{**self.record(), "source_url": "http://example.org/x"}])

    def test_empty_chain_and_unapproved_fields_fail_closed(self):
        with self.assertRaises(ValueError):
            build_evidence_chain([])
        bad = self.record()
        bad["pan"] = "synthetic-placeholder"
        with self.assertRaisesRegex(ValueError, "unsupported fields"):
            build_evidence_chain([bad])

    def test_chain_does_not_return_or_require_external_signing_keys(self):
        chain = build_evidence_chain([self.record()])
        self.assertNotIn("private_key", chain[0])
        self.assertNotIn("signature", chain[0])
        self.assertEqual(verify_evidence_chain(chain), [])


if __name__ == "__main__":
    unittest.main()
