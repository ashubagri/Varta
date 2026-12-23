"""Live, post-deployment browser acceptance for the Individual Wealth Finder.

Runs only against the published GitHub Pages site, after the Pages deployment
workflow succeeds. Uses synthetic clues only and never submits personal data.
"""
import os

BASE = os.environ.get("VARTA_BASE_URL", "https://ashubagri.github.io/Varta").rstrip("/")
ENTRY = f"{BASE}/forgotten-shareholders.html"
FINDER = f"{BASE}/individual-wealth-finder.html"


def main():
    # unittest discovery imports every test_*.py before Playwright is installed.
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        requests = []
        page.on("request", lambda req: requests.append({
            "method": req.method,
            "url": req.url,
            "body": req.post_data or "",
        }))
        try:
            for width, height in [(390, 844), (1366, 900)]:
                page.set_viewport_size({"width": width, "height": height})
                response = page.goto(ENTRY, wait_until="domcontentloaded")
                assert response and response.status == 200, f"Entry page HTTP failure at {width}px"
                assert page.locator("h1").inner_text().strip() == "India's Forgotten Shareholders"
                link = page.locator('a[href="individual-wealth-finder.html"]').first
                assert link.count() == 1, "Finder entry link is missing"
                link.click()
                page.wait_for_url(FINDER)
                assert page.locator("h1").inner_text().strip() == "Individual Wealth Finder"
                assert page.locator("main#main-content").count() == 1
                assert page.locator('nav[aria-label="Primary navigation"]').count() == 1
                assert page.locator("#language-guidance [lang='hi']").count() == 1
                assert page.locator("#language-guidance [lang='mwr']").count() == 1
                assert "not saved, sent to varta" in page.locator(".safe").inner_text().lower()
                assert page.locator('a[href="forgotten-shareholders.html"]').count() >= 1
                dimensions = page.evaluate("""() => ({
                    viewport: document.documentElement.clientWidth,
                    document: document.documentElement.scrollWidth,
                    body: document.body.scrollWidth
                })""")
                assert dimensions["document"] <= dimensions["viewport"] + 2, (
                    f"Horizontal overflow at {width}px: {dimensions}"
                )
                assert dimensions["body"] <= dimensions["viewport"] + 2, (
                    f"Body overflow at {width}px: {dimensions}"
                )
                for href in [
                    "https://iepfa.gov.in/login",
                    "https://www.unclaimedassetsportal.in",
                    "https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html",
                ]:
                    assert page.locator(f'a[href="{href}"]').count() >= 1, (
                        f"Official search hand-off missing: {href}"
                    )

            # Submit only synthetic non-identifying test values. The public
            # issuer registers may be read, but private clues must stay local.
            sentinels = [
                "SYNTHETIC LIVE HOLDER 839201",
                "SYNTHETIC LIVE FAMILY 839202",
                "SYNTHETIC LIVE ADDRESS 839203",
            ]
            page.locator("#holderName").fill(sentinels[0])
            page.locator("#familyName").fill(sentinels[1])
            page.locator("#oldAddress").fill(sentinels[2])
            page.locator("#familyRelation").select_option("father")
            page.locator("#company").fill("RADICO KHAITAN")
            page.locator("#find").click()
            page.wait_for_function(
                """() => {
                    const s = document.querySelector('#resultSummary').textContent;
                    return s.includes('record(s) matched') ||
                           s.includes('could not all be loaded');
                }""",
                timeout=45000,
            )
            assert not page.locator("#resultsPanel").is_hidden()
            assert "not transmitted or used for matching" in (
                page.locator("#resultSummary").inner_text().lower()
            )
            state = page.evaluate("""() => ({
                url: location.href,
                local: Object.keys(localStorage),
                session: Object.keys(sessionStorage),
                cookies: document.cookie
            })""")
            assert state["url"] == FINDER, f"Private clue changed URL: {state['url']}"
            assert state["local"] == [] and state["session"] == [], (
                f"Unexpected browser storage: {state}"
            )
            assert not state["cookies"], f"Unexpected cookies: {state['cookies']}"
            for request in requests:
                assert request["method"] in ("GET", "HEAD"), request
                assert not request["body"], request
                for sentinel in sentinels:
                    assert sentinel.lower() not in request["url"].lower(), (
                        f"Private clue leaked into request URL: {request['url']}"
                    )
                    assert sentinel.lower() not in request["body"].lower(), (
                        "Private clue leaked into request body"
                    )

            page.locator("#clear").click()

            # Regression journey: two different historical CSE issuers must not
            # collapse into one internal identity. Only public company names are used.
            page.locator("#company").fill("BLUE DIAMOND SECURITIES AND FINANCE LTD")
            page.locator("#find").click()
            page.wait_for_function(
                """() => {
                    const s = document.querySelector('#resultSummary').textContent;
                    return s.includes('record(s) matched') ||
                           s.includes('could not all be loaded');
                }""",
                timeout=45000,
            )
            blue_results = page.locator("#results").inner_text().upper()
            assert "BLUE DIAMOND" in blue_results, "Blue Diamond public issuer evidence did not appear"
            assert "BHUVAN TRIPURA" not in blue_results, (
                "False-positive regression: Bhuvan Tripura evidence is attached to Blue Diamond"
            )
            assert "CSE 12083" in blue_results, "Blue Diamond CSE scrip 12083 missing from evidence"
            assert "INE454C01017" in blue_results, "Blue Diamond SEBI ISIN evidence missing"
            assert "A COMPANY-NAME MATCH IS A LEAD ONLY" in (
                page.locator("#resultSummary").inner_text().upper()
            )

            page.locator("#clear").click()
            page.locator("#company").fill("BHUVAN TRIPURA INDUSTRIES LTD")
            page.locator("#find").click()
            page.wait_for_function(
                """() => {
                    const s = document.querySelector('#resultSummary').textContent;
                    return s.includes('record(s) matched') ||
                           s.includes('could not all be loaded');
                }""",
                timeout=45000,
            )
            bhuvan_results = page.locator("#results").inner_text().upper()
            assert "BHUVAN TRIPURA" in bhuvan_results, "Bhuvan Tripura public issuer evidence did not appear"
            assert "BLUE DIAMOND" not in bhuvan_results, (
                "False-positive regression: Blue Diamond evidence is attached to Bhuvan Tripura"
            )
            assert "CSE 12053" in bhuvan_results, "Bhuvan Tripura CSE scrip 12053 missing from evidence"
            page.locator("#clear").click()
            for field in ["holderName", "familyName", "oldAddress", "company"]:
                assert page.locator(f"#{field}").input_value() == "", (
                    f"Clear did not reset {field}"
                )
            assert page.locator("#resultsPanel").is_hidden()
            print(
                "PASS: live Forgotten Shareholders -> Individual Wealth Finder click-through; "
                "390px mobile and 1366px desktop layout; official links; Hindi/Marwari; "
                "synthetic clue privacy; no URL/storage/cookie/network leakage; clear/reset."
            )
        finally:
            browser.close()


if __name__ == "__main__":
    main()
