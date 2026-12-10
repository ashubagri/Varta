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
