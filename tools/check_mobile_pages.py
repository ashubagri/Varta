#!/usr/bin/env python3
"""Responsive smoke tests for VARTA's private shareholder-research enquiry journey."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "index.html", "partner.html", "forgotten-shareholders.html", "site-index.html",
    "forgotten-shareholders-platform.html", "iepf-5-guide-hindi.html", "certificate-decoder.html",
    "iepf-5-guide-marwari.html", "forgotten-shareholders/hi-tech-winding-systems.html",
    "forgotten-shareholders/interactive-financial-services.html", "forgotten-shareholders/kesar-greenfield-international.html",
    "forgotten-shareholders/kome-on-communication.html", "forgotten-shareholders/lakshya-securities-credit-holdings.html",
    "forgotten-shareholders/lympha-laboratories.html", "forgotten-shareholders/maa-leafin-capital.html",
    "forgotten-shareholders/moon-holdings-big-star-films.html", "forgotten-shareholders/naisargik-agritech-india.html",
    "forgotten-shareholders/naturo-pest.html", "forgotten-shareholders/navakkarai-spinners.html",
    "forgotten-shareholders/pappilon-exports.html", "forgotten-shareholders/pashupati-cables.html",
    "forgotten-shareholders/patliputra-credit-securities.html", "forgotten-shareholders/premier-aqua-farms.html",
    "forgotten-shareholders/rajgarh-investments.html", "claim-assistance.html", "company-history-tracker.html",
    "corporate-action-calculator.html", "exchange-event-search.html", "forgotten-shareholder-search-guide.html",
    "forgotten-shares-inherited-family.html", "iepf-filing-index.html", "individual-wealth-finder.html",
    "investor-entitlement-checker.html", "old-physical-share-certificates.html", "old-shares-problem-solver.html",
    "pre-iepf-watchlist.html", "recovery-pathway.html", "recipient-verification.html",
    "sample-issuer-history-report.html", "unclaimed-assets.html", "unclaimed-dividend-delisting.html",
    "unclaimed-dividend-iepf-search.html", "company-name-change-merger-old-shares.html",
    "national-product-blueprint.html", "evidence-completion-audit-2026-12-18.html",
]
RETIRED = set(PAGES) - {"index.html", "partner.html", "forgotten-shareholders.html", "site-index.html"}
VIEWPORTS = [(360, 800), (390, 844), (768, 1024)]

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass

def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    failures, checks = [], 0
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for width, height in VIEWPORTS:
                page = browser.new_page(viewport={"width": width, "height": height})
                for relative in PAGES:
                    response = page.goto(f"{base}/{relative}", wait_until="domcontentloaded", timeout=20000)
                    checks += 1
                    if not response or response.status != 200:
                        failures.append(f"{width}px {relative}: HTTP {response.status if response else 'no response'}")
                        continue
                    metrics = page.evaluate("""() => ({
                      viewport: document.documentElement.clientWidth,
                      document: document.documentElement.scrollWidth,
                      body: document.body.scrollWidth,
                      viewportMeta: !!document.querySelector('meta[name="viewport"][content*="width=device-width"]')
                    })""")
                    if not metrics["viewportMeta"]:
                        failures.append(f"{width}px {relative}: missing responsive viewport meta")
                    if metrics["document"] > metrics["viewport"] + 2 or metrics["body"] > metrics["viewport"] + 2:
                        failures.append(f"{width}px {relative}: horizontal overflow {metrics}")
                    if relative in RETIRED:
                        robots = (page.locator('meta[name="robots"]').get_attribute("content") or "").lower()
                        canonical = page.locator('link[rel="canonical"]').get_attribute("href") or ""
                        if "noindex" not in robots:
                            failures.append(f"{width}px {relative}: retired page is not noindex")
                        if canonical != "https://ashubagri.github.io/Varta/partner.html":
                            failures.append(f"{width}px {relative}: unexpected canonical {canonical}")
                        if "This research is not offered as a public self-service tool." not in page.locator("h1").inner_text():
                            failures.append(f"{width}px {relative}: private-service boundary heading missing")
                        if "data/forgotten-shareholders/" in page.content():
                            failures.append(f"{width}px {relative}: public data path remains in page source")
                page.close()
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            page.goto(f"{base}/partner.html", wait_until="domcontentloaded")
            assert "Private Shareholder Research" in page.title()
            assert page.get_by_role("heading", name="Old shares, unpaid dividends or a company that changed its name?").count() == 1
            assert page.get_by_role("link", name="Start an enquiry on LinkedIn").count() == 1
            assert "agreed in writing" in page.locator("body").inner_text().lower()
            assert "do not send" in page.locator("body").inner_text().lower()
            page.goto(f"{base}/forgotten-shareholders.html", wait_until="domcontentloaded")
            assert page.locator('meta[name="robots"]').get_attribute("content") == "index,follow"
            assert page.get_by_role("link", name="Discuss private shareholder research").count() == 1
            page.goto(f"{base}/index.html", wait_until="domcontentloaded")
            assert "Private Shareholder Research" in page.title()
            assert "Forgotten shares?" in page.locator("h1").inner_text()
            browser.close()
    finally:
        server.shutdown()
    if failures:
        print("VARTA responsive/private-service checks failed:")
        print("\n".join(f"- {item}" for item in failures))
        return 1
    print(f"VARTA responsive/private-service checks passed: {checks} viewport/page combinations.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
