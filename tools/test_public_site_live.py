"""Live browser checks for VARTA's public, non-sensitive enquiry journey."""
import os
from playwright.sync_api import sync_playwright

BASE = os.environ.get("VARTA_BASE_URL", "https://ashubagri.github.io/Varta").rstrip("/")
EXPECTED = {
    "/": ["Forgotten shares", "Unclaimed dividends", "Private historical shareholder research"],
    "/partner.html": ["Old shares", "Start an enquiry on LinkedIn", "Protect your information", "no document is needed for an initial enquiry", "does not file IEPF claims"],
    "/forgotten-shareholders.html": ["Private research, not a public self-service database", "does not prove personal ownership"],
}

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        failures = []
        for width, height, label in [(1440, 1000, "desktop"), (390, 844, "mobile"), (768, 1024, "tablet")]:
            page = browser.new_page(viewport={"width": width, "height": height})
            for path, phrases in EXPECTED.items():
                response = page.goto(BASE + path, wait_until="domcontentloaded", timeout=60000)
                if response is None or response.status != 200:
                    failures.append(f"{label} {path}: HTTP {response.status if response else 'no response'}")
                    continue
                page.locator("main").wait_for(timeout=10000)
                text = " ".join(page.locator("body").inner_text().split()).lower()
                for phrase in phrases:
                    if phrase.lower() not in text:
                        failures.append(f"{label} {path}: missing expected text {phrase!r}")
                if not page.locator("a.skip-link").count():
                    failures.append(f"{label} {path}: missing skip link")
                if not page.locator("main h1").count():
                    failures.append(f"{label} {path}: missing main heading")
                if path == "/partner.html":
                    if page.locator("input, textarea, select, form").count():
                        failures.append(f"{label} {path}: unexpected public data intake form")
                    for forbidden in ["mailto:", "tel:", "wa.me"]:
                        if page.locator(f'a[href*="{forbidden}"]').count():
                            failures.append(f"{label} {path}: unexpected contact route {forbidden}")
                overflow = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth")
                if overflow:
                    failures.append(f"{label} {path}: horizontal viewport overflow")
            page.close()
        browser.close()
        if failures:
            raise SystemExit("\n".join(failures))
        print("PASS: homepage, partner enquiry and forgotten-shareholders pages returned HTTP 200 and passed desktop/tablet/mobile content, privacy-boundary, landmark and overflow checks.")

if __name__ == "__main__":
    main()
