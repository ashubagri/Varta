"""Privacy and evidence-gate tests for VARTA Forgotten Shareholders public registers.

These tests validate public issuer-level datasets only. They never inspect or
ingest investor-level filings, certificate images, or personal claim documents.
"""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "forgotten-shareholders"

FORBIDDEN_COLUMNS = {
    "investor_name", "shareholder_name", "family_name", "pan", "aadhaar",
    "passport", "folio", "folio_number", "dp_id", "client_id", "address",
    "bank_account", "ifsc", "signature", "otp", "certificate_image",
    "mobile_number", "email_id",
}


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def normalized_header(value):
    return re.sub(r"[^a-z0-9]+", "_", (value or "").strip().lower()).strip("_")


class ForgottenShareholdersEvidenceTests(unittest.TestCase):
    def test_iepf_register_is_issuer_level_and_excludes_personal_columns(self):
        path = DATA / "iepf-issuer-filing-index.csv"
        rows = read_rows(path)
        self.assertTrue(rows, "IEPF issuer workqueue must not be empty")
        headers = {normalized_header(k) for k in rows[0]}
        self.assertFalse(headers & FORBIDDEN_COLUMNS)
        self.assertTrue({"varta_id", "notice_company_name", "form_type",
                         "issuer_filing_status"} <= headers)
        self.assertTrue(all(r.get("form_type") in {"IEPF-2", "IEPF-4"} for r in rows))
        self.assertTrue(all(r.get("varta_id") and r.get("notice_company_name") for r in rows))

    def test_iepf_public_access_assessment_is_official_and_not_issuer_specific(self):
        rows = read_rows(DATA / "iepf-public-access-assessment.csv")
        self.assertEqual({r.get("form_type") for r in rows}, {"IEPF-2", "IEPF-4"})
        for row in rows:
            self.assertIn("Restricted Access (CAT-3)", row.get("access_classification", ""))
            self.assertTrue((row.get("official_source_url") or "").startswith("https://"))
            self.assertIn("does not establish", (row.get("what_this_does_not_establish") or "").lower())
            self.assertIn("Not verified for any individual issuer", row.get("issuer_level_review_status", ""))

    def test_iepf_rows_do_not_claim_verification_without_source_evidence(self):
        rows = read_rows(DATA / "iepf-issuer-filing-index.csv")
        for row in rows:
            status = (row.get("issuer_filing_status") or "").lower()
            if "verified" in status and "not verified" not in status:
                source = (row.get("filing_source_url") or row.get("source_url") or "").strip()
                note = (row.get("filing_source_note") or row.get("source_note") or "").strip()
                self.assertTrue(source.startswith("https://"), row)
                self.assertTrue(note, row)

    def test_history_event_verification_has_date_source_and_clause(self):
        rows = read_rows(DATA / "company-history-events.csv")
        self.assertTrue(rows)
        for row in rows:
            status = (row.get("verification_status") or "").strip().lower()
            if status == "verified":
                self.assertRegex(row.get("effective_date", ""), r"^\d{4}-\d{2}-\d{2}$", row)
                self.assertTrue((row.get("source_url") or "").startswith("https://"), row)
                self.assertTrue((row.get("source_title") or "").strip(), row)
                self.assertTrue((row.get("source_page_or_clause") or "").strip(), row)
                self.assertTrue((row.get("evidence_class") or "").strip(), row)

    def test_company_history_tracker_separates_exchange_lifecycle_events(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('id="exchangeLifecycle"', page)
        self.assertIn('id="lifecycleRows"', page)
        self.assertIn('id="lifecycleType"', page)
        for category in ("listing", "suspension", "delisting", "relisting", "restoration"):
            self.assertIn(f'option value="{category}"', page)
        self.assertIn("function lifecycleCategory(type)", page)
        self.assertIn("if(/relist|re admission|readmission/.test(t))return 'relisting'", page)
        self.assertIn("if(/delist/.test(t))return 'delisting'", page)
        self.assertIn("lifecycleCategory(e.event_type)===typeFilter", page)
        self.assertIn("No relisting or re-admission event is currently recorded", page)
        self.assertIn("This is not evidence that no relisting occurred", page)
        self.assertIn("does not by itself prove that an old holder received successor shares", page)
        self.assertIn("exchange_before:r[ei.exchange_before]", page)
        self.assertIn("exchange_after:r[ei.exchange_after]", page)

    def test_lifecycle_continuity_is_explicit_and_never_infers_successor_entitlement(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        events = read_rows(DATA / "company-history-events.csv")
        self.assertIn("function lifecycleContinuity(e)", page)
        self.assertIn("Same issuer + same ISIN", page)
        self.assertIn("Same issuer; different ISIN", page)
        self.assertIn("Different CIN — successor/new issuer candidate", page)
        self.assertIn("Unresolved — CIN/ISIN evidence incomplete", page)
        self.assertIn("lifecycleContinuity(e)", page)
        self.assertIn("legal mapping required", page)
        self.assertIn("does not by itself prove that an old holder received successor shares", page)
        for row in events:
            if row.get("event_type", "").lower().find("relist") >= 0:
                self.assertTrue("cin_before" in row and "cin_after" in row)
                self.assertTrue("isin_before" in row and "isin_after" in row)

    def test_lifecycle_filter_separates_listing_suspension_delisting_and_relisting(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('id="lifecycleType"', page)
        self.assertIn('option value="listing"', page)
        self.assertIn('option value="suspension"', page)
        self.assertIn('option value="delisting"', page)
        self.assertIn('option value="relisting"', page)
        self.assertIn('option value="restoration"', page)
        self.assertIn("function lifecycleCategory(type)", page)
        self.assertIn("if(/relist|re admission|readmission/.test(t))return 'relisting'", page)
        self.assertIn("if(/delist/.test(t))return 'delisting'", page)
        self.assertIn("lifecycleCategory(e.event_type)===typeFilter", page)
        self.assertIn("relisting / re-admission records", page)

    def test_normalized_lifecycle_feed_is_separate_and_rendered(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        self.assertEqual(feed["dataset_status"], "partial_primary_evidence")
        self.assertEqual(feed["coverage"]["normalized_event_records"], 26)
        self.assertEqual(feed["coverage"]["normalized_issuers"], 8)
        self.assertEqual(len(feed["events"]), 26)
        ids = [event["event_id"] for event in feed["events"]]
        self.assertEqual(len(ids), len(set(ids)))
        for event in feed["events"]:
            self.assertIn(event["evidence_status"], {"verified_primary", "partial_primary", "conflicting"})
            self.assertTrue(event["source"]["url"].startswith("https://"))
            self.assertTrue(event["source"]["retrieved_on"])
            self.assertTrue(event["interpretation_limits"])
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('id="normalizedLifecycle"', page)
        self.assertIn("exchange-lifecycle-events.json", page)
        self.assertIn("No normalized lifecycle events have passed the evidence gate yet", page)
        self.assertIn("Legacy history remains separate", page)

    def test_maa_leafin_cse_lifecycle_records_preserve_unknowns(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        rows = [event for event in feed["events"] if event["issuer_id"] == "VFS-0039"]
        self.assertEqual(len(rows), 3)
        listing = next(event for event in rows if event["event_type"] == "listing_admission")
        self.assertEqual(listing["event_date"], "1996-05-06")
        notice = next(event for event in rows if event["event_type"] == "delisting_proposed")
        self.assertEqual(notice["announcement_date"], "2023-03-23")
        self.assertIsNone(notice["event_date"])
        self.assertIn("does not state an individual operative effective date", notice["reason"])
        self.assertEqual(notice["order_or_notice_reference"], "CSE/LD/15801/2023; notice serial 103; scrip 23476")
        status = next(event for event in rows if event["event_type"] == "post_delisting_status")
        self.assertIsNone(status["event_date"])
        self.assertIn("De-listed", status["reason"])
        for event in rows[1:]:
            self.assertEqual(event["security_continuity"], "issuer_only")
            self.assertEqual(event["conversion_evidence_status"], "unresolved")
            self.assertIsNone(event["isin_before"])
            self.assertIsNone(event["isin_after"])

    def test_normalized_lifecycle_ui_exposes_full_event_evidence_fields(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        for field in ("announcement_date", "event_date", "symbol_before", "symbol_after", "isin_before", "isin_after", "order_or_notice_reference", "reason"):
            self.assertIn("event." + field, page)
        for heading in ("Announcement / event date", "Symbol / ISIN transition", "Order / notice reference and reason"):
            self.assertIn(heading, page)
        self.assertIn("td.colSpan=9;td.textContent='No normalized lifecycle events have passed the evidence gate yet.", page)
        self.assertIn("conversion_evidence_status", page)

    def test_cilson_cse_listing_date_conflict_and_suspension_are_not_resolved_by_guess(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        rows = [event for event in feed["events"] if event["issuer_id"] == "VFS-0014"]
        self.assertEqual(len(rows), 5)
        listings = [event for event in rows if event["event_type"] == "listing_admission"]
        self.assertEqual({event["event_date"] for event in listings}, {"1995-08-03", "1995-08-05"})
        self.assertTrue(all(event["evidence_status"] == "conflicting" for event in listings))
        suspension = next(event for event in rows if event["event_type"] == "trading_suspension")
        self.assertIsNone(suspension["event_date"])
        self.assertEqual(suspension["evidence_status"], "partial_primary")
        notice = next(event for event in rows if event["event_type"] == "delisting_proposed")
        self.assertEqual(notice["announcement_date"], "2023-03-23")
        self.assertIsNone(notice["event_date"])
        status = next(event for event in rows if event["event_type"] == "post_delisting_status")
        self.assertIn("De-listed", status["reason"])
        self.assertIsNone(status["event_date"])

    def test_aircommand_dse_suspension_is_separate_from_cse_lifecycle(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        rows = [event for event in feed["events"] if event["issuer_id"] == "VFS-0074"]
        self.assertEqual(len(rows), 4)
        cse_listing = next(event for event in rows if event["event_type"] == "listing_admission")
        self.assertEqual((cse_listing["exchange"], cse_listing["security_id"], cse_listing["event_date"]), ("CSE", "CSE-011086", "1993-08-13"))
        dse_suspension = next(event for event in rows if event["event_type"] == "trading_suspension")
        self.assertEqual((dse_suspension["exchange"], dse_suspension["security_id"], dse_suspension["event_date"]), ("DSE", "DSE-06406", "2002-03-04"))
        self.assertEqual(dse_suspension["security_continuity"], "unresolved")
        self.assertEqual(dse_suspension["conversion_evidence_status"], "unresolved")
        self.assertNotEqual(dse_suspension["security_id"], cse_listing["security_id"])
        notice = next(event for event in rows if event["event_type"] == "delisting_proposed")
        self.assertEqual(notice["announcement_date"], "2023-03-23")
        self.assertIsNone(notice["event_date"])
        status = next(event for event in rows if event["event_type"] == "post_delisting_status")
        self.assertIn("De-listed", status["reason"])
        self.assertIsNone(status["event_date"])
        schema = json.loads((DATA / "exchange-lifecycle-event.schema.json").read_text(encoding="utf-8"))
        self.assertIn("DSE", schema["properties"]["exchange"]["enum"])

    def test_abner_and_alexcon_cse_records_keep_notice_dates_distinct_from_effective_dates(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        for issuer_id, scrip, listing_date, serial in (("VFS-0073", "11160", "1987-05-02", "3"), ("VFS-0075", "11186", "1991-12-27", "5")):
            rows = [event for event in feed["events"] if event["issuer_id"] == issuer_id]
            self.assertEqual(len(rows), 3)
            listing = next(event for event in rows if event["event_type"] == "listing_admission")
            self.assertEqual(listing["event_date"], listing_date)
            notice = next(event for event in rows if event["event_type"] == "delisting_proposed")
            self.assertEqual(notice["announcement_date"], "2023-03-23")
            self.assertIsNone(notice["event_date"])
            self.assertIn(f"notice serial {serial}; scrip {scrip}", notice["order_or_notice_reference"])
            status = next(event for event in rows if event["event_type"] == "post_delisting_status")
            self.assertIsNone(status["event_date"])
            self.assertIn("De-listed", status["reason"])
            for event in rows:
                self.assertEqual(event["security_continuity"], "issuer_only")
                self.assertIsNone(event["isin_before"])
                self.assertIsNone(event["isin_after"])

    def test_asha_agro_cse_history_keeps_suspension_snapshot_separate_from_delisting(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        rows = [event for event in feed["events"] if event["issuer_id"] == "VFS-0080"]
        self.assertEqual(len(rows), 4)
        listing = next(event for event in rows if event["event_type"] == "listing_admission")
        self.assertEqual(listing["event_date"], "1993-09-28")
        suspension = next(event for event in rows if event["event_type"] == "trading_suspension")
        self.assertIsNone(suspension["event_date"])
        self.assertEqual(suspension["evidence_status"], "partial_primary")
        self.assertIn("does not state the suspension effective date", suspension["reason"])
        notice = next(event for event in rows if event["event_type"] == "delisting_proposed")
        self.assertEqual(notice["announcement_date"], "2023-03-23")
        self.assertIsNone(notice["event_date"])
        self.assertEqual(notice["order_or_notice_reference"], "CSE/LD/15801/2023; notice serial 10; scrip 11107")
        status = next(event for event in rows if event["event_type"] == "post_delisting_status")
        self.assertIn("De-listed", status["reason"])
        for event in rows:
            self.assertEqual(event["security_continuity"], "issuer_only")
            self.assertIsNone(event["isin_before"])
            self.assertIsNone(event["isin_after"])
            if event["event_type"] != "listing_admission":
                self.assertEqual(event["conversion_evidence_status"], "unresolved")

    def test_alias_register_is_source_backed_and_cautious(self):
        rows = read_rows(DATA / "issuer-alias-evidence-register.csv")
        self.assertTrue(rows)
        ids = [r.get("alias_id", "") for r in rows]
        self.assertEqual(len(ids), len(set(ids)), "alias IDs must be unique")
        for row in rows:
            if not row.get("varta_id"):
                self.assertIn("No VARTA cohort mapping is asserted", row.get("what_it_does_not_prove", ""), row)
            self.assertTrue((row.get("source_url") or "").startswith("https://"), row)
            self.assertTrue((row.get("what_this_supports") or "").strip(), row)
            self.assertTrue((row.get("what_it_does_not_prove") or "").strip(), row)
            self.assertTrue((row.get("next_check") or "").strip(), row)
            status = (row.get("evidence_status") or "").strip()
            self.assertTrue(status, row)
            self.assertTrue(
                status.startswith(("Supported —", "Provisional —", "Conflicting —", "Pending —")),
                row,
            )

    def test_security_history_records_have_traceable_sources_and_limits(self):
        rows = read_rows(DATA / "issuer-security-history.csv")
        self.assertTrue(rows)
        ids = [r.get("record_id", "") for r in rows]
        self.assertEqual(len(ids), len(set(ids)), "security-history record IDs must be unique")
        for row in rows:
            if not row.get("varta_id"):
                self.assertIn("No VARTA cohort mapping is asserted", row.get("what_it_does_not_prove", ""), row)
            self.assertTrue((row.get("source_url") or "").startswith("https://"), row)
            self.assertTrue((row.get("what_this_supports") or "").strip(), row)
            self.assertTrue((row.get("what_it_does_not_prove") or "").strip(), row)
            self.assertTrue((row.get("next_check") or "").strip(), row)

    def test_security_history_register_excludes_personal_data_columns(self):
        rows = read_rows(DATA / "issuer-security-history.csv")
        headers = {normalized_header(k) for k in rows[0]}
        self.assertFalse(headers & FORBIDDEN_COLUMNS)

    def test_history_register_has_no_personal_data_columns(self):
        rows = read_rows(DATA / "company-history-events.csv")
        headers = {normalized_header(k) for k in rows[0]}
        self.assertFalse(headers & FORBIDDEN_COLUMNS)

    def test_calculator_requires_https_sources_for_add_and_apply(self):
        page = (ROOT / "corporate-action-calculator.html").read_text(encoding="utf-8")
        self.assertIn("u.protocol!=='https:'", page)
        self.assertIn("sourceOK=u.protocol==='https:'", page)
        self.assertIn("reviewer verified primary source", page.lower())
        self.assertIn("pending or conflicting events are excluded", page.lower())

    def test_scanner_requires_human_review_and_discloses_no_ai_model(self):
        page = (ROOT / "certificate-decoder.html").read_text(encoding="utf-8")
        self.assertIn('id="humanReview"', page)
        self.assertIn("if(!document.getElementById('humanReview').checked)", page)
        self.assertIn("No remote AI model is connected", page)
        self.assertIn('id="searchBtn" type="button" disabled', page)
        self.assertIn("issuerDataLoaded=true", page)
        self.assertIn("search is disabled to avoid a false", page)

    def test_scanner_has_session_reset_and_stale_ocr_guard(self):
        page = (ROOT / "certificate-decoder.html").read_text(encoding="utf-8")
        self.assertIn('id="resetBtn"', page)
        self.assertIn("ocrRunId++", page)
        self.assertIn("if(runId!==ocrRunId)return", page)
        self.assertIn("Tesseract.createWorker('eng',1", page)
        self.assertIn("worker.recognize(selectedFile)", page)
        self.assertIn("worker.terminate()", page)
        self.assertIn("stopActiveOcr()", page)
        self.assertIn("window.addEventListener('pagehide'", page)
        self.assertIn("file.value=''", page)
        self.assertIn("ocrText.value=''", page)

    def test_browser_suite_exercises_active_ocr_reset_with_real_worker(self):
        browser_suite = (ROOT / "tools" / "check_mobile_pages.py").read_text(encoding="utf-8")
        self.assertIn("originalCreateWorker", browser_suite)
        self.assertIn("worker.recognize = ", browser_suite)
        self.assertIn("worker.terminate = ", browser_suite)
        self.assertIn("window.__ocrAudit.resetClicked = true", browser_suite)
        self.assertIn("terminateSettled", browser_suite)
        self.assertIn("staleWriteCount", browser_suite)
        self.assertIn('for field in ["#ocrText", "#issuer", "#year", "#face", "#qty", "#security", "#calcQty", "#price", "#priceDate", "#isinCheck"]', browser_suite)

    def test_problem_solver_links_alias_search_to_company_history_tracker(self):
        page = (ROOT / "old-shares-problem-solver.html").read_text(encoding="utf-8")
        self.assertIn("company-identity-aliases.csv", page)
        self.assertIn("alias_or_variant", page)
        self.assertIn("canonical_issuer_label", page)
        self.assertIn("company-history-tracker.html?issuer=", page)
        self.assertIn("Open complete linked company history", page)
        self.assertIn("issuer-security-history.csv", page)
        self.assertIn("company-history-events.csv", page)
        self.assertIn("No automatic identity merge", page)

    def test_issuer_iepf_evidence_csv_has_consistent_row_width_and_unique_record_ids(self):
        rows = read_rows(DATA / "issuer-iepfevidence-register.csv")
        self.assertEqual(len(rows), 18)
        self.assertTrue(rows)
        ids = [r.get("record_id", "") for r in rows]
        self.assertTrue(all(ids))
        self.assertEqual(len(ids), len(set(ids)))
        with (DATA / "issuer-iepfevidence-register.csv").open(encoding="utf-8-sig", newline="") as handle:
            parsed = list(csv.reader(handle))
        width = len(parsed[0])
        self.assertTrue(all(len(row) == width for row in parsed[1:]))

    def test_cse_217_notice_index_has_217_unique_serials_and_codes(self):
        rows = read_rows(DATA / "cse-2023-rule21b-delist.csv")
        self.assertEqual(len(rows), 217)
        self.assertEqual({r["notice_date"] for r in rows}, {"2023-03-23"})
        self.assertEqual({r["notice_reference"] for r in rows}, {"CSE/LD/15801/2023"})
        self.assertEqual(len({r["serial_number"] for r in rows}), 217)
        self.assertEqual(len({r["cse_scrip_code"] for r in rows}), 217)
        for row in rows:
            self.assertTrue(row["historical_company_name"])
            self.assertTrue(row["source_url"].startswith("https://www.cse-india.com/"))
            self.assertIn("does not", row["what_this_record_does_not_prove"].lower())

    def test_cse_issuer_research_queue_preserves_notice_only_evidence(self):
        rows = read_rows(DATA / "cse-217-issuer-research-queue.csv")
        self.assertEqual(len(rows), 217)
        ids = [r.get("cse_research_id", "") for r in rows]
        self.assertTrue(all(ids))
        self.assertEqual(len(ids), len(set(ids)))
        for row in rows:
            self.assertTrue(row.get("cse_scrip_code"))
            self.assertTrue(row.get("historical_company_name"))
            self.assertTrue(row.get("notice_source_url", "").startswith("https://www.cse-india.com/"))
            lineage_status = row.get("issuer_lineage_status", "")
            self.assertTrue(
                "Pending" in lineage_status or "Partially verified" in lineage_status,
                f"Unexpected lineage status for {row.get('cse_research_id')}: {lineage_status}",
            )
            if "Partially verified" in lineage_status:
                self.assertIn("unresolved", lineage_status.lower())
            self.assertFalse(row.get("candidate_CIN"))
            self.assertFalse(row.get("ISIN"))
            self.assertIn("does not establish", row.get("conflict_or_gap", "").lower() + " " + row.get("next_research_step", "").lower())

    def test_mobile_browser_suite_exercises_cse_name_code_empty_and_clear_states(self):
        suite = (ROOT / "tools" / "check_mobile_pages.py").read_text(encoding="utf-8")
        self.assertIn("#cseQuery", suite)
        self.assertIn("XEDD TELECOM", suite)
        self.assertIn('"34001"', suite)
        self.assertIn("No match in the 217-entry", suite)
        self.assertIn("#cseClear", suite)

    def test_company_history_links_cse_lineage_queue(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn("cse-217-issuer-research-queue.csv", page)

    def test_cse_search_module_uses_text_nodes_and_checks_217_rows(self):
        module = (ROOT / "js" / "cse-217-search.js").read_text(encoding="utf-8")
        self.assertIn("data/forgotten-shareholders/cse-2023-rule21b-delist.csv", module)
        self.assertIn("records.length!==217", module)
        self.assertIn("textContent", module)
        self.assertNotIn("innerHTML", module)
        self.assertIn("data-load failure", module)

    def test_company_history_tracker_exposes_cse_217_search(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('id="cse217Search"', page)
        self.assertIn('id="cseQuery"', page)
        self.assertIn('js/cse-217-search.js', page)
        self.assertIn("not proof of current legal status", page)

    def test_national_mca_search_uses_official_ogd_api_without_persisting_key(self):
        client = (ROOT / "js" / "mca-company-master.js").read_text(encoding="utf-8")
        self.assertIn("4dbe5667-7b6b-41d7-82af-211562424d9a", client)
        self.assertIn("https://api.data.gov.in/resource/", client)
        self.assertIn("filters[CIN]", client)
        self.assertIn("filters[CompanyName]", client)
        self.assertNotIn("localStorage", client)
        self.assertNotIn("sessionStorage", client)
        self.assertNotIn("sendBeacon", client)

    def test_company_history_tracker_exposes_national_mca_search(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('id="nationalMcaSearch"', page)
        self.assertIn('id="ogdApiKey"', page)
        self.assertIn('id="ogdCompanyName"', page)
        self.assertIn('id="ogdCin"', page)
        self.assertIn("VartaMcaMaster.search", page)
        self.assertIn("No exact match in this MCA snapshot", page)
        self.assertIn("An API failure is not a", page)

    def test_company_history_tracker_renders_security_rows_after_csv_load_and_deep_link(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn("function renderSecurities()", page)
        self.assertIn("render();renderSecurities();", page)
        self.assertIn("q.dispatchEvent(new Event('input'))", page)

    def test_problem_solver_offers_national_mca_identity_check(self):
        page = (ROOT / "old-shares-problem-solver.html").read_text(encoding="utf-8")
        self.assertIn('id="ogdApiKey"', page)
        self.assertIn("showNationalMcaEvidence", page)
        self.assertIn("VartaMcaMaster.search", page)
        self.assertIn("company-history-tracker.html?company=", page)
        self.assertIn("This is not a no-match result", page)

    def test_claim_roadmap_uses_official_iepF5_sequence_and_privacy_boundary(self):
        page = (ROOT / "recovery-pathway.html").read_text(encoding="utf-8")
        self.assertIn("IEPF-5 official claim sequence", page)
        self.assertIn("proof of dispatch", page.lower())
        self.assertIn("Pending for E-Verification Report", page)
        self.assertIn("Never upload them to VARTA", page)

    def test_mirrored_event_documents_are_not_marked_verified(self):
        rows = read_rows(DATA / "company-history-events.csv")
        for row in rows:
            evidence = (row.get("evidence_class") or "").lower()
            if "third-party mirror" in evidence or "hosted by a third-party mirror" in evidence:
                self.assertNotEqual((row.get("verification_status") or "").lower(), "verified", row)

    def test_verified_event_rows_are_not_unlabelled_secondary_leads(self):
        rows = read_rows(DATA / "company-history-events.csv")
        for row in rows:
            if (row.get("verification_status") or "").strip().lower() == "verified":
                evidence = (row.get("evidence_class") or "").lower()
                self.assertNotIn("secondary source", evidence, row)
                self.assertNotIn("provisional", evidence, row)


    def test_delisting_evidence_register_has_unique_ids_and_source_backed_limits(self):
        path = DATA / "delisting-evidence-register.csv"
        rows = read_rows(path)
        self.assertTrue(rows)
        ids = [r.get("event_id", "") for r in rows]
        self.assertTrue(all(ids))
        self.assertEqual(len(ids), len(set(ids)), "delisting event IDs must be unique")
        headers = {normalized_header(k) for k in rows[0]}
        self.assertFalse(headers & FORBIDDEN_COLUMNS)
        for row in rows:
            self.assertTrue((row.get("source_url") or "").startswith("https://"), row)
            self.assertTrue((row.get("what_is_known") or "").strip(), row)
            self.assertTrue((row.get("what_remains_unverified") or "").strip(), row)
            self.assertTrue((row.get("evidence_status") or "").strip(), row)

    def test_four_new_nse_delistings_have_operative_dates_and_identity_limits(self):
        rows = read_rows(DATA / "delisting-evidence-register.csv")
        expected = {
            "PODDAR HOUSING AND DEVELOPMENT LIMITED": ("2026-10-16", "PODDARHOUS"),
            "VARANIUM CLOUD LIMITED": ("2026-04-22", "CLOUD"),
            "PENTA GOLD LIMITED": ("2025-07-25", "PENTAGOLD"),
            "S.S. INFRASTRUCTURE DEVELOPMENT CONSULTANTS LIMITED": ("2025-07-25", "SSINFRA"),
            "JINDAL COTEX LIMITED": ("2024-11-11", "JINDCOT"),
            "SONI SOYA PRODUCTS LIMITED": ("2024-07-05", "SONISOYA"),
        }
        found = {r["issuer_name"]: r for r in rows if r.get("issuer_name") in expected}
        self.assertEqual(set(found), set(expected))
        for issuer, (effective_date, symbol) in expected.items():
            row = found[issuer]
            self.assertEqual(row["reported_effective_date"], effective_date)
            self.assertIn(symbol, row["what_is_known"])
            self.assertIn("not", row["what_remains_unverified"].lower())

    def test_public_forgotten_shareholders_page_links_exchange_evidence_with_caveat(self):
        page = (ROOT / "forgotten-shareholders.html").read_text(encoding="utf-8")
        self.assertIn('id="exchange-evidence"', page)
        self.assertIn("delisting-evidence-register.csv", page)
        self.assertIn("nse-delisting-committee-order-index.csv", page)
        self.assertIn("Published fair value is an exchange/valuer exit valuation", page)
        self.assertIn("does not prove a particular holder", page)


    def test_bse_delisting_batches_and_status_reversals_have_expected_counts(self):
        rows = read_rows(DATA / "delisting-evidence-register.csv")
        self.assertEqual(len(rows), 155)
        bse_2017 = [r for r in rows if "20170821-27" in (r.get("source_title") or "")]
        bse_2023 = [r for r in rows if "20231121-33" in (r.get("source_title") or "")]
        rescissions = [r for r in rows if "Prior delisting rescinded" in (r.get("event_type") or "")]
        self.assertEqual(len(bse_2017), 55)
        self.assertEqual(len(bse_2023), 73)
        self.assertEqual(len(rescissions), 5)
        for row in bse_2017 + bse_2023 + rescissions:
            self.assertEqual(row.get("exchange"), "BSE")
            self.assertTrue((row.get("source_url") or "").startswith("https://"))
            self.assertTrue(row.get("what_is_known"))
            self.assertTrue(row.get("what_remains_unverified"))
        naisargik = [r for r in bse_2023 if r.get("issuer_name", "").startswith("NAISARGIK")]
        self.assertEqual(len(naisargik), 1, "Naisargik 2023 notice event must not be duplicated")


    def test_exchange_event_search_loads_155_notice_records_safely(self):
        page = (ROOT / "exchange-event-search.html").read_text(encoding="utf-8")
        self.assertIn("delisting-evidence-register.csv", page)
        self.assertIn("records.length!==155", page)
        self.assertIn("textContent", page)
        self.assertNotIn("innerHTML", page)
        self.assertIn('id="eventQuery"', page)
        self.assertIn('id="exchangeFilter"', page)
        self.assertIn("Data-load failure", page)
        main_page = (ROOT / "forgotten-shareholders.html").read_text(encoding="utf-8")
        self.assertIn("exchange-event-search.html", main_page)


    def test_naisargik_bse_event_is_primary_verified_without_inventing_isin(self):
        events = read_rows(DATA / "company-history-events.csv")
        event = next(r for r in events if r.get("event_id") == "EVT-0008")
        self.assertEqual(event["verification_status"], "Verified")
        self.assertEqual(event["effective_date"], "2023-11-23")
        self.assertEqual(event["source_authority"], "BSE Limited")
        self.assertEqual(event["source_url"], "https://www.bseindia.com/markets/MarketInfo/DispNewNoticesCirculars?page=20231121-33")
        self.assertFalse(event.get("isin_before"))
        self.assertFalse(event.get("isin_after"))
        security = read_rows(DATA / "issuer-security-history.csv")
        record = next(r for r in security if r.get("record_id") == "SEC-0013")
        self.assertEqual(record["identifier_type"], "BSE scrip code")
        self.assertEqual(record["identifier_value"], "531365")
        self.assertIn("ISIN remains unresolved", record["record_status"])
        profile = (ROOT / "forgotten-shareholders" / "naisargik-agritech-india.html").read_text(encoding="utf-8")
        self.assertIn("Primary BSE notice 20231121-33", profile)
        self.assertIn("ISIN conflict", profile)


    def test_entitlement_reconstruction_models_rights_issue_lifecycle(self):
        page = (ROOT / "investor-entitlement-checker.html").read_text(encoding="utf-8")
        self.assertIn('value="rights"', page)
        self.assertIn('id="rightsOutcome"', page)
        self.assertIn('value="subscribed-allotted"', page)
        self.assertIn('value="renounced"', page)
        self.assertIn('value="lapsed"', page)
        self.assertIn("Rights entitlement is not automatically an allotted share", page)
        self.assertIn("e.rightsOutcome==='subscribed-allotted'", page)
        self.assertIn("rightsEntitlement", page)
        self.assertIn("rightsAdded", page)

    def test_entitlement_reconstruction_separates_dividend_states_and_dates(self):
        page = (ROOT / "investor-entitlement-checker.html").read_text(encoding="utf-8")
        self.assertIn('id="divDeclarationDate"', page)
        self.assertIn('value="unclaimed"', page)
        self.assertIn("unclaimedTotal", page)
        self.assertIn("Transferred to IEPF", page)
        self.assertIn("eligible shares on that date", page.lower())

    def test_entitlement_reconstruction_routes_to_relevant_authorities(self):
        page = (ROOT / "investor-entitlement-checker.html").read_text(encoding="utf-8")
        for term in [
            "Issuer company / Investor Relations / appointed RTA",
            "Depository Participant (DP)",
            "MCA / IEPF Authority",
            "MCA / ROC and NCLT",
            "SEBI SCORES — conditional escalation only",
            "RBI UDGAM — separate bank-deposit issue only",
            "RBI is not the authority for listed-company shares",
            "routeRoadmap",
        ]:
            self.assertIn(term, page)

    def test_unresolved_corporate_action_blocks_later_chain_calculations(self):
        page = (ROOT / "investor-entitlement-checker.html").read_text(encoding="utf-8")
        self.assertIn("blocked=true", page)
        self.assertIn("Partial — stops at", page)
        self.assertIn("calculated_through", page)
        self.assertIn("chain_blocked", page)


    def test_corporate_action_calculator_distinguishes_rights_entitlement_from_allotment(self):
        page = (ROOT / "corporate-action-calculator.html").read_text(encoding="utf-8")
        self.assertIn('id="rightsOutcomeCalc"', page)
        self.assertIn('value="subscribed-allotted"', page)
        self.assertIn("rightsEntitlement", page)
        self.assertIn("rightsAdded", page)
        self.assertIn("rightsUnresolved", page)
        self.assertIn("rights_outcome", page)
        self.assertIn("rights shares added only on evidenced allotment", page)


    def test_main_forgotten_shareholders_page_links_complete_wealth_history_journey(self):
        page = (ROOT / "forgotten-shareholders.html").read_text(encoding="utf-8")
        self.assertIn("Shareholder Wealth History", page)
        self.assertIn("investor-entitlement-checker.html", page)
        self.assertIn("corporate-action-history.csv", page)
        self.assertIn("issuer-dividend-disclosures.csv", page)
        self.assertIn("company-name-successor-events.csv", page)
        self.assertIn("not a nationwide personal-investor search", page.lower())


    def test_entitlement_checker_searches_public_issuer_event_and_dividend_registers(self):
        page = (ROOT / "investor-entitlement-checker.html").read_text(encoding="utf-8")
        for term in [
            "corporate-action-history.csv",
            "issuer-dividend-disclosures.csv",
            "company-name-successor-events.csv",
            "function parseCsv",
            "function searchPublicEvidence",
            "No match in the current public starter registers",
            "This is not proof",
        ]:
            self.assertIn(term, page)


    def test_exchange_status_reversal_is_not_misclassified_as_suspension_or_relisting(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('option value="status-reversal"', page)
        self.assertIn("if(/status reversal|status changed from delisted|delisted to suspended/.test(t))return 'status-reversal'", page)
        self.assertLess(page.index("return 'status-reversal'"), page.index("return 'delisting'"))
        self.assertLess(page.index("return 'status-reversal'"), page.index("return 'suspension'"))
        self.assertIn("does not establish that trading resumed", page.lower())


    def test_exchange_lifecycle_history_displays_source_provenance_fields(self):
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn("Authority not captured", page)
        self.assertIn("Source title not captured", page)
        self.assertIn("e.source_page_or_clause", page)
        self.assertIn("Open source", page)
        self.assertIn('colspan="7">Loading exchange lifecycle evidence', page)



    def test_mca_framework_access_classification_is_not_treated_as_downloadable_api(self):
        runbook = (DATA / "national-issuer-import-runbook.md").read_text(encoding="utf-8")
        self.assertIn("CAT-1 is an access classification", runbook)
        self.assertIn("does not itself establish", runbook)
        self.assertIn("Importer implementation gate", runbook)
        self.assertIn("Shareholding & Members", runbook)
        self.assertIn("Exclude investor/allottee-level data", runbook)
        self.assertIn("03-Nov-2023", runbook)


    def test_mca_cdm_company_master_catalogue_volume_is_not_an_imported_row_count(self):
        runbook = (DATA / "national-issuer-import-runbook.md").read_text(encoding="utf-8")
        self.assertIn("Company Master Dataset** (row 18)", runbook)
        self.assertIn("5,825,126 records", runbook)
        self.assertIn("not an export retrieved by VARTA", runbook)
        self.assertIn("Do not automate around, solve, outsource or bypass the CAPTCHA", runbook)
        self.assertIn("SHA-256", runbook)


    def test_mca_sync_run_fails_after_recording_preflight_or_import_failure(self):
        workflow = (ROOT / ".github" / "workflows" / "ogd-company-master-sync.yml").read_text(encoding="utf-8")
        manifest_step = workflow.index("name: Commit OGD checkpoint with race-safe row reconciliation")
        failure_step = workflow.index("name: Fail the run when the sync did not complete")
        self.assertGreater(failure_step, manifest_step)
        self.assertIn("steps.preflight.outcome != 'success'", workflow)
        self.assertIn("steps.import.outcome != 'success'", workflow)
        self.assertIn("Candidate and status checkpoints were committed where available", workflow)
        self.assertIn("failure_stage", workflow)

    def test_mca_sync_shell_blocks_are_closed_and_failure_gate_is_last(self):
        workflow = (ROOT / ".github" / "workflows" / "ogd-company-master-sync.yml").read_text(encoding="utf-8")
        candidate = workflow.split("name: Detect candidate checkpoint changes", 1)[1].split("name: Record source vintage", 1)[0]
        self.assertIn("git diff --quiet -- data/forgotten-shareholders/ogd-company-master-candidates.csv", candidate)
        commit = workflow.split("name: Commit OGD checkpoint with race-safe row reconciliation", 1)[1].split("name: Fail the run", 1)[0]
        self.assertIn('git add "$candidate" "$status"', commit)
        self.assertIn("git fetch origin main", commit)
        self.assertIn("base_groups, new_groups", commit)
        self.assertIn("git push origin HEAD:main", commit)
        self.assertNotIn("exit 1\n          fi", workflow)
        self.assertGreater(workflow.index("name: Fail the run when the sync did not complete"),
                           workflow.index("name: Commit OGD checkpoint with race-safe row reconciliation"))
        self.assertTrue(workflow.rstrip().endswith("exit 1"))


    def test_iepf_cat3_framework_records_are_not_ingested_and_public_checks_remain_evidence_gated(self):
        runbook = (DATA / "national-issuer-import-runbook.md").read_text(encoding="utf-8")
        self.assertIn("Corporate Entity and Compliance Master (IEPF-2)", runbook)
        self.assertIn("Share Transaction Details (IEPF-4)", runbook)
        self.assertIn("Restricted Access (CAT-3)", runbook)
        self.assertIn("Neither raw CAT-3 dataset is an authorised VARTA ingestion source", runbook)
        self.assertIn("restricted/inaccessible", runbook)
        self.assertIn("not “not filed”", runbook)
        self.assertIn("70 IEPF-2 plus 70 IEPF-4", runbook)


    def test_exchange_lifecycle_schema_separates_relisting_and_successor_admission(self):
        import json
        schema = json.loads((DATA / "exchange-lifecycle-event.schema.json").read_text(encoding="utf-8"))
        self.assertIn("trading_suspension", schema["properties"]["event_type"]["enum"])
        self.assertIn("delisting_effective", schema["properties"]["event_type"]["enum"])
        self.assertIn("delisting_rescinded", schema["properties"]["event_type"]["enum"])
        self.assertIn("relisting_same_security", schema["properties"]["event_type"]["enum"])
        self.assertIn("successor_security_admission", schema["properties"]["event_type"]["enum"])
        self.assertIn("security_continuity", schema["required"])
        self.assertIn("conversion_evidence_status", schema["required"])
        same = next(x for x in schema["allOf"] if x["if"]["properties"]["event_type"]["const"] == "relisting_same_security")
        successor = next(x for x in schema["allOf"] if x["if"]["properties"]["event_type"]["const"] == "successor_security_admission")
        self.assertEqual(same["then"]["properties"]["security_continuity"]["const"], "same_security")
        self.assertEqual(successor["then"]["properties"]["security_continuity"]["const"], "successor_security")
        self.assertIn("interpretation_limits", schema["required"])
        self.assertIn("source", schema["required"])

    def test_acc_birla_infosys_historical_name_events_are_source_backed(self):
        aliases = read_rows(DATA / "issuer-alias-evidence-register.csv")
        events = read_rows(DATA / "company-name-successor-events.csv")
        self.assertEqual(len(aliases), 14)
        self.assertEqual(len(events), 14)
        alias_ids = {row["alias_id"] for row in aliases}
        self.assertTrue({f"ALIAS-{n:04d}" for n in range(7, 14)}.issubset(alias_ids))
        event_ids = {row["event_id"] for row in events}
        self.assertTrue({f"NAME-{n:04d}" for n in range(4, 11)}.issubset(event_ids))
        required_aliases = {
            ("VFS-0134", "THE ASSOCIATED CEMENT COMPANIES LIMITED"),
            ("VFS-0135", "THE BIRLA JUTE MANUFACTURING COMPANY LIMITED"),
            ("VFS-0135", "BIRLA JUTE & INDUSTRIES LIMITED"),
            ("VFS-0135", "BIRLA CORP LIMITED"),
            ("VFS-0136", "INFOSYS TECHNOLOGIES LIMITED"),
            ("VFS-0136", "INFOSYS TECHNOLOGIES PRIVATE LIMITED"),
            ("VFS-0136", "INFOSYS CONSULTANTS PRIVATE LIMITED"),
        }
        self.assertTrue(required_aliases.issubset({(row["varta_id"], row["alias_or_related_name"]) for row in aliases}))
        for row in aliases:
            if row["alias_id"] in {f"ALIAS-{n:04d}" for n in range(7, 14)}:
                self.assertTrue(row["source_url"].startswith("https://"))
                self.assertIn("Supported", row["evidence_status"])
                self.assertIn("ISIN", row["what_it_does_not_prove"])
        self.assertTrue(all(row["CIN"] for row in events if row["event_id"] in {f"NAME-{n:04d}" for n in range(4, 11)}))
        self.assertTrue(all(row["source_url"].startswith("https://") for row in events if row["event_id"] in {f"NAME-{n:04d}" for n in range(4, 11)}))

    def test_iepf_public_disclosure_page_contains_new_issuer_sources_and_notices(self):
        rows = read_rows(DATA / "iepf-public-disclosures.csv")
        self.assertEqual(len(rows), 23)
        expected_ids = {f"VFS-{n:04d}" for n in range(125, 137)}
        self.assertTrue(expected_ids.issubset({row["varta_id"] for row in rows}))
        self.assertTrue(all(row["source_url"].startswith("https://") for row in rows))
        cohance = [row for row in rows if "Cohance Lifesciences Limited — Notice" in row["source_title"]]
        self.assertEqual(len(cohance), 1)
        self.assertIn("future transfer notice", cohance[0]["scope_note"].lower())
        ultra_notice = [row for row in rows if "Letter to Shareholders" in row["source_title"]]
        self.assertEqual(len(ultra_notice), 1)
        self.assertIn("not proof", ultra_notice[0]["scope_note"].lower())
        page = (ROOT / "iepf-filing-index.html").read_text(encoding="utf-8")
        self.assertIn("dated public issuer disclosure(s) shown.", page)
        self.assertIn("<h2>Public issuer disclosure history</h2>", page)
        self.assertNotIn("<h2>Public annual-report disclosure history</h2>", page)
        self.assertIn("annual report or shareholder notice", page)
        self.assertIn("unless the original filing record is captured", page)

    def test_iepf_index_counts_are_derived_from_live_csv_and_page_is_keyboard_accessible(self):
        page = (ROOT / "iepf-filing-index.html").read_text(encoding="utf-8")
        self.assertIn('class="skip-link" href="#main-content"', page)
        self.assertIn('id="main-content" tabindex="-1"', page)
        self.assertIn('aria-label="Primary navigation"', page)
        self.assertIn(".skip-link:focus-visible", page)
        self.assertIn("outline:3px solid #b45309", page)
        self.assertIn("@media(prefers-reduced-motion:reduce)", page)
        self.assertIn('role="status" aria-live="polite" aria-atomic="true"', page)
        self.assertIn('<caption class="sr-only">Issuer-level IEPF filing research workqueue</caption>', page)
        self.assertIn("<th>Issuer name in source register</th>", page)
        self.assertNotIn("Issuer name in SEBI notice", page)
        for element_id in ("issuerCount", "issuerRows", "verifiedForms", "issuerCountText", "issuerRowsText", "iepf2ChecksText"):
            self.assertIn(f'id="{element_id}"', page)
        self.assertIn("new Set(data.map(x=>x[0]).filter(Boolean))", page)
        self.assertIn("new Set(data.filter(x=>x[2]==='IEPF-2').map(x=>x[0]))", page)
        self.assertIn("data.length", page)
        self.assertNotIn("75 issuer entries", page)
        self.assertNotIn("150-row IEPF issuer filing workqueue", page)

    def test_iepf_guidance_explains_separate_company_claims_for_reorganisation(self):
        page = (ROOT / "iepf-filing-index.html").read_text(encoding="utf-8")
        self.assertIn("separate IEPF-5 claims are required for separate companies", page)
        self.assertIn("one SRN covers every predecessor and successor issuer", page)
        self.assertIn("a “Shares” claim type", page)
        self.assertIn("Confirm the correct company and current claim type", page)


    def test_sebi_delisting_lifecycle_controls_are_published_and_linked(self):
        controls = json.loads((DATA / "sebi-delisting-lifecycle-controls.json").read_text(encoding="utf-8"))
        self.assertEqual(controls["last_amended_on"], "2025-09-03")
        rules = {item["rule_id"]: item for item in controls["rules"]}
        self.assertIn("SEBI-DEL-2021-SCH-III-5", rules)
        self.assertIn("SEBI-DEL-2021-REG-33", rules)
        self.assertIn("SEBI-DEL-2021-REG-40", rules)
        self.assertIn("not be promoted to delisting_effective", rules["SEBI-DEL-2021-SCH-III-5"]["varta_control"])
        self.assertIn("Never infer conversion", rules["SEBI-DEL-2021-REG-40"]["varta_control"])
        page = (ROOT / "company-history-tracker.html").read_text(encoding="utf-8")
        self.assertIn('id="delistingRules"', page)
        self.assertIn("sebi-delisting-lifecycle-controls.json", page)


    def test_normalized_lifecycle_feed_matches_required_schema_contract(self):
        schema = json.loads((DATA / "exchange-lifecycle-event.schema.json").read_text(encoding="utf-8"))
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        properties = schema["properties"]
        required = set(schema["required"])
        event_types = set(properties["event_type"]["enum"])
        exchanges = set(properties["exchange"]["enum"])
        evidence_statuses = set(properties["evidence_status"]["enum"])
        continuity_values = set(properties["security_continuity"]["enum"])
        conversion_values = set(properties["conversion_evidence_status"]["enum"])
        ids = [event.get("event_id") for event in feed["events"]]
        self.assertEqual(len(ids), len(set(ids)), "Lifecycle event IDs must be unique")
        for event in feed["events"]:
            with self.subTest(event_id=event.get("event_id")):
                self.assertTrue(required <= set(event), "All schema-required fields must be present")
                self.assertFalse(set(event) - set(properties), "Unknown event fields must not enter the public feed")
                self.assertIn(event["event_type"], event_types)
                self.assertIn(event["exchange"], exchanges)
                self.assertIn(event["evidence_status"], evidence_statuses)
                self.assertIn(event["security_continuity"], continuity_values)
                self.assertIn(event["conversion_evidence_status"], conversion_values)
                self.assertRegex(event["event_id"], r"^XLE-[0-9]{4,}$")
                self.assertTrue(event["issuer_id"])
                self.assertTrue(event["interpretation_limits"])
                source = event["source"]
                self.assertTrue(source["authority"])
                self.assertTrue(source["title"])
                self.assertTrue(source["url"].startswith("https://"))
                self.assertRegex(source["retrieved_on"], r"^\d{4}-\d{2}-\d{2}$")
                for date_field in ("event_date", "announcement_date"):
                    value = event.get(date_field)
                    if value is not None:
                        self.assertRegex(value, r"^\d{4}-\d{2}-\d{2}$")
                for isin_field in ("isin_before", "isin_after"):
                    value = event.get(isin_field)
                    if value is not None:
                        self.assertRegex(value, r"^[A-Z]{2}[A-Z0-9]{9}[0-9]$")
                if event["event_type"] == "relisting_same_security":
                    self.assertEqual(event["security_continuity"], "same_security")
                    self.assertTrue(event.get("isin_before") and event.get("isin_after"))
                if event["event_type"] == "successor_security_admission":
                    self.assertEqual(event["security_continuity"], "successor_security")
                    self.assertTrue(event.get("successor_security_id"))
                if event["event_type"] == "delisting_proposed":
                    self.assertIsNone(event.get("event_date"), "Proposal date must not masquerade as effective delisting")
        self.assertEqual(feed["coverage"]["normalized_event_records"], len(feed["events"]))
        self.assertEqual(feed["coverage"]["normalized_issuers"], len({e["issuer_id"] for e in feed["events"]}))

    def test_claimant_guides_reflect_sebi_direct_credit_from_april_2026(self):
        circular = "https://www.sebi.gov.in/legal/circulars/jan-2026/ease-of-doing-investment-and-ease-of-doing-business-doing-away-with-requirement-of-issuance-of-letter-of-confirmation-loc-and-to-effect-direct-credit-of-securities-in-dematerialisation-account-o-_99421.html"
        for filename in ("iepf-5-guide-hindi.html", "iepf-5-guide-marwari.html"):
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn(circular, page)
            self.assertIn("Client Master List", page)
            self.assertIn("2 अप्रैल 2026", page) if filename.endswith("hindi.html") else self.assertIn("2 अप्रैल 2026", page)
            self.assertIn("IEPF-5", page)



    def test_mca_national_source_register_separates_catalogue_metadata_from_imported_rows(self):
        register = json.loads((DATA / "mca-national-issuer-source-register.json").read_text(encoding="utf-8"))
        self.assertEqual(register["retrieved_on"], "2026-12-18")
        self.assertIn("adds zero issuer rows", register["coverage_statement"])
        sources = {item["source_id"]: item for item in register["sources"]}
        self.assertEqual(sources["MCA-COMPANY-MASTER-OGD"]["underlying_data_cutoff"], "2023-11-03")
        self.assertEqual(sources["MCA-COMPANY-MASTER-OGD"]["catalogue_updated_on"], "2026-10-13")
        self.assertEqual(sources["MCA-COMPANY-LIFECYCLE-ARCHIVE"]["classification"],
                         "archive_listing_verified; file_contents_restricted_or_inaccessible_pending_direct_retrieval")
        archive_items = sources["MCA-COMPANY-LIFECYCLE-ARCHIVE"]["observed_archive_items"]
        self.assertTrue(archive_items)
        self.assertTrue(all(item["content_status"] == "not_retrieved" for item in archive_items))
        indicators = sources["MCA-CORPORATE-SECTOR-MONTHLY-INDICATORS"]["observed_indicators"]
        self.assertEqual(indicators["active_companies"], 2223344)
        self.assertIn("not a historical listed-company universe",
                      sources["MCA-CORPORATE-SECTOR-MONTHLY-INDICATORS"]["interpretation"])

    def test_jma_annual_report_iepf_transfer_is_recorded_as_aggregate_only(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        records = {row["record_id"]: row for row in rows}
        for record_id, period in (("DIV-0029", "FY2017-18 Final"), ("DIV-0030", "FY2018-19 Interim")):
            self.assertIn(record_id, records)
            row = records[record_id]
            self.assertEqual(row["issuer_name"], "JULLUNDUR MOTOR AGENCY (DELHI) LIMITED")
            self.assertEqual(row["dividend_year_or_period"], period)
            self.assertIn("transferred to IEPF during FY2025-26", row["security_or_share_note"])
            self.assertEqual(row["unpaid_amount"], "Not stated")
            self.assertIn("annual report", row["source_title"].lower())
            self.assertIn("#page=22", row["source_url"])
            self.assertIn("No holder names", row["review_note"])
        ids = [row["record_id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(rows), 46)

    def test_new_issuer_disclosures_are_primary_sourced_and_aggregate_only(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        by_id = {row["record_id"]: row for row in rows}
        expected = {
            "DIV-0031": ("BLUE STAR LIMITED", "6357862.50"),
            "DIV-0032": ("ULTRATECH CEMENT LIMITED", "16623660"),
            "DIV-0033": ("AKSHAR SPINTEX LIMITED", "36333.59"),
        }
        for record_id, (issuer, amount) in expected.items():
            self.assertIn(record_id, by_id)
            row = by_id[record_id]
            self.assertEqual(row["issuer_name"], issuer)
            self.assertEqual(row["unpaid_amount"], amount)
            self.assertTrue(row["source_url"].startswith("https://"))
            self.assertIn("Primary", row["evidence_status"])
            self.assertTrue(row["review_note"])
        akshar = by_id["DIV-0033"]
        self.assertIn("not a completed transfer", akshar["security_or_share_note"].lower())
        index_rows = read_rows(DATA / "iepf-issuer-filing-index.csv")
        for issuer in ("BLUE STAR LIMITED", "ULTRATECH CEMENT LIMITED", "AKSHAR SPINTEX LIMITED"):
            matching = [r for r in index_rows if r["notice_company_name"] == issuer]
            self.assertEqual({r["form_type"] for r in matching}, {"IEPF-2", "IEPF-4"})
            self.assertTrue(all(r["disclosure_source_url"].startswith("https://") for r in matching))
            self.assertTrue(all("not verified" in r["issuer_filing_status"].lower() for r in matching))

    def test_sandesh_cohance_and_allied_blenders_disclosures_are_bounded(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        by_id = {row["record_id"]: row for row in rows}
        self.assertEqual(by_id["DIV-0034"]["issuer_name"], "THE SANDESH LIMITED")
        self.assertEqual(by_id["DIV-0034"]["unpaid_amount"], "154285")
        self.assertIn("6,194 shares", by_id["DIV-0034"]["security_or_share_note"])
        self.assertEqual(by_id["DIV-0035"]["issuer_name"], "COHANCE LIFESCIENCES LIMITED")
        self.assertEqual(by_id["DIV-0035"]["unpaid_amount"], "619168")
        self.assertIn("72,367 shares", by_id["DIV-0035"]["security_or_share_note"])
        self.assertIn("formerly Suven Pharmaceuticals", by_id["DIV-0035"]["security_or_share_note"])
        self.assertEqual(by_id["DIV-0036"]["issuer_name"], "ALLIED BLENDERS AND DISTILLERS LIMITED")
        self.assertIn("no dividend/equity shares", by_id["DIV-0036"]["security_or_share_note"])
        for record_id in ("DIV-0034", "DIV-0035", "DIV-0036"):
            self.assertTrue(by_id[record_id]["source_url"].startswith("https://"))
            self.assertTrue(by_id[record_id]["review_note"])
        aliases = read_rows(DATA / "company-name-successor-events.csv")
        suven = [r for r in aliases if r["event_id"] == "NAME-0003"]
        self.assertEqual(len(suven), 1)
        self.assertEqual(suven[0]["old_legal_name"], "SUVEN PHARMACEUTICALS LIMITED")
        self.assertEqual(suven[0]["new_legal_name"], "COHANCE LIFESCIENCES LIMITED")
        self.assertEqual(suven[0]["new_ISIN"], "INE03QK01018")
        self.assertIn("Listed equity ISIN continuity is supported", suven[0]["review_note"])
        self.assertIn("CIN/ROC-jurisdiction transition", suven[0]["review_note"])
        self.assertIn("before asserting CIN continuity", suven[0]["review_note"])
        self.assertIn("L24299TG2018PLC128171", suven[0]["review_note"])
        self.assertIn("L24299MH2018PLC422236", suven[0]["review_note"])

    def test_additional_issuer_iepf_disclosures_are_primary_and_separate_units(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        by_id = {row["record_id"]: row for row in rows}
        expected = {
            "DIV-0037": ("MAHINDRA & MAHINDRA FINANCIAL SERVICES LIMITED", "1243340"),
            "DIV-0038": ("APOLLO HOSPITALS ENTERPRISE LIMITED", "2610000"),
            "DIV-0039": ("PONNI SUGARS (ERODE) LIMITED", "183000"),
        }
        for record_id, (issuer, amount) in expected.items():
            self.assertIn(record_id, by_id)
            row = by_id[record_id]
            self.assertEqual(row["issuer_name"], issuer)
            self.assertEqual(row["unpaid_amount"], amount)
            self.assertIn("Primary", row["evidence_status"])
            self.assertTrue(row["source_url"].startswith("https://"))
            self.assertTrue(row["review_note"])
        mahindra = by_id["DIV-0037"]["security_or_share_note"]
        self.assertIn("5,921 equity shares", mahindra)
        self.assertIn("do not attribute that share count", mahindra)
        apollo = by_id["DIV-0038"]["security_or_share_note"]
        self.assertIn("38,137 shares", apollo)
        ponni = by_id["DIV-0039"]["security_or_share_note"]
        self.assertIn("2,400 shareholders", ponni)
        self.assertIn("6,652 shares", ponni)
        index_rows = read_rows(DATA / "iepf-issuer-filing-index.csv")
        for issuer in expected.values():
            matching = [r for r in index_rows if r["notice_company_name"] == issuer[0]]
            self.assertEqual({r["form_type"] for r in matching}, {"IEPF-2", "IEPF-4"})
            self.assertTrue(all("not verified" in r["issuer_filing_status"].lower() for r in matching))
            self.assertTrue(all(r["disclosure_source_url"].startswith("https://") for r in matching))

    def test_supplemental_iepf_issuers_have_unique_master_ids_and_identity_evidence(self):
        ids = {f"VFS-{n:04d}" for n in range(125, 134)}
        master = read_rows(DATA / "issuer-verification-register.csv")
        master_ids = [row["varta_id"] for row in master]
        self.assertEqual(len(master_ids), len(set(master_ids)))
        self.assertTrue(ids.issubset(set(master_ids)))
        identity = read_rows(DATA / "issuer-identity-evidence.csv")
        self.assertTrue(ids.issubset({row["varta_id"] for row in identity}))
        security = read_rows(DATA / "issuer-security-history.csv")
        self.assertTrue(ids.issubset({row["varta_id"] for row in security}))
        index = read_rows(DATA / "iepf-issuer-filing-index.csv")
        self.assertEqual(len(index), 164)
        index_ids = {row["varta_id"] for row in index}
        self.assertEqual(len(index_ids), 82)
        self.assertTrue(index_ids.issubset(set(master_ids)))
        for varta_id in index_ids:
            forms = {row["form_type"] for row in index if row["varta_id"] == varta_id}
            self.assertEqual(forms, {"IEPF-2", "IEPF-4"})
        self.assertNotIn("VFS-0076", {row["varta_id"] for row in index})
        self.assertNotIn("VFS-0225", {row["varta_id"] for row in index})
        alias = read_rows(DATA / "issuer-alias-evidence-register.csv")
        suven = [row for row in alias if row["alias_id"] == "ALIAS-0006"]
        self.assertEqual(len(suven), 1)
        self.assertEqual(suven[0]["varta_id"], "VFS-0129")
        self.assertEqual(suven[0]["alias_or_related_name"], "SUVEN PHARMACEUTICALS LIMITED")
        self.assertIn("old ISIN continuity", suven[0]["what_it_does_not_prove"])

    def test_cohance_future_iepf_notice_is_not_mislabelled_as_completed_transfer(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        matches = [row for row in rows if row["record_id"] == "DIV-0040"]
        self.assertEqual(len(matches), 1)
        row = matches[0]
        self.assertEqual(row["issuer_name"], "COHANCE LIFESCIENCES LIMITED")
        self.assertEqual(row["dividend_year_or_period"], "FY2019-20 Interim")
        self.assertEqual(row["transfer_due_date"], "After 2027-03-19")
        self.assertIn("pre-transfer notice", row["security_or_share_note"])
        self.assertNotIn("completed transfer", row["record_type"].lower())
        self.assertTrue(row["source_url"].startswith("https://"))
        self.assertIn("Primary issuer notice", row["evidence_status"])

    def test_mca_national_source_register_enforces_dataset_access_and_privacy_classes(self):
        register = json.loads((DATA / "mca-national-issuer-source-register.json").read_text(encoding="utf-8"))
        datasets = {item["framework_row"]: item for item in register["mca_cdm_framework_dataset_routes"]}
        self.assertEqual(datasets[18]["access_classification"], "CAT-1")
        self.assertEqual(datasets[20]["access_classification"], "CAT-1")
        self.assertEqual(datasets[22]["access_classification"], "CAT-1")
        self.assertEqual(datasets[23]["access_classification"], "CAT-1")
        self.assertEqual(datasets[50]["access_classification"], "CAT-1")
        self.assertEqual(datasets[52]["access_classification"], "CAT-2")
        self.assertEqual(datasets[1]["access_classification"], "CAT-3")
        self.assertEqual(datasets[3]["access_classification"], "CAT-3")
        self.assertIn("Never access, copy or publish investor-wise records",
                      datasets[3]["handling"])
        for item in register["mca_cdm_framework_dataset_routes"]:
            self.assertEqual(item["volume_semantics"],
                             "framework catalogue metadata; not a VARTA download or imported-row count")

    def test_jma_rta_route_and_aggregate_iepf_transfer_are_source_bounded(self):
        rta = read_rows(DATA / "issuer-rta-evidence.csv")
        jma_rta = [row for row in rta if row.get("record_id") == "RTA-0006"]
        self.assertEqual(len(jma_rta), 1)
        self.assertEqual(jma_rta[0]["varta_id"], "VFS-0124")
        self.assertEqual(jma_rta[0]["cin"], "L35999HR1998PLC033943")
        self.assertEqual(jma_rta[0]["security_isin"], "INE412C01023")
        self.assertEqual(jma_rta[0]["rta_name"], "MAS Services Limited")
        self.assertIn("#page=49", jma_rta[0]["evidence_url"])

        routes = read_rows(DATA / "issuer-rta-contact-directory.csv")
        route = [row for row in routes if row.get("varta_id") == "VFS-0124"]
        self.assertEqual(len(route), 1)
        self.assertEqual(route[0]["rta_email"], "investor@masserv.com")
        self.assertIn("04-Feb-2027", route[0]["scope_notes"])
        self.assertIn("not a generic IEPF claim route", route[0]["scope_notes"])

        iepf = read_rows(DATA / "issuer-iepfevidence-register.csv")
        transfer = [row for row in iepf if row.get("record_id") == "IEPF-0014"]
        self.assertEqual(len(transfer), 1)
        self.assertEqual(transfer[0]["issuer_name"], "JULLUNDUR MOTOR AGENCY (DELHI) LIMITED")
        self.assertIn("FY2017-18 final dividend", transfer[0]["public_evidence_description"])
        self.assertIn("FY2018-19 interim dividend", transfer[0]["public_evidence_description"])
        self.assertIn("#page=22", transfer[0]["source_url"])
        self.assertIn("No holder names", transfer[0]["personal_data_policy"])
        self.assertIn("no amounts", transfer[0]["verification_note"].lower())


    def test_ultratech_fy2025_26_transfer_and_past_due_notice_remain_distinct(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        annual = [row for row in rows if row["record_id"] == "DIV-0042"]
        notice = [row for row in rows if row["record_id"] == "DIV-0043"]
        self.assertEqual(len(annual), 1)
        self.assertEqual(len(notice), 1)
        self.assertEqual(annual[0]["unpaid_amount"], "12500000")
        self.assertEqual(annual[0]["dividend_year_or_period"], "FY2017-18")
        self.assertIn("does not state the share quantity", annual[0]["security_or_share_note"])
        self.assertEqual(notice[0]["transfer_due_date"], "On or before 2026-08-24")
        self.assertIn("not proof", notice[0]["security_or_share_note"].lower())
        self.assertIn("ultratech_annual_reports_fy2025_26_5b24d29358", annual[0]["source_url"])
        self.assertIn("letter-to-shareholder-transfer-of-dividend", notice[0]["source_url"])

    def test_acc_birla_infosys_issuer_disclosures_preserve_evidence_boundaries(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        by_id = {row["record_id"]: row for row in rows}
        self.assertEqual(by_id["DIV-0044"]["issuer_name"], "ACC LIMITED")
        self.assertIn("not evidence", by_id["DIV-0044"]["security_or_share_note"].lower())
        self.assertEqual(by_id["DIV-0045"]["unpaid_amount"], "3414704.55")
        self.assertIn("shares transferred are reported separately", by_id["DIV-0045"]["security_or_share_note"].lower())
        self.assertEqual(by_id["DIV-0046"]["issuer_name"], "INFOSYS LIMITED")
        self.assertIn("14,35,117 Infosys shares held by IEPF", by_id["DIV-0046"]["security_or_share_note"])
        self.assertIn("not the number transferred", by_id["DIV-0046"]["security_or_share_note"])
        self.assertTrue(all(by_id[k]["source_url"].startswith("https://") for k in ("DIV-0044", "DIV-0045", "DIV-0046")))

    def test_blue_star_fy2025_26_iepf_transfer_keeps_amount_and_shares_separate(self):
        rows = read_rows(DATA / "issuer-dividend-disclosures.csv")
        matches = [row for row in rows if row["record_id"] == "DIV-0041"]
        self.assertEqual(len(matches), 1)
        row = matches[0]
        self.assertEqual(row["issuer_name"], "BLUE STAR LIMITED")
        self.assertEqual(row["dividend_year_or_period"], "FY2017-18")
        self.assertEqual(row["unpaid_amount"], "6072740")
        self.assertIn("41,478 shares", row["security_or_share_note"])
        self.assertIn("separate aggregate measures", row["review_note"])
        self.assertIn("AR_29774_BLUESTARCO_2025_2026", row["source_url"])

    def test_cohance_pretransfer_notice_is_in_public_iepf_evidence_register(self):
        rows = read_rows(DATA / "issuer-iepfevidence-register.csv")
        matches = [row for row in rows if row["record_id"] == "IEPF-0015"]
        self.assertEqual(len(matches), 1)
        row = matches[0]
        self.assertEqual(row["issuer_name"], "COHANCE LIFESCIENCES LIMITED")
        self.assertEqual(row["form_or_evidence_type"], "Pre-transfer IEPF notice")
        self.assertIn("after 19-Mar-2027", row["public_evidence_description"])
        self.assertIn("not a completed transfer", row["public_evidence_description"])
        self.assertIn("Primary issuer notice", row["evidence_status"])
        self.assertTrue(row["source_url"].startswith("https://"))
        self.assertIn("No holder names", row["personal_data_policy"])

    def test_ultratech_annual_report_and_notice_are_in_public_iepf_evidence_register(self):
        rows = read_rows(DATA / "issuer-iepfevidence-register.csv")
        annual = [row for row in rows if row["record_id"] == "IEPF-0017"]
        notice = [row for row in rows if row["record_id"] == "IEPF-0018"]
        self.assertEqual(len(annual), 1)
        self.assertEqual(len(notice), 1)
        self.assertIn("₹1.25 crore", annual[0]["public_evidence_description"])
        self.assertIn("on or before 24-Aug-2026", notice[0]["public_evidence_description"])
        self.assertIn("not proof", notice[0]["public_evidence_description"].lower())
        self.assertIn("No holder names", notice[0]["personal_data_policy"])

    def test_blue_star_annual_report_is_in_public_iepf_evidence_register(self):
        rows = read_rows(DATA / "issuer-iepfevidence-register.csv")
        matches = [row for row in rows if row["record_id"] == "IEPF-0016"]
        self.assertEqual(len(matches), 1)
        row = matches[0]
        self.assertEqual(row["issuer_name"], "BLUE STAR LIMITED")
        self.assertIn("₹60,72,740", row["public_evidence_description"])
        self.assertIn("41,478 shares", row["public_evidence_description"])
        self.assertIn("No holder names", row["personal_data_policy"])
        self.assertIn("not independently captured", row["verification_note"].lower())

    def test_supplemental_eastern_general_and_alps_lifecycle_events_keep_conflicts_unresolved(self):
        feed = json.loads((DATA / "exchange-lifecycle-events.json").read_text(encoding="utf-8"))
        egil = [e for e in feed["events"] if e["issuer_id"] == "SUP-EGIL-001"]
        alps = [e for e in feed["events"] if e["issuer_id"] == "VFS-0004"]
        self.assertEqual({e["event_id"] for e in egil}, {"XLE-0023", "XLE-0024"})
        self.assertEqual({e["event_id"] for e in alps}, {"XLE-0025", "XLE-0026"})
        egil_delisting = next(e for e in egil if e["event_type"] == "delisting_effective")
        self.assertEqual(egil_delisting["event_date"], "2025-07-08")
        self.assertEqual(egil_delisting["evidence_status"], "conflicting")
        self.assertEqual(egil_delisting["security_continuity"], "unresolved")
        self.assertTrue(any("CIN" in note and "ISIN" in note for note in egil_delisting["interpretation_limits"]))
        alps_listing = next(e for e in alps if e["event_type"] == "listing_admission")
        alps_suspension = next(e for e in alps if e["event_type"] == "trading_suspension")
        self.assertEqual(alps_listing["event_date"], "2014-06-06")
        self.assertIsNone(alps_listing["isin_after"])
        self.assertEqual(alps_suspension["event_date"], "2015-08-26")
        self.assertIn("not a delisting", " ".join(alps_suspension["interpretation_limits"]))
        self.assertEqual(feed["coverage"]["supplemental_issuer_cases"], 2)


    def test_primary_issuer_successor_and_isin_crosswalks_keep_conflicts_explicit(self):
        events = {row["event_id"]: row for row in read_rows(DATA / "company-name-successor-events.csv")}
        ib = events["NAME-0001"]
        self.assertEqual(ib["effective_date"], "2000-05-15")
        self.assertEqual(ib["new_ISIN"], "INE162901016")
        self.assertEqual(ib["demat_ISIN"], "INE678B01013")
        self.assertEqual(ib["old_ISIN"], "")
        self.assertIn("INE555201016 belongs to IB Industries", ib["review_note"])
        acc = events["NAME-0004"]
        self.assertEqual(acc["CIN"], "L26940GJ1936PLC149771")
        self.assertEqual(acc["old_CIN"], "L26940MH1936PLC002515")
        self.assertIn("registered-office/ROC jurisdiction transition", acc["review_note"])
        self.assertIn("Exact ROC transfer certificate/effective date", acc["review_note"])
        self.assertEqual(acc["effective_date"], "2006-09-01")
        self.assertIn("ACC CEMENTS LIMITED", acc["alternate_old_name"])
        self.assertIn("contradictory filing statement", acc["review_note"].lower())
        security = {row["record_id"]: row for row in read_rows(DATA / "issuer-security-history.csv")}
        self.assertEqual(security["SEC-0116"]["varta_id"], "EXT-IBINFOTECH-001")
        self.assertEqual(security["SEC-0116"]["identifier_value"], "INE162901016")
        self.assertIn("predecessor ISIN", security["SEC-0116"]["what_it_does_not_prove"])
        self.assertEqual(security["SEC-0119"]["identifier_value"], "INE009A01021")
        self.assertEqual(security["SEC-0120"]["identifier_value"], "INE012A01025")
        self.assertEqual(len(security), 141)

    def test_delisting_evidence_register_is_traceable_and_preserves_limits(self):
        rows = read_rows(DATA / "delisting-evidence-register.csv")
        self.assertEqual(len(rows), 155)
        event_ids = [r.get("event_id", "") for r in rows]
        self.assertEqual(len(event_ids), len(set(event_ids)))
        for row in rows:
            self.assertTrue(row.get("issuer_name", "").strip(), row)
            self.assertTrue(row.get("event_type", "").strip(), row)
            self.assertTrue(row.get("evidence_status", "").strip(), row)
            self.assertTrue(row.get("what_is_known", "").strip(), row)
            self.assertTrue(row.get("what_remains_unverified", "").strip(), row)
            urls = [u.strip() for u in (row.get("source_url") or "").split(";") if u.strip()]
            self.assertTrue(urls, row)
            self.assertTrue(all(u.startswith("https://") for u in urls), row)
        headers = {normalized_header(k) for k in rows[0]}
        self.assertFalse(headers & FORBIDDEN_COLUMNS)


    def test_issuer_iepf_evidence_register_is_source_backed_and_privacy_safe(self):
        rows = read_rows(DATA / "issuer-iepfevidence-register.csv")
        self.assertEqual(len(rows), 18)
        record_ids = [r.get("record_id", "") for r in rows]
        self.assertEqual(len(record_ids), len(set(record_ids)))
        for row in rows:
            self.assertTrue(row.get("issuer_name", "").strip(), row)
            self.assertTrue(row.get("form_or_evidence_type", "").strip(), row)
            self.assertTrue(row.get("public_evidence_date", "").strip(), row)
            self.assertTrue(row.get("public_evidence_description", "").strip(), row)
            self.assertTrue(row.get("evidence_status", "").strip(), row)
            self.assertTrue((row.get("source_url") or "").startswith("https://"), row)
            self.assertTrue(row.get("personal_data_policy", "").strip(), row)
            self.assertTrue(row.get("verification_note", "").strip(), row)
        headers = {normalized_header(k) for k in rows[0]}
        self.assertFalse(headers & FORBIDDEN_COLUMNS)
        self.assertEqual(len({r["issuer_name"].strip().upper() for r in rows}), 13)


    def test_nse_delisting_indexes_preserve_index_only_scope_and_crosscheck_limits(self):
        data = DATA
        cohort = read_rows(data / "nse-70-cohort-index-crosscheck-2026-12-11.csv")
        self.assertEqual(len(cohort), 70)
        self.assertEqual(len({r["varta_id"] for r in cohort}), 70)
        self.assertEqual({r["nse_index_exact_name_match"] for r in cohort}, {"No exact name match"})
        self.assertEqual({r["checked_on"] for r in cohort}, {"2026-12-11"})
        for row in cohort:
            self.assertTrue(row["source_url"].startswith("https://"))
            self.assertIn("does not establish absence", row["scope_note"].lower())

        index = read_rows(data / "nse-delisting-committee-order-index.csv")
        self.assertEqual(len(index), 30)
        self.assertEqual(len({(r["issuer_name"], r["committee_order_date"]) for r in index}), 30)
        for row in index:
            self.assertTrue(row["source_url"].startswith("https://"))
            self.assertTrue(row["evidence_status"])
            self.assertTrue(row["review_note"])

        for filename, expected in (("nse-delisting-committee-orders-2016-2018.csv", 74),
                                   ("nse-delisting-committee-orders-2020.csv", 27)):
            rows = read_rows(data / filename)
            self.assertEqual(len(rows), expected)
            self.assertEqual(len({r["issuer_name"] for r in rows}), expected)
            for row in rows:
                self.assertTrue(row["source_url"].startswith("https://"))
                if "individual order" in row["evidence_status"].lower():
                    self.assertTrue(any(term in row["review_note"].lower() for term in ("effective date", "delisting effective")), row)
                else:
                    self.assertTrue(any(term in row["review_note"].lower() for term in ("not the individual nse delisting committee order", "individual linked order pdf not extracted", "individual committee order not yet retrieved")), row)


    def test_sebi_1999_annexure_and_parliamentary_crosswalks_preserve_name_limits(self):
        data = DATA
        capital = read_rows(data / "sebi-capital-market-debarment-1999.csv")
        annexure = read_rows(data / "sebi-debarred-companies-1999.csv")
        self.assertEqual(len(capital), 49)
        self.assertEqual(len(annexure), 49)
        normalize = lambda value: re.sub(r"[^A-Z0-9]+", " ", (value or "").upper()).strip()
        capital_names = {normalize(r["sebi_annexure_company_name"]) for r in capital}
        annexure_names = {normalize(r["company_name_as_in_sebi_annexure_b"]) for r in annexure}
        self.assertEqual(capital_names, annexure_names)
        self.assertEqual(len({r["event_id"] for r in capital}), 49)
        self.assertEqual(len({r["record_id"] for r in annexure}), 49)
        unmatched = [r for r in capital if not r["varta_id_candidate"]]
        self.assertEqual(len(unmatched), 1)
        self.assertEqual(unmatched[0]["sebi_annexure_company_name"], "CALDYN AIRCON LTD.")
        self.assertIn("do not merge", unmatched[0]["name_link_assessment"].lower())
        for row in capital + annexure:
            self.assertTrue(row["source_url"].startswith("https://"))

        notice = read_rows(data / "sebi-vanishing-notice-1999.csv")
        notice_by_id = {r["varta_id"]: r["company_name_as_published"] for r in notice}
        lok142 = read_rows(data / "lok-sabha-2000-142-company-status-crosswalk.csv")
        self.assertEqual(len(lok142), 49)
        for row in lok142:
            self.assertEqual(row["notice_name"], notice_by_id[row["varta_id"]])
            self.assertEqual(row["question_number"], "533")
            self.assertEqual(row["answer_date"], "2000-02-28")
            limits = row["limitations"].lower()
            self.assertTrue(
                "historical roc statement only" in limits
                or "historical filing status" in limits
                or "punctuation differs" in limits
                or "preserve as unresolved" in limits
                or "name spacing differs" in limits
                or "do not silently correct or merge" in limits
                or "historical liquidation statement" in limits
                or "do not assume" in limits
                or "preserve discrepancy" in limits
                or "formerly" in limits
                or "abbreviates" in limits
                or "historical roc statement only" in limits,
                row,
            )
            if "punctuation differs" in limits:
                self.assertIn("verify legal identity", limits, row)
            elif "preserve as unresolved" in limits:
                self.assertIn("primary legal name history", limits, row)
            elif "name spacing differs" in limits:
                self.assertIn("verify exact legal name/cin", limits, row)
            elif "do not silently correct or merge" in limits:
                self.assertIn("do not silently correct or merge", limits, row)
            elif "formerly" in limits:
                self.assertIn("mca certified cin/name history", limits, row)
            elif "abbreviates" in limits:
                self.assertIn("confirm exact legal name/cin", limits, row)
            elif "historical roc statement only" in limits:
                self.assertTrue(any(term in limits for term in ("does not", "no cin", "no security identifier", "remain unverified", "not established", "unverified", "not supplied", "do not assume")), row)
            else:
                self.assertTrue(any(term in limits for term in ("historical", "do not assume", "preserve discrepancy", "obtain cin/name-change evidence", "not established", "not supplied", "no cin", "does not")), row)
            self.assertTrue(any(term in row["limitations"].lower() for term in ("does not establish", "does not prove", "no cin", "unverified", "not a current compliance finding", "does not identify", "verify legal identity before merge", "preserve as unresolved", "legal suffix/cin not supplied", "name spacing differs", "do not silently correct or merge", "do not assume", "preserve discrepancy", "obtain cin/name-change evidence", "obtain", "explicit former-name relationship", "formerly", "confirm exact legal name/cin", "historical roc statement only")), row)

        lok24 = read_rows(data / "lok-sabha-2000-not-traceable-24-crosswalk.csv")
        self.assertEqual(len(lok24), 13)
        self.assertEqual(len({r["varta_id"] for r in lok24}), 13)
        self.assertEqual({r["match_type"] for r in lok24},
                         {"Exact name", "Spelling variant — not merged", "Name variant — not merged",
                          "Explicit former-name relationship stated by Parliament"})
        for row in lok24:
            self.assertIn(row["varta_id"], notice_by_id)
            self.assertTrue(row["source_url"].startswith("https://"))
            limits = row["limitations"].lower()
            self.assertTrue(any(term in limits for term in ("does not establish", "preserve as a candidate alias", "do not assume", "not established", "obtain cin/name-change evidence", "obtain", "preserve discrepancy", "pending")), row)

    def test_nse_scheme_index_is_not_treated_as_effective_successor_evidence(self):
        rows = read_rows(DATA / "nse-scheme-document-index-sample.csv")
        self.assertEqual(len(rows), 20)
        self.assertEqual(len({r["issuer_name"] for r in rows}), 20)
        for row in rows:
            self.assertTrue(row["source_url"].startswith("https://"))
            self.assertIn("not a confirmed effective merger", row["event_stage"].lower())
            self.assertIn("Extract NCLT order", row["review_note"])


    def test_corporate_action_register_uses_unique_event_ids(self):
        rows = read_rows(DATA / "corporate-action-history.csv")
        self.assertEqual(len(rows), 8)
        ids = [row["action_id"] for row in rows]
        self.assertTrue(all(ids), "every corporate-action/identity event needs an ID")
        self.assertEqual(len(ids), len(set(ids)), "action_id must uniquely identify a register row")
        radico = next(row for row in rows if row["issuer_name"] == "RADICO KHAITAN LIMITED")
        self.assertEqual(radico["action_id"], "CA-0008")

    def test_ogd_company_master_candidates_remain_unverified_and_preserve_ambiguity(self):
        cse = read_rows(DATA / "cse-217-ogd-company-master-candidates.csv")
        notice = read_rows(DATA / "cse-2023-rule21b-delist.csv")
        self.assertEqual(len(notice), 217)
        self.assertEqual(len(cse), 228)
        self.assertEqual(len({r["cse_research_id"] for r in cse}), 217)
        self.assertEqual(len({r["notice_serial"] for r in cse}), 217)
        self.assertEqual(len({r["cse_scrip_code"] for r in cse}), 217)
        notice_by_serial = {r["serial_number"]: r for r in notice}
        for row in cse:
            source = notice_by_serial[row["notice_serial"]]
            self.assertEqual(row["cse_scrip_code"], source["cse_scrip_code"])
            self.assertEqual(row["historical_company_name"], source["historical_company_name"])
            self.assertEqual(row["notice_reference"], source["notice_reference"])
            self.assertIn(
                row["match_status"],
                {
                    "No match across conservative name variants — manual review required",
                    "Alias-variant candidate — manual legal-identity review required",
                    "Exact-name candidate — verify CIN and issuer identity",
                },
            )
            self.assertNotIn("verified", row["match_status"].lower())
        groups = {}
        for row in cse:
            groups.setdefault(row["cse_research_id"], []).append(row)
        ambiguous = [rows for rows in groups.values() if len(rows) > 1]
        self.assertEqual(len(ambiguous), 11)
        for rows in ambiguous:
            self.assertEqual(len({r["cin"] for r in rows}), 2)
            self.assertTrue(all("manual legal-identity review required" in r["match_status"].lower() for r in rows))

        ogd = read_rows(DATA / "ogd-company-master-candidates.csv")
        sebi = read_rows(DATA / "sebi-vanishing-notice-1999.csv")
        self.assertEqual(len(ogd), 70)
        self.assertEqual(len({r["varta_id"] for r in ogd}), 70)
        self.assertEqual({r["varta_id"] for r in ogd}, {r["varta_id"] for r in sebi})
        self.assertEqual({r["source_data_cutoff_as_published"] for r in ogd}, {"2023-11-03"})
        self.assertEqual({r["source_api_updated_at"] for r in ogd}, {"2026-10-13T09:47:32Z"})
        acme = next(r for r in ogd if r["varta_id"] == "VFS-0001")
        self.assertEqual(acme["cin"], "U01711KA1992PLC013218")
        self.assertIn("manual legal-identity review required", acme["match_status"].lower())
        self.assertEqual(sum("no match" in r["match_status"].lower() for r in ogd), 35)
        self.assertEqual(sum("alias-variant candidate" in r["match_status"].lower() for r in ogd), 34)
        self.assertEqual(sum("exact-name candidate" in r["match_status"].lower() for r in ogd), 1)

    def test_naisargik_post_dissolution_periods_and_current_rta_are_not_applicable(self):
        years = read_rows(DATA / "issuer-year-coverage.csv")
        post_dissolution = [
            row for row in years
            if row.get("varta_id") == "VFS-0041"
            and row.get("financial_year") in {"FY2023-24", "FY2024-25", "FY2025-26"}
        ]
        self.assertEqual(len(post_dissolution), 3)
        for row in post_dissolution:
            self.assertIn("Not applicable", row["annual_report_status"])
            self.assertIn("05-Jul-2023", row["research_note"])

        routes = read_rows(DATA / "issuer-rta-contact-directory.csv")
        route = next(row for row in routes if row.get("varta_id") == "VFS-0041")
        self.assertIn("Not applicable", route["verification_status"])
        self.assertIn("05-Jul-2023", route["scope_notes"])

        verification = read_rows(DATA / "issuer-verification-register.csv")
        record = next(row for row in verification if row.get("varta_id") == "VFS-0041")
        self.assertIn("Dissolved by NCLT order 05-Jul-2023", record["current_status"])
        self.assertIn("23-Nov-2023", record["identifier_or_status_conflict"])

    def test_gujarat_winding_fy2025_26_report_and_current_rta_are_source_backed(self):
        years = read_rows(DATA / "issuer-year-coverage.csv")
        report = next(
            row for row in years
            if row.get("varta_id") == "VFS-0027"
            and row.get("financial_year") == "FY2025-26"
        )
        self.assertTrue(report["annual_report_status"].startswith("Reviewed"))
        self.assertIn("financialreports.eu", report["document_url"])
        self.assertIn("Skyline Financial Services", report["rta_status"])
        self.assertIn("original BSE attachment", report["provenance_status"])

        routes = read_rows(DATA / "issuer-rta-contact-directory.csv")
        route = next(row for row in routes if row.get("varta_id") == "VFS-0027")
        self.assertTrue(route["verification_status"].startswith("Verified"))
        self.assertIn("Skyline Financial Services", route["rta_name"])
        self.assertIn("admin@skylinerta.com", route["rta_email"])

    def test_realtime_finlease_identity_is_primary_but_security_and_rta_remain_open(self):
        identity = read_rows(DATA / "issuer-identity-evidence.csv")
        record = next(row for row in identity if row.get("varta_id") == "VFS-0049")
        self.assertEqual(record["candidate_CIN"], "L65990MH1991PLC062703")
        self.assertIn("29-Jul-1991", record["identity_assessment"])
        self.assertIn("does not establish BSE admission", record["identity_assessment"])

        routes = read_rows(DATA / "issuer-rta-contact-directory.csv")
        route = next(row for row in routes if row.get("varta_id") == "VFS-0049")
        self.assertTrue(route["verification_status"].startswith("Pending"))
        self.assertEqual(route["rta_name"], "")
        self.assertIn("no current issuer-specific rta", route["scope_notes"].lower())

        years = read_rows(DATA / "issuer-year-coverage.csv")
        work = [row for row in years if row.get("varta_id") == "VFS-0049"]
        self.assertEqual(len(work), 5)
        self.assertTrue(all(row["annual_report_status"] == "Not yet checked" for row in work))

    def test_rr_metalmakers_iepf_deadline_and_security_provenance_are_separate(self):
        years = read_rows(DATA / "issuer-year-coverage.csv")
        fy23 = next(
            row for row in years
            if row.get("varta_id") == "VFS-0053"
            and row.get("financial_year") == "FY2023-24"
        )
        fy24 = next(
            row for row in years
            if row.get("varta_id") == "VFS-0053"
            and row.get("financial_year") == "FY2024-25"
        )
        fy25 = next(
            row for row in years
            if row.get("varta_id") == "VFS-0053"
            and row.get("financial_year") == "FY2025-26"
        )
        self.assertTrue(fy23["annual_report_status"].startswith("Reviewed"))
        self.assertTrue(fy24["annual_report_status"].startswith("Reviewed"))
        self.assertIn("02-Jul-2025", fy23["research_note"])
        self.assertIn("actual transfer", fy24["research_note"].lower())
        self.assertEqual(fy25["annual_report_status"], "Not yet checked")

        identity = read_rows(DATA / "issuer-identity-evidence.csv")
        record = next(row for row in identity if row.get("varta_id") == "VFS-0053")
        self.assertEqual(record["candidate_CIN"], "L51901MH1995PLC331822")
        self.assertIn("Shree Surgovind Tradelink", record["identity_assessment"])

        security = read_rows(DATA / "issuer-security-history.csv")
        record = next(row for row in security if row.get("record_id") == "SEC-0143")
        self.assertEqual(record["identifier_value"], "INE117K01013")
        self.assertIn("does not establish", record["what_it_does_not_prove"])

        routes = read_rows(DATA / "issuer-rta-contact-directory.csv")
        route = next(row for row in routes if row.get("varta_id") == "VFS-0053")
        self.assertTrue(route["verification_status"].startswith("Pending"))
        self.assertIn("022-28594060", route["rta_phone"])
        self.assertIn("022-4227 0400", route["rta_phone"])

if __name__ == "__main__":
    unittest.main()

if __name__ == "__main__":
    unittest.main()

