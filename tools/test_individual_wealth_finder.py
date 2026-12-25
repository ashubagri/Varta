"""Privacy and routing tests for the Individual Wealth Finder.

The tests use only synthetic clues and public issuer-level CSV files. They do
not access investor-level records or submit personal data to any service.
"""
import csv
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "individual-wealth-finder.html"


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs).get("href", ""))


class IndividualWealthFinderPrivacyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = PAGE.read_text(encoding="utf-8")
    
    def test_page_is_linked_from_forgotten_shareholders(self):
        landing = (ROOT / "forgotten-shareholders.html").read_text(encoding="utf-8")
        self.assertIn('href="individual-wealth-finder.html"', landing)
        self.assertIn("Individual Wealth Finder", landing)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://ashubagri.github.io/Varta/individual-wealth-finder.html", sitemap)

    def test_personal_clue_fields_are_optional_and_not_sensitive_identifiers(self):
        for field in ("holderName", "nameVariants", "familyRelation", "familyName", "oldAddress", "company", "certificateClue", "holdingType", "holderStatus"):
            self.assertIn(f'id="{field}"', self.html)
        for forbidden in ('id="pan"', 'id="aadhaar"', 'id="otp"', 'id="bankAccount"',
                          'id="folio"', 'id="dpClientId"', 'type="file"'):
            self.assertNotIn(forbidden, self.html.lower())

    def test_personal_clues_are_not_persisted_or_sent(self):
        for forbidden in ("localStorage", "sessionStorage", "indexedDB", "sendBeacon",
                          "URLSearchParams", "location.search", "navigator.sendBeacon"):
            self.assertNotIn(forbidden.lower(), self.html.lower())
        self.assertNotRegex(self.html, r"fetch\s*\([^)]*(holderName|familyName|oldAddress)")
        self.assertIn("fetch(src.file", self.html)
        self.assertIn("Personal name and family-name clues are not sent", self.html)

    def test_name_variations_and_family_relation_are_local_only_fields(self):
        self.assertIn('id="nameVariants"', self.html)
        self.assertIn('id="familyRelation"', self.html)
        self.assertIn('value="father">Father\'s name', self.html)
        self.assertIn('value="husband">Husband\'s name', self.html)
        self.assertIn('id="certificateClue"', self.html)
        self.assertIn("Do not enter PAN, Aadhaar, OTP, bank details", self.html)
        self.assertIn("individual-wealth-finder-privacy-model.md", self.html)
        self.assertIn("nameVariants", self.html[self.html.index('const fields='):self.html.index('const sources=')])

    def test_privacy_model_documents_no_server_side_personal_data(self):
        policy = (ROOT / "data/forgotten-shareholders/research/individual-wealth-finder-privacy-model.md").read_text(encoding="utf-8")
        for phrase in ("No server-side personal data is stored", "MFA", "RBAC", "retention", "deletion", "audit", "threat model"):
            self.assertIn(phrase.lower(), policy.lower())

    def test_only_fixed_public_issuer_csv_sources_are_fetched(self):
        expected = (
            "issuer-dividend-disclosures.csv",
            "iepf-public-disclosures.csv",
            "corporate-action-history.csv",
            "company-name-successor-events.csv",
            "company-history-events.csv",
            "company-identity-aliases.csv",
            "issuer-alias-evidence-register.csv",
            "issuer-identity-evidence.csv",
            "issuer-security-history.csv",
            "historical-listing-evidence.csv",
            "delisting-evidence-register.csv",
            "iepf-issuer-filing-index.csv",
            "issuer-iepfevidence-register.csv",
            "issuer-year-coverage.csv",
            "issuer-rta-contact-directory.csv",
            "issuer-rta-contacts.csv",
            "issuer-rta-evidence.csv",
            "issuer-verification-register.csv",
            "bse-2017-delisting-55.csv",
            "bse-2023-compulsory-delisting-73.csv",
            "bse-delisting-status-corrections.csv",
            "cse-2023-rule21b-delist.csv",
            "cse-217-issuer-research-queue.csv",
            "cse-217-ogd-company-master-candidates.csv",
            "nse-70-cohort-index-crosscheck-2026-12-11.csv",
            "nse-delisting-committee-order-index.csv",
            "nse-delisting-committee-orders-2016-2018.csv",
            "nse-delisting-committee-orders-2020.csv",
            "nse-scheme-document-index-sample.csv",
            "sebi-capital-market-debarment-1999.csv",
            "sebi-debarred-companies-1999.csv",
            "sebi-vanishing-notice-1999.csv",
            "ogd-company-master-candidates.csv",
            "lok-sabha-2000-142-company-status-crosswalk.csv",
            "lok-sabha-2000-not-traceable-24-crosswalk.csv",
            "regional-exchange-register.csv",
            "national-source-coverage-register.csv",
            "official-data-access-register.csv",
            "rta-directory.csv",
        )
        for filename in expected:
            self.assertIn(filename, self.html)
            path = ROOT / "data" / "forgotten-shareholders" / filename
            self.assertTrue(path.is_file(), filename)
            with path.open(encoding="utf-8-sig", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertTrue(rows, filename)
        self.assertEqual(self.html.count('file:"data/forgotten-shareholders/'), 39)

    def test_official_personal_search_handoffs_are_present(self):
        for url in (
            "https://www.iepf.gov.in/",
            "https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html",
            "https://nsdl.co.in/",
            "https://www.cdslindia.com/",
        ):
            self.assertIn(url, self.html)
        self.assertIn("official mca/iepfa services", self.html.lower())
        self.assertIn("https://www.unclaimedassetsportal.in", self.html)
        self.assertIn("https://iepfa.gov.in/login", self.html)
        self.assertIn("29 May 2026", self.html)
        self.assertIn("Search Unclaimed / Unpaid Amount and Shares", self.html)
        self.assertIn("historical guidance only", self.html)
        self.assertIn("Father/Husband Name", self.html)
        self.assertIn("Folio Number", self.html)
        self.assertIn("exact folio number printed on it", self.html.lower())

    def test_links_do_not_embed_user_search_values(self):
        parser = LinkCollector()
        parser.feed(self.html)
        for href in parser.links:
            self.assertNotIn("holderName", href)
            self.assertNotIn("familyName", href)
            self.assertNotIn("oldAddress", href)
            self.assertNotIn("company=", href.lower())

    def test_company_matcher_is_scoped_to_issuer_name_fields(self):
        self.assertIn("function matchIssuerName(query,row,source)", self.html)
        self.assertIn("matchFields:", self.html)
        self.assertIn("All distinctive company-name terms match", self.html)
        self.assertNotIn("nameMatches(company,candidates)", self.html)
        self.assertIn("function coreTokens(value)", self.html)
        self.assertIn("Confidence / identity assessment:", self.html)
        self.assertIn("Next verification:", self.html)
        self.assertIn("Source title / reference:", self.html)
        self.assertIn("Issuer-year coverage:", self.html)
        self.assertIn("Identifiers in source:", self.html)
        self.assertIn("Multiple distinct issuer identities appear", self.html)

    def test_external_evidence_links_require_https(self):
        self.assertIn("function safeExternalUrl(value)", self.html)
        self.assertIn("function classifyEvidenceStatus(raw)", self.html)
        self.assertIn('if(s.includes("UNVERIFIED"))return "Unresolved"', self.html)
        self.assertIn('s.includes("NOT STATED")', self.html)
        self.assertIn('s.includes("NOT RECORDED")', self.html)
        for status in ("Verified", "Partial", "Unresolved", "Conflicting", "Restricted / inaccessible", "Not checked"):
            self.assertIn(status, self.html)
        self.assertIn('url.protocol!=="https:"', self.html)
        self.assertIn("url.username||url.password", self.html)
        self.assertIn("Source link withheld because it is not a valid HTTPS URL", self.html)

    def test_live_coverage_is_explicitly_not_nationwide(self):
        self.assertIn('id="coveragePanel"', self.html)
        self.assertIn('id="coverageRows"', self.html)
        self.assertIn("coverage denominator: not available", self.html.lower())
        self.assertIn("no nationwide company/investor denominator is available", self.html.lower())
        self.assertIn("Coverage unavailable", self.html)

    def test_current_official_and_legacy_search_routes_are_distinguished(self):
        self.assertIn("iepf-5-Claimant.html", self.html)
        self.assertIn("MCA legacy investor-search help", self.html)
        self.assertIn("IEPFA's personal search is a separate official service", self.html)
        self.assertIn("Official routes and guidance last checked: 20 December 2026", self.html)
        self.assertIn("VARTA does not collect fees or accept claims", self.html)

    def test_results_are_explicitly_not_proof_of_ownership(self):
        for phrase in ("not proof of ownership", "does not prove personal ownership",
                       "verified holding", "verified entitlement", "no recovery or claim approval is guaranteed"):
            self.assertIn(phrase, self.html.lower())


    def test_all_39_public_registers_match_audited_row_counts_and_have_no_exact_duplicate_rows(self):
        expected_rows = {
            "issuer-dividend-disclosures.csv": 46,
            "iepf-public-disclosures.csv": 23,
            "corporate-action-history.csv": 8,
            "company-name-successor-events.csv": 14,
            "company-history-events.csv": 33,
            "company-identity-aliases.csv": 84,
            "issuer-alias-evidence-register.csv": 14,
            "issuer-identity-evidence.csv": 117,
            "issuer-security-history.csv": 141,
            "historical-listing-evidence.csv": 63,
            "delisting-evidence-register.csv": 155,
            "iepf-issuer-filing-index.csv": 164,
            "issuer-iepfevidence-register.csv": 18,
            "issuer-year-coverage.csv": 352,
            "issuer-rta-contact-directory.csv": 71,
            "issuer-rta-contacts.csv": 5,
            "issuer-rta-evidence.csv": 12,
            "issuer-verification-register.csv": 136,
            "bse-2017-delisting-55.csv": 55,
            "bse-2023-compulsory-delisting-73.csv": 73,
            "bse-delisting-status-corrections.csv": 8,
            "cse-2023-rule21b-delist.csv": 217,
            "cse-217-issuer-research-queue.csv": 217,
            "cse-217-ogd-company-master-candidates.csv": 228,
            "nse-70-cohort-index-crosscheck-2026-12-11.csv": 70,
            "nse-delisting-committee-order-index.csv": 30,
            "nse-delisting-committee-orders-2016-2018.csv": 74,
            "nse-delisting-committee-orders-2020.csv": 27,
            "nse-scheme-document-index-sample.csv": 20,
            "sebi-capital-market-debarment-1999.csv": 49,
            "sebi-debarred-companies-1999.csv": 49,
            "sebi-vanishing-notice-1999.csv": 70,
            "ogd-company-master-candidates.csv": 70,
            "lok-sabha-2000-142-company-status-crosswalk.csv": 49,
            "lok-sabha-2000-not-traceable-24-crosswalk.csv": 13,
            "regional-exchange-register.csv": 24,
            "national-source-coverage-register.csv": 12,
            "official-data-access-register.csv": 54,
            "rta-directory.csv": 4,
        }
        self.assertEqual(len(expected_rows), 39)
        total_rows = 0
        for filename, expected_count in expected_rows.items():
            path = ROOT / "data" / "forgotten-shareholders" / filename
            with self.subTest(register=filename):
                with path.open(encoding="utf-8-sig", newline="") as handle:
                    rows = list(csv.DictReader(handle))
                self.assertEqual(len(rows), expected_count)
                self.assertEqual(len(rows), len({tuple(sorted(row.items())) for row in rows}),
                                 "Exact duplicate full rows must be reviewed, not silently retained")
                total_rows += len(rows)
        self.assertEqual(total_rows, 2869)


    def test_bhuvan_and_blue_diamond_have_separate_issuer_ids(self):
        data = ROOT / "data" / "forgotten-shareholders"
        with (data / "issuer-identity-evidence.csv").open(encoding="utf-8-sig", newline="") as handle:
            identity = list(csv.DictReader(handle))
        bhuvan = [r for r in identity if r["varta_id"] == "VFS-0096"]
        blue = [r for r in identity if r["varta_id"] == "VFS-0137"]
        self.assertTrue(bhuvan)
        self.assertTrue(blue)
        self.assertEqual({r["notice_name"] for r in bhuvan}, {"BHUVAN TRIPURA INDUSTRIES LTD"})
        self.assertEqual({r["notice_name"] for r in blue}, {"BLUE DIAMOND SECURITIES AND FINANCE LTD"})

        with (data / "issuer-security-history.csv").open(encoding="utf-8-sig", newline="") as handle:
            securities = list(csv.DictReader(handle))
        blue_security = {r["record_id"]: r for r in securities if r["record_id"] in {"SEC-0048", "SEC-0049"}}
        self.assertEqual(set(blue_security), {"SEC-0048", "SEC-0049"})
        self.assertTrue(all(r["varta_id"] == "VFS-0137" for r in blue_security.values()))
        self.assertTrue(all("BLUE DIAMOND" in r["issuer_name"] for r in blue_security.values()))

        with (data / "historical-listing-evidence.csv").open(encoding="utf-8-sig", newline="") as handle:
            listings = {r["evidence_id"]: r for r in csv.DictReader(handle)}
        self.assertEqual(listings["HLE-0033"]["varta_id"], "VFS-0096")
        self.assertEqual(listings["HLE-0034"]["varta_id"], "VFS-0137")

        with (data / "issuer-verification-register.csv").open(encoding="utf-8-sig", newline="") as handle:
            verification = list(csv.DictReader(handle))
        by_id = {r["varta_id"]: r for r in verification if r["varta_id"] in {"VFS-0096", "VFS-0137"}}
        self.assertEqual(by_id["VFS-0096"]["candidate_exchange_code"], "CSE 12053")
        self.assertEqual(by_id["VFS-0137"]["candidate_exchange_code"], "CSE 12083; SEBI ISIN INE454C01017")
        self.assertEqual(by_id["VFS-0137"]["candidate_entity_name"], "BLUE DIAMOND SECURITIES & FINANCE LTD")



    def test_notice_only_identity_rows_keep_sebi_source_without_identity_upgrade(self):
        data = ROOT / "data" / "forgotten-shareholders"
        notice = read_rows(data / "sebi-vanishing-notice-1999.csv")
        notice_by_id = {r["varta_id"]: r for r in notice}
        identity = read_rows(data / "issuer-identity-evidence.csv")
        verification = read_rows(data / "issuer-verification-register.csv")
        notice_url = "https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html"
        self.assertTrue(all((r.get("source_url") or "").strip() for r in identity))
        self.assertTrue(all((r.get("primary_source_urls") or r.get("other_source_urls") or "").strip() for r in verification))

        for row in identity:
            if notice_url in (row.get("source_url") or ""):
                self.assertEqual(row["notice_name"], notice_by_id[row["varta_id"]]["company_name_as_published"])
        newly_linked_identity_ids = {"VFS-0015", "VFS-0017", "VFS-0022",
                                     "VFS-0025", "VFS-0026", "VFS-0030", "VFS-0034"}
        arrow = next(row for row in identity if row["varta_id"] == "VFS-0009")
        self.assertIn("SEBI ISIN directory", arrow["source_class"])
        self.assertIn("CIN/exchange status unresolved", arrow["provenance_status"])
        self.assertNotIn("notice-name only", arrow["provenance_status"].lower())
        kemistar_identity = next(row for row in identity if row["varta_id"] == "VFS-0031")
        self.assertIn("kemistar corporation limited", kemistar_identity["candidate_entity_name"].lower())
        self.assertIn("L24233GJ1994PLC022845", kemistar_identity["candidate_CIN"])
        self.assertIn("INE971L01029", kemistar_identity["identity_assessment"])
        self.assertIn("1999 SEBI notice", kemistar_identity["identity_assessment"])
        for varta_id in newly_linked_identity_ids:
            matching = [row for row in identity if row["varta_id"] == varta_id]
            self.assertTrue(matching, varta_id)
            notice_rows = [row for row in matching if notice_url in (row.get("source_url") or "")]
            self.assertTrue(notice_rows, varta_id)
            self.assertTrue(all("notice-name only" in (row.get("provenance_status") or "").lower()
                                for row in notice_rows), varta_id)

        chirau = next(row for row in verification if row["varta_id"] == "VFS-0013")
        self.assertEqual(chirau["candidate_CIN"], "L92100DL1994PLC059093")
        self.assertIn("Crystal Business System Limited", chirau["source_assessment"])
        self.assertIn("security/ISIN continuity", chirau["source_assessment"])
        self.assertNotIn("notice-name only", chirau["source_assessment"].lower())
        kemistar = next(row for row in verification if row["varta_id"] == "VFS-0031")
        self.assertEqual(kemistar["candidate_CIN"], "L24233GJ1994PLC022845")
        self.assertIn("INE971L01029", kemistar["source_assessment"])
        self.assertIn("1999 notice cohort", kemistar["source_assessment"])
        self.assertNotIn("notice-name only", kemistar["source_assessment"].lower())


        newly_linked_verification_ids = {
            "VFS-0009", "VFS-0015", "VFS-0017", "VFS-0022", "VFS-0025",
            "VFS-0026", "VFS-0030", "VFS-0034",
            *{f"VFS-{n:04d}" for n in range(49, 71) if n not in {49, 53}}
        }
        for row in verification:
            if notice_url in (row.get("primary_source_urls") or ""):
                self.assertEqual(row["notice_name"], notice_by_id[row["varta_id"]]["company_name_as_published"])
        for varta_id in newly_linked_verification_ids:
            matching = [row for row in verification if row["varta_id"] == varta_id]
            self.assertTrue(matching, varta_id)
            notice_rows = [row for row in matching
                           if notice_url in (row.get("primary_source_urls") or "")]
            self.assertTrue(notice_rows, varta_id)
            for row in notice_rows:
                self.assertIn("notice-name only", (row.get("source_assessment") or "").lower())
                status = (row.get("provenance_status") or "").lower()
                self.assertTrue("unresolved" in status or "no legal identity or security continuity inferred" in status, row)


    def test_cilson_cross_cohort_records_share_one_issuer_id(self):
        data = ROOT / "data" / "forgotten-shareholders"
        with (data / "issuer-identity-evidence.csv").open(encoding="utf-8-sig", newline="") as handle:
            identity = list(csv.DictReader(handle))
        cilson = [r for r in identity if r["varta_id"] == "VFS-0014"]
        self.assertTrue(any("CILSON FINANCE & INVST." in r["notice_name"] for r in cilson))
        self.assertTrue(any("CILSON FINANCE And INVESTMENT" in r["notice_name"] for r in cilson))
        self.assertFalse(any(r["varta_id"] == "VFS-0105" for r in identity))
        self.assertTrue(all(r["candidate_CIN"] == "L65921DL1994PLC056823" for r in cilson))

        with (data / "issuer-security-history.csv").open(encoding="utf-8-sig", newline="") as handle:
            securities = list(csv.DictReader(handle))
        sec = next(r for r in securities if r["record_id"] == "SEC-0058")
        self.assertEqual(sec["varta_id"], "VFS-0014")

        with (data / "historical-listing-evidence.csv").open(encoding="utf-8-sig", newline="") as handle:
            listings = list(csv.DictReader(handle))
        listing_by_id = {r["evidence_id"]: r for r in listings}
        self.assertEqual(listing_by_id["HLE-0004"]["varta_id"], "VFS-0014")
        self.assertEqual(listing_by_id["HLE-0043"]["varta_id"], "VFS-0014")
        self.assertEqual(listing_by_id["HLE-0004"]["listing_or_admission_date"], "1995-08-05")
        self.assertEqual(listing_by_id["HLE-0043"]["listing_or_admission_date"], "1995-08-03")
        evidence_ids = [r["evidence_id"] for r in listings]
        self.assertEqual(len(evidence_ids), len(set(evidence_ids)))
        self.assertEqual(listing_by_id["HLE-0003"]["varta_id"], "VFS-0039")
        self.assertEqual(listing_by_id["HLE-0064"]["varta_id"], "VFS-0007")

        with (data / "issuer-verification-register.csv").open(encoding="utf-8-sig", newline="") as handle:
            verification = list(csv.DictReader(handle))
        cilson_verification = [r for r in verification if r["varta_id"] == "VFS-0014"]
        self.assertEqual(len(cilson_verification), 1)
        self.assertIn("CSE 13069", cilson_verification[0]["candidate_exchange_code"])
        self.assertFalse(any(r["varta_id"] == "VFS-0105" for r in verification))


if __name__ == "__main__":
    unittest.main()
