#!/usr/bin/env python3
"""Real browser viewport checks for VARTA's public shareholder research pages.

Run: python tools/check_mobile_pages.py
Requires: pip install playwright && playwright install chromium
"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from functools import partial
import base64
import csv
import sys
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "forgotten-shareholders.html",
    "forgotten-shareholders-platform.html",
    "certificate-decoder.html",
    "corporate-action-calculator.html",
    "recovery-pathway.html",
    "old-shares-problem-solver.html",
    "claim-assistance.html",
    "recipient-verification.html",
    "investor-entitlement-checker.html",
    "pre-iepf-watchlist.html",
    "company-history-tracker.html",
    "iepf-filing-index.html",
    "unclaimed-assets.html",
    "forgotten-shareholders/hi-tech-winding-systems.html",
    "forgotten-shareholders/interactive-financial-services.html",
    "forgotten-shareholders/kesar-greenfield-international.html",
    "forgotten-shareholders/kome-on-communication.html",
    "forgotten-shareholders/lakshya-securities-credit-holdings.html",
    "forgotten-shareholders/lympha-laboratories.html",
    "forgotten-shareholders/maa-leafin-capital.html",
    "forgotten-shareholders/moon-holdings-big-star-films.html",
    "forgotten-shareholders/naisargik-agritech-india.html",
    "forgotten-shareholders/naturo-pest.html",
    "forgotten-shareholders/navakkarai-spinners.html",
    "forgotten-shareholders/pappilon-exports.html",
    "forgotten-shareholders/pashupati-cables.html",
    "forgotten-shareholders/patliputra-credit-securities.html",
    "forgotten-shareholders/premier-aqua-farms.html",
    "forgotten-shareholders/rajgarh-investments.html",
]
VIEWPORTS = [(360, 800), (390, 844), (768, 1024)]

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass

def main():
    handler = partial(QuietHandler, directory=str(ROOT))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    failures = []
    checks = 0
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for width, height in VIEWPORTS:
                page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
                for relative in PAGES:
                    response = page.goto(f"{base}/{relative}", wait_until="domcontentloaded", timeout=20000)
                    checks += 1
                    if not response or response.status != 200:
                        failures.append(f"{width}px {relative}: HTTP {response.status if response else 'no response'}")
                        continue
                    page.wait_for_timeout(250)
                    metrics = page.evaluate("""() => ({
                      viewport: document.documentElement.clientWidth,
                      document: document.documentElement.scrollWidth,
                      body: document.body.scrollWidth,
                      viewportMeta: !!document.querySelector('meta[name="viewport"][content*="width=device-width"]'),
                      overflowers: [...document.querySelectorAll('body *')].map(el => ({tag:el.tagName, id:el.id, cls:typeof el.className==='string'?el.className:'', left:Math.round(el.getBoundingClientRect().left), right:Math.round(el.getBoundingClientRect().right), width:Math.round(el.getBoundingClientRect().width), scroll:el.scrollWidth})).filter(x => x.right > document.documentElement.clientWidth + 2 || x.left < -2).slice(0,12)
                    })""")
                    if not metrics["viewportMeta"]:
                        failures.append(f"{width}px {relative}: missing responsive viewport meta")
                    if metrics["document"] > metrics["viewport"] + 2 or metrics["body"] > metrics["viewport"] + 2:
                        failures.append(f"{width}px {relative}: horizontal page overflow {metrics}")
                page.close()
            # Functional smoke tests for the five priority shareholder features.
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            page.goto(f"{base}/iepf-filing-index.html", wait_until="domcontentloaded")
            with (ROOT / "data/forgotten-shareholders/iepf-issuer-filing-index.csv").open(encoding="utf-8", newline="") as handle:
                form_status_count = sum(1 for _ in csv.DictReader(handle))
            with (ROOT / "data/forgotten-shareholders/iepf-public-disclosures.csv").open(encoding="utf-8", newline="") as handle:
                public_disclosure_count = sum(1 for _ in csv.DictReader(handle))
            page.wait_for_function(f"document.querySelector('#count').textContent.includes('{form_status_count} issuer/form rows')")
            page.wait_for_function(f"document.querySelector('#disclosureRows').querySelectorAll('tr').length === {public_disclosure_count}")
            assert "2024-25" in page.locator("#disclosureRows").inner_text()
            page.locator("#q").fill("VFS-0032")
            page.wait_for_function("document.querySelectorAll('#rows tr').length === 2")
            assert "INTERACTIVE FINANCIAL SERVICES" in page.locator("#rows").inner_text()
            assert page.locator("#rows a").count() >= 2

            page.goto(f"{base}/company-history-tracker.html", wait_until="domcontentloaded")
            page.wait_for_function("document.querySelector('#count').textContent.includes('total cohort 70')")
            assert "Rights issue allotment" in page.locator("#eventRows").inner_text()
            page.locator("#eventStatus").select_option("verified")
            page.wait_for_timeout(100)
            verified_cells = page.locator("#eventRows tr td:last-child").all_inner_texts()
            assert all("Verified" in value and "Provisional" not in value for value in verified_cells)
            # Company-history IEPF panel: both public disclosures and issuer-level
            # filing-status rows must load from their separate CSV sources.
            page.wait_for_function(f"document.querySelector('#iepfCount').textContent.includes('{public_disclosure_count} public disclosures; {form_status_count} form-status rows')")
            assert page.locator("#iepfRows tr").count() == public_disclosure_count + form_status_count
            assert page.locator("#iepfRows a").count() >= form_status_count
            page.locator("#q").fill("VFS-0032")
            page.wait_for_timeout(100)
            assert page.locator("#iepfRows tr").count() == 5
            page.locator("#iepfType").select_option("filing")
            assert page.locator("#iepfRows tr").count() == 2
            assert all("Not verified" in value for value in page.locator("#iepfRows").inner_text().splitlines() if "VFS-0032" in value)
            page.locator("#q").fill("NO SUCH ISSUER 999999")
            assert "No matching public IEPF record" in page.locator("#iepfRows").inner_text()
            page.locator("#q").fill("")
            page.locator("#iepfType").select_option("all")
            # CSE 217 notice search: name, scrip code, no-match and clear states.
            page.wait_for_function("document.querySelector('#cseStatus').textContent.includes('217 indexed in total')")
            page.locator("#cseQuery").fill("XEDD TELECOM")
            assert page.locator("#cseRows tr").count() == 1
            assert "34001" in page.locator("#cseRows").inner_text()
            page.locator("#cseQuery").fill("34001")
            assert page.locator("#cseRows tr").count() == 1
            page.locator("#cseQuery").fill("NO SUCH CSE ISSUER 999999")
            assert "No match in the 217-entry" in page.locator("#cseRows").inner_text()
            page.locator("#cseClear").click()
            assert "217 matching CSE notice entries" in page.locator("#cseStatus").inner_text()

            page.goto(f"{base}/corporate-action-calculator.html", wait_until="domcontentloaded")
            page.locator("#startQty").fill("100")
            page.locator("#startDate").fill("2020-01-01")
            page.locator("#eventDate").fill("2019-12-31")
            page.locator("#eventSource").fill("https://example.com/primary-source")
            page.locator("#eventStatus").select_option("verified")
            page.locator("#addEvent").click()
            assert "on or after the original holding date" in page.locator("#calcNote").inner_text()
            assert page.locator("#events tr").count() == 1
            page.locator("#eventDate").fill("2020-02-01")
            page.locator("#addEvent").click()
            assert "page/clause note" in page.locator("#calcNote").inner_text()
            assert page.locator("#events tr").count() == 1
            page.locator("#eventNote").fill("Primary issuer notice, page 1; split ratio 2:1")
            page.locator("#addEvent").click()
            assert page.locator("#events tr").count() == 1
            page.locator("#calculate").click()
            assert "200" in page.locator("#calcResult").inner_text()

            page.goto(f"{base}/certificate-decoder.html", wait_until="domcontentloaded")
            page.locator("#ocrText").fill("ACME INDUSTRIES LIMITED\nNumber of shares: 100\nFace value Rs. 10")
            hints = page.locator("#fieldHints").inner_text()
            assert "100" in hints and "10" in hints and "ACME INDUSTRIES LIMITED" in hints

            # Actual synthetic-image OCR: image and extracted text must not leave the browser.
            page.goto(f"{base}/certificate-decoder.html", wait_until="domcontentloaded")
            page.wait_for_function("!!window.Tesseract", timeout=30000)
            sentinel = "VARTA PRIVACY TEST 928314"
            observed_requests = []
            page.on("request", lambda req: observed_requests.append((req.method, req.url, req.post_data)))
            data_url = page.evaluate("""() => {
              const canvas = document.createElement('canvas');
              canvas.width = 1800; canvas.height = 520;
              const ctx = canvas.getContext('2d');
              ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, canvas.width, canvas.height);
              ctx.fillStyle = '#000'; ctx.font = 'bold 78px Arial';
              ctx.fillText('Number of shares: 100', 45, 150);
              ctx.fillText('Face value Rs. 10', 45, 290);
              ctx.fillText('VARTA PRIVACY TEST 928314', 45, 430);
              return canvas.toDataURL('image/png');
            }""")
            image_bytes = base64.b64decode(data_url.split(",", 1)[1])
            page.locator("#certPhoto").set_input_files({"name":"synthetic-share-certificate.png","mimeType":"image/png","buffer":image_bytes})
            page.locator("#ocrBtn").click()
            page.wait_for_function("document.querySelector('#ocrStatus').textContent.includes('OCR finished')", timeout=120000)
            actual_ocr = page.locator("#ocrText").input_value()
            assert "100" in actual_ocr and "10" in actual_ocr and "928314" in actual_ocr
            assert all(method in ("GET", "HEAD") for method, _url, _body in observed_requests), "Unexpected non-read network request during OCR"
            assert all(not body for _method, _url, body in observed_requests), "Unexpected request body during local OCR"
            assert all(sentinel not in url for _method, url, _body in observed_requests), "Synthetic OCR sentinel appeared in a request URL"

            # Active OCR reset regression: a real Tesseract worker is created and
            # recognize() is invoked on a synthetic image. Instrument only lifecycle
            # signals; do not replace the worker or its recognition implementation.
            page.goto(f"{base}/certificate-decoder.html", wait_until="domcontentloaded")
            page.wait_for_function("!!window.Tesseract", timeout=30000)
            page.evaluate("""() => {
              const originalCreateWorker = window.Tesseract.createWorker.bind(window.Tesseract);
              window.__ocrAudit = { workerCreated: false, recognizeStarted: false,
                recognizeSettled: false, terminateCalled: false,
                terminateSettled: false, terminateError: null, staleWriteCount: 0 };
              const text = document.querySelector('#ocrText');
              const originalValue = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value');
              Object.defineProperty(text, 'value', {
                configurable: true,
                get() { return originalValue.get.call(this); },
                set(value) {
                  if (window.__ocrAudit && window.__ocrAudit.resetClicked && value) {
                    window.__ocrAudit.staleWriteCount += 1;
                  }
                  originalValue.set.call(this, value);
                }
              });
              window.Tesseract.createWorker = async (...args) => {
                const worker = await originalCreateWorker(...args);
                const audit = window.__ocrAudit;
                audit.workerCreated = true;
                const recognize = worker.recognize.bind(worker);
                worker.recognize = (...recognizeArgs) => {
                  audit.recognizeStarted = true;
                  const pending = recognize(...recognizeArgs);
                  pending.then(() => { audit.recognizeSettled = true; },
                               () => { audit.recognizeSettled = true; });
                  return pending;
                };
                const terminate = worker.terminate.bind(worker);
                worker.terminate = (...terminateArgs) => {
                  audit.terminateCalled = true;
                  return terminate(...terminateArgs).then(value => {
                    audit.terminateSettled = true;
                    return value;
                  }, error => {
                    audit.terminateError = String(error);
                    throw error;
                  });
                };
                return worker;
              };
            }""")
            large_image = page.evaluate("""() => {
              const canvas = document.createElement('canvas');
              canvas.width = 3200; canvas.height = 2200;
              const ctx = canvas.getContext('2d');
              ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, canvas.width, canvas.height);
              ctx.fillStyle = '#000'; ctx.font = 'bold 88px Arial';
              for (let i = 0; i < 12; i++) {
                ctx.fillText('SYNTHETIC TEST COMPANY LIMITED 928314 SHARES 100 FACE VALUE 10', 45, 150 + i * 165);
              }
              return canvas.toDataURL('image/png');
            }""")
            active_bytes = base64.b64decode(large_image.split(",", 1)[1])
            page.locator("#certPhoto").set_input_files({"name":"synthetic-active-ocr.png","mimeType":"image/png","buffer":active_bytes})
            page.locator("#ocrBtn").click()
            page.wait_for_function("window.__ocrAudit && window.__ocrAudit.workerCreated && window.__ocrAudit.recognizeStarted", timeout=30000)
            page.evaluate("window.__ocrAudit.resetClicked = true")
            page.locator("#resetBtn").click()
            page.wait_for_function("window.__ocrAudit && window.__ocrAudit.terminateCalled && window.__ocrAudit.terminateSettled", timeout=30000)
            # Allow any queued promise continuations to run; stale results must remain suppressed.
            page.wait_for_timeout(1500)
            audit = page.evaluate("window.__ocrAudit")
            assert audit["workerCreated"], f"OCR worker was not created: {audit}"
            assert audit["recognizeStarted"], f"worker recognition did not start: {audit}"
            assert audit["terminateCalled"] and audit["terminateSettled"], f"worker termination did not settle: {audit}"
            assert not audit["terminateError"], f"worker termination raised: {audit}"
            assert page.locator("#certPhoto").evaluate("(el) => el.files.length") == 0
            assert page.locator("#ocrBtn").is_disabled()
            for field in ["#ocrText", "#issuer", "#year", "#face", "#qty", "#security", "#calcQty", "#price", "#priceDate", "#isinCheck"]:
                assert page.locator(field).input_value() == "", f"Reset left stale value in {field}"
            assert audit["staleWriteCount"] == 0, f"Stale OCR wrote into the cleared text area: {audit}"
            assert page.locator("#ocrText").input_value() == ""
            assert "OCR finished" not in page.locator("#ocrStatus").inner_text()
            assert "Select an image" in page.locator("#ocrStatus").inner_text()
            print("PASS: active OCR reset terminated the real worker; all session fields stayed cleared and no stale OCR result was written.")

            page.goto(f"{base}/recovery-pathway.html", wait_until="domcontentloaded")
            page.locator("#holding").select_option("iepf")
            page.locator("#person").select_option("nowill")
            page.locator("#issue").select_option("lost")
            page.locator("#build").click()
            roadmap = page.locator("#steps").inner_text()
            assert "IEPF-5" in roadmap and "duplicate-certificate" in roadmap
            # Problem solver: IEPF/deceased-holder route and unresolved-company grievance route.
            page.goto(f"{base}/old-shares-problem-solver.html", wait_until="domcontentloaded")
            page.locator("#location").select_option("iepf")
            page.locator("#problem").select_option("transmission")
            page.locator("#format").select_option("physical")
            page.locator("#holder").select_option("deceased")
            page.locator("#issuerName").fill("Synthetic Test Issuer Ltd")
            page.locator("#diagnose").click()
            assert not page.locator("#result").is_hidden()
            assert "IEPF" in page.locator("#primary").inner_text()
            assert page.locator("#evidence li").count() >= 2
            assert page.locator("#tools a").count() >= 4
            page.locator("#reset").click()
            page.locator("#location").select_option("closed")
            page.locator("#problem").select_option("grievance")
            page.locator("#diagnose").click()
            assert "jurisdiction" in page.locator("#primary").inner_text().lower()

            # Correspondence builder: exercise every route and verify route-specific draft/checklist.
            page.goto(f"{base}/claim-assistance.html", wait_until="domcontentloaded")
            page.locator("#issuer").fill("Synthetic Test Issuer Ltd")
            page.locator("#qty").fill("100 indicative shares; balance unconfirmed")
            page.locator("#source").fill("https://issuer.example.test/investors")
            for route in ["rta", "iepf", "suspense", "duplicate", "transmission", "dp", "grievance"]:
                page.locator("#route").select_option(route)
                page.locator("#make").click()
                assert page.locator("#subject").input_value().strip()
                assert page.locator("#draft").input_value().strip()
                assert page.locator("#checklist label").count() >= 3
            page.locator("#status").select_option("Email sent")
            page.locator("#tracking").fill("TEST-REF-001")
            page.locator("#notes").fill("Synthetic smoke-test note only")
            with page.expect_download() as download_info:
                page.locator("#exportTracker").click()
            assert download_info.value.suggested_filename.endswith(".txt")

            # Recipient directory: public workqueue search/filter and local-only record save/export.
            page.goto(f"{base}/recipient-verification.html", wait_until="domcontentloaded")
            with (ROOT / "data/forgotten-shareholders/issuer-rta-contact-directory.csv").open(encoding="utf-8-sig", newline="") as handle:
                recipient_rows = list(csv.DictReader(handle))
            recipient_count = len(recipient_rows)
            verified_count = sum(
                1 for row in recipient_rows
                if row.get("verification_status", "").strip().lower().startswith("verified")
            )
            page.wait_for_function(f"document.querySelectorAll('#cohortRows tr').length === {recipient_count}")
            assert page.locator("#cohortRows tr").count() == recipient_count
            page.locator("#cohortStatus").select_option("Verified")
            page.wait_for_timeout(100)
            assert f"{verified_count} of {recipient_count}" in page.locator("#cohortCount").inner_text()
            page.locator("#cohortStatus").select_option("")
            page.locator("#cohortSearch").fill("VFS-0032")
            page.wait_for_timeout(100)
            assert page.locator("#cohortRows tr").count() == 1
            page.locator("#issuer").fill("Synthetic Test Issuer Ltd")
            page.locator("#url1").fill("https://issuer.example.test/investors")
            page.locator("#checked").fill("2026-12-15")
            page.locator("#status").select_option("unverified")
            page.locator("#evidence").fill("Synthetic automated test; not a real recipient.")
            page.locator("#save").click()
            assert "Synthetic Test Issuer Ltd" in page.locator("#records").inner_text()
            with page.expect_download() as download_info:
                page.locator("#export").click()
            assert download_info.value.suggested_filename.endswith(".json")

            # Entitlement worksheet: verified event chain, dividend evidence and CSV export.
            page.goto(f"{base}/investor-entitlement-checker.html", wait_until="domcontentloaded")
            page.locator("#originalIssuer").fill("Synthetic Test Issuer Ltd")
            page.locator("#quantity").fill("100")
            page.locator("#holdingDate").fill("2020-01-01")
            page.locator("#eventDate").fill("2021-01-01")
            page.locator("#branch").fill("Synthetic Successor Equity")
            page.locator("#num").fill("2")
            page.locator("#den").fill("1")
            page.locator("#eventEligibility").select_option("yes")
            page.locator("#evidence").select_option("verified")
            page.locator("#eventSource").fill("https://issuer.example.test/scheme")
            page.locator("#eventNote").fill("Synthetic scheme notice, page 1; 2:1")
            page.locator("#addEvent").click()
            assert page.locator("#eventRows tr").count() == 1
            page.locator("#divDate").fill("2022-01-01")
            page.locator("#divIssuer").fill("Synthetic Successor Equity")
            page.locator("#divQty").fill("200")
            page.locator("#divRate").fill("1.5")
            page.locator("#divStatus").select_option("unpaid")
            page.locator("#divSource").fill("https://issuer.example.test/dividend")
            page.locator("#addDividend").click()
            assert page.locator("#divRows tr").count() == 1
            page.locator("#calculate").click()
            assert "300" in page.locator("#summary").inner_text()
            assert "200" in page.locator("#branchResults").inner_text()
            with page.expect_download() as download_info:
                page.locator("#export").click()
            assert download_info.value.suggested_filename.endswith(".csv")
            page.close()
            browser.close()
    finally:
        server.shutdown()
    if failures:
        print("\n".join(failures))
        print(f"FAILED: {len(failures)} issue(s) across {checks} page/viewport checks.")
        return 1
    print(f"Passed {checks} responsive page/viewport checks across {len(PAGES)} pages and {len(VIEWPORTS)} widths; functional smoke checks completed for nine recovery journeys.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
