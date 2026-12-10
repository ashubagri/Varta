#!/usr/bin/env python3
"""Real browser viewport checks for VARTA's public shareholder research pages.

Run: python tools/check_mobile_pages.py
Requires: pip install playwright && playwright install chromium
"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from functools import partial
import sys
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "forgotten-shareholders.html",
    "forgotten-shareholders-platform.html",
    "certificate-decoder.html",
    "corporate-action-calculator.html",
    "recovery-pathway.html",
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
                      viewportMeta: !!document.querySelector('meta[name="viewport"][content*="width=device-width"]')
                    })""")
                    if not metrics["viewportMeta"]:
                        failures.append(f"{width}px {relative}: missing responsive viewport meta")
                    if metrics["document"] > metrics["viewport"] + 2 or metrics["body"] > metrics["viewport"] + 2:
                        failures.append(f"{width}px {relative}: horizontal page overflow {metrics}")
                page.close()
            # Functional smoke tests for the five priority shareholder features.
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            page.goto(f"{base}/iepf-filing-index.html", wait_until="domcontentloaded")
            page.wait_for_function("document.querySelector('#count').textContent.includes('140 issuer/form rows')")
            page.wait_for_function("document.querySelector('#disclosureRows').querySelectorAll('tr').length === 2")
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

            page.goto(f"{base}/recovery-pathway.html", wait_until="domcontentloaded")
            page.locator("#holding").select_option("iepf")
            page.locator("#person").select_option("nowill")
            page.locator("#issue").select_option("lost")
            page.locator("#build").click()
            roadmap = page.locator("#steps").inner_text()
            assert "IEPF-5" in roadmap and "duplicate-certificate" in roadmap
            checks += 5
            page.close()
            browser.close()
    finally:
        server.shutdown()
    if failures:
        print("\n".join(failures))
        print(f"FAILED: {len(failures)} issue(s) across {checks} page/viewport checks.")
        return 1
    print(f"Passed {checks} real Chromium page/viewport checks across {len(PAGES)} pages and {len(VIEWPORTS)} widths.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
