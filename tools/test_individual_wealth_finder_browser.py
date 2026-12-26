"""Real-browser privacy and functional acceptance tests for Individual Wealth Finder.

Uses synthetic sentinel values only. Verifies browser-local handling, fixed public
CSV requests, no URL/storage leakage, clear/no-result/error states and keyboard navigation, landmarks, live status, contrast and labels.
"""
from functools import partial
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread


ROOT = Path(__file__).resolve().parents[1]
PAGE = "individual-wealth-finder.html"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def main():
    # Imported at runtime because unittest discovers this file before the
    # workflow installs Playwright; only the dedicated browser step needs it.
    from playwright.sync_api import sync_playwright

    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(ROOT)))
    Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 390, "height": 844})
            requests = []
            page.on("request", lambda req: requests.append({
                "method": req.method, "url": req.url, "body": req.post_data or ""
            }))
            for width, height in [(360, 800), (390, 844), (768, 1024), (1280, 900), (1366, 900)]:
                page.set_viewport_size({"width": width, "height": height})
                response = page.goto(f"{base}/{PAGE}", wait_until="domcontentloaded")
                assert response and response.status == 200, f"Finder failed at {width}px"
                assert page.locator("h1").inner_text().strip() == "Individual Wealth Finder"
                assert page.locator("#language-guidance [lang='hi']").count() == 1, "Hindi Finder guidance missing"
                assert page.locator("#language-guidance [lang='mwr']").count() == 1, "Marwari Finder guidance missing"
                guidance_text = page.locator("#language-guidance").inner_text().lower()
                assert "पुराना शेयर प्रमाणपत्र" in guidance_text, "Hindi generic certificate guidance missing"
                assert "पुराणो शेयर प्रमाणपत्र" in guidance_text, "Marwari generic certificate guidance missing"
                assert "radico khaitan" not in guidance_text and "abhishek cements" not in guidance_text, "Case-specific shareholder example must not appear in public guidance"
                dimensions = page.evaluate("""() => ({
                  viewport: document.documentElement.clientWidth,
                  document: document.documentElement.scrollWidth,
                  body: document.body.scrollWidth
                })""")
                assert dimensions["document"] <= dimensions["viewport"] + 2, f"Horizontal overflow at {width}px: {dimensions}"
                assert dimensions["body"] <= dimensions["viewport"] + 2, f"Body overflow at {width}px: {dimensions}"

            # Exercise every synthetic scenario's optional clue fields in the actual UI.
            scenario_rows = json.loads((ROOT / "tools" / "fixtures" / "individual-wealth-finder-synthetic-scenarios.json").read_text(encoding="utf-8"))
            assert len(scenario_rows) == 14
            for scenario in scenario_rows:
                page.locator("#clear").click()
                clues = scenario["private_clues"]
                field_map = {
                    "holder": "holderName",
                    "family_name": "familyName",
                    "former_city": "oldAddress",
                    "company": "company",
                    "certificate_era": "certificateClue",
                }
                for clue_key, field_id in field_map.items():
                    if clue_key in clues:
                        page.locator(f"#{field_id}").fill(str(clues[clue_key]))
                relation = clues.get("family_relation", "unknown")
                if relation in ("father", "husband"):
                    page.locator("#familyRelation").select_option(relation)
                holding_map = {
                    "physical_certificate": "physical",
                    "possible_iepf_transfer": "iepf",
                    "possible_unpaid_dividend": "dividend",
                    "demat": "demat",
                }
                if clues.get("holding_type") in holding_map:
                    page.locator("#holdingType").select_option(holding_map[clues["holding_type"]])
                if clues.get("holder_status") == "deceased" or clues.get("relationship") == "synthetic_legal_heir":
                    page.locator("#holderStatus").select_option("deceased")
                elif clues.get("joint_holder_count"):
                    page.locator("#holderStatus").select_option("joint")
                for clue_key, field_id in field_map.items():
                    if clue_key in clues:
                        assert page.locator(f"#{field_id}").input_value() == str(clues[clue_key]), f"{scenario['id']} did not accept {clue_key}"

                # Assert that each fixture reaches the correct guided-search state.
                # Personal clues remain local; only the optional company clue can
                # select the public issuer-register search path.
                assert page.locator("#familyRelation").input_value() == relation, scenario["id"]
                expected_holding = holding_map.get(clues.get("holding_type"), "unknown")
                assert page.locator("#holdingType").input_value() == expected_holding, scenario["id"]
                expected_status = (
                    "deceased" if clues.get("holder_status") == "deceased" or
                    clues.get("relationship") == "synthetic_legal_heir"
                    else "joint" if clues.get("joint_holder_count") else "alive"
                )
                assert page.locator("#holderStatus").input_value() == expected_status, scenario["id"]

                page.locator("#find").click()
                if clues.get("company"):
                    page.wait_for_function(
                        """() => {
                          const s = document.querySelector('#resultSummary').textContent;
                          return s.includes('public issuer-level record(s) matched') ||
                                 s.includes('could not all be loaded');
                        }""",
                        timeout=60000,
                    )
                    summary = page.locator("#resultSummary").inner_text().lower()
                    assert "not transmitted or used for matching" in summary, scenario["id"]
                    assert "lead only" in summary, scenario["id"]
                else:
                    assert page.locator("#noResults").is_visible(), scenario["id"]
                    assert page.locator("#resultSummary").inner_text().startswith(
                        "No company clue entered."
                    ), scenario["id"]

                state = page.evaluate("""() => ({
                  url: location.href,
                  local: Object.keys(localStorage),
                  session: Object.keys(sessionStorage)
                })""")
                assert state["url"].split("?", 1)[0].endswith(f"/{PAGE}"), scenario["id"]
                assert state["local"] == [] and state["session"] == [], scenario["id"]
                for clue_key, clue_value in clues.items():
                    if clue_key == "company" or not isinstance(clue_value, str):
                        continue
                    for request in requests:
                        assert clue_value.lower() not in request["url"].lower(), (
                            f"{scenario['id']} leaked {clue_key} into URL: {request['url']}"
                        )
                        assert clue_value.lower() not in request["body"].lower(), (
                            f"{scenario['id']} leaked {clue_key} into request body"
                        )
            page.locator("#clear").click()

            # Basic accessible structure: every form control has an associated label,
            # and primary actions expose readable names.
            for control in ["holderName", "nameVariants", "familyRelation", "familyName", "oldAddress", "company", "certificateClue", "holdingType", "holderStatus"]:
                assert page.locator(f'label[for="{control}"]').count() == 1, f"Missing label for {control}"
            assert page.get_by_role("button", name="Find public company evidence and next steps").count() == 1
            assert page.get_by_role("button", name="Clear clues").count() == 1

            # Reset focus after the preceding form interactions so the first Tab
            # is measured from a fresh document, not from the last clicked control.
            page.reload(wait_until="domcontentloaded")

            # Keyboard navigation, landmarks, live status and contrast checks.
            assert page.locator("a.skip-link").inner_text() == "Skip to main content"
            assert page.locator("main#main-content").count() == 1
            assert page.locator('nav[aria-label="Primary navigation"]').count() == 1
            page.keyboard.press("Tab")
            assert page.evaluate("document.activeElement.classList.contains('skip-link')"), "Skip link is not first in keyboard order"
            focus = page.locator(".skip-link").evaluate("(el) => ({outline:getComputedStyle(el).outlineStyle, width:getComputedStyle(el).outlineWidth})")
            assert focus["outline"] != "none" and focus["width"] != "0px", f"Skip link focus indicator missing: {focus}"
            page.keyboard.press("Enter")
            assert page.evaluate("document.activeElement.id") == "main-content", "Skip link does not reach main content"
            assert page.locator("#privacyStatus").get_attribute("aria-live") == "polite"
            assert page.locator("#resultSummary").get_attribute("aria-live") == "polite"

            # Distinct recovery categories must remain visible and route to the
            # responsible official channel; these are guidance tests, not claims
            # that VARTA can inspect private investor records.
            recovery_guidance = page.locator("body").inner_text().lower()
            required_routes = [
                "shares still with issuer / rta",
                "unpaid dividend still with issuer",
                "iepf-transferred amount or shares",
                "suspense / unclaimed account",
                "demat holding / corporate-action credit",
                "joint holder or deceased holder",
                "official iepfa search facility",
                "common landing portal",
                "depository participant",
            ]
            for route_label in required_routes:
                assert route_label in recovery_guidance, f"Missing distinct recovery route: {route_label}"
            assert "legal-heir" in recovery_guidance or "legal heir" in recovery_guidance, "Deceased-holder/legal-heir route is not explained"
            assert "folio" in recovery_guidance and "physical" in recovery_guidance, "Physical folio route is not explained"
            contrast = page.evaluate("""() => {
              const ratio = (a,b) => {
                const rgb = s => s.match(/[\\d.]+/g).slice(0,3).map(Number).map(v => {
                  v/=255; return v<=0.04045 ? v/12.92 : ((v+0.055)/1.055)**2.4;
                });
                const [r1,g1,b1]=rgb(a),[r2,g2,b2]=rgb(b);
                const l1=.2126*r1+.7152*g1+.0722*b1,l2=.2126*r2+.7152*g2+.0722*b2;
                return (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);
              };
              const style = selector => getComputedStyle(document.querySelector(selector));
              const text=style(".iwf p"), muted=style(".iwf .muted"), button=style("#find");
              return {
                bodyText:ratio(text.color,"rgb(255, 255, 255)"),
                mutedText:ratio(muted.color,"rgb(255, 255, 255)"),
                buttonText:ratio(button.color,button.backgroundColor)
              };
            }""")
            assert contrast["bodyText"] >= 4.5, f"Body text contrast below WCAG AA: {contrast}"
            assert contrast["mutedText"] >= 4.5, f"Muted text contrast below WCAG AA: {contrast}"
            assert contrast["buttonText"] >= 4.5, f"Button contrast below WCAG AA: {contrast}"


            sentinel_values = {
                "holderName": "SYNTHETIC HOLDER PRIVACY 839201",
                "nameVariants": "SYNTHETIC HOLDER VARIANT 839205",
                "familyName": "SYNTHETIC FAMILY PRIVACY 839202",
                "oldAddress": "SYNTHETIC ADDRESS PRIVACY 839203",
                "company": "SYNTHETIC ISSUER PRIVACY 839207",
                "certificateClue": "SYNTHETIC CERTIFICATE DESCRIPTION 839206",
            }
            for field, value in sentinel_values.items():
                page.locator(f"#{field}").fill(value)
            page.locator("#familyRelation").select_option("father")
            page.locator("#holdingType").select_option("demat")
            page.locator("#holderStatus").select_option("deceased")
            sentinel_values["familyRelation"] = "father"
            sentinel_values["holdingType"] = "demat"
            sentinel_values["holderStatus"] = "deceased"
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#resultSummary').textContent.includes('record(s) matched') || document.querySelector('#resultSummary').textContent.includes('could not all be loaded')", timeout=30000)
            assert not page.locator("#resultsPanel").is_hidden()
            assert "not transmitted or used for matching" in page.locator("#resultSummary").inner_text().lower()

            state = page.evaluate("""() => ({
              url: location.href,
              local: Object.keys(localStorage),
              session: Object.keys(sessionStorage),
              cookies: document.cookie
            })""")
            assert state["url"].split("#", 1)[0] == f"{base}/{PAGE}", f"Search values altered URL: {state['url']}"
            assert state["url"].split("#", 1)[1:] in ([], ["main-content"]), f"Unexpected URL fragment: {state['url']}"
            assert state["local"] == [] and state["session"] == [], f"Unexpected browser storage: {state}"
            assert not state["cookies"], f"Unexpected cookies: {state['cookies']}"
            all_requests = requests[:]
            for request in all_requests:
                assert request["method"] in ("GET", "HEAD"), f"Non-read request: {request}"
                assert not request["body"], f"Request body transmitted: {request}"
                for sentinel in sentinel_values.values():
                    assert sentinel.lower() not in request["url"].lower(), f"Private clue leaked in URL: {request}"
                    assert sentinel.lower() not in request["body"].lower(), f"Private clue leaked in body: {request}"
                assert "?" not in request["url"], f"Unexpected query string in request: {request['url']}"
            csv_requests = [r for r in all_requests if ".csv" in r["url"]]
            assert csv_requests, "No fixed public CSV sources were requested"
            assert all("/data/forgotten-shareholders/" in r["url"] for r in csv_requests), csv_requests

            # A deliberately impossible company name must produce an honest no-match state.
            page.locator("#company").fill("NO SUCH SYNTHETIC ISSUER 839204")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#noResults').hidden === false", timeout=30000)
            assert "does not mean that shares or dividends do not exist" in page.locator("#noResults").inner_text()

            # Normalised company-name matching accepts punctuation and legal-suffix variants.
            page.locator("#company").fill("Akshar-Spintex Limited")
            page.locator("#find").click()
            page.wait_for_function("(needle) => document.querySelector('#results').innerText.toLowerCase().includes(needle)", arg="akshar spintex", timeout=30000)
            assert "akshar spintex" in page.locator("#results").inner_text().lower()

            # Former legal name must find the issuer's successor record.
            page.locator("#company").fill("Suven Pharmaceuticals Limited")
            page.locator("#find").click()
            page.wait_for_function("(needle) => document.querySelector('#results').innerText.toLowerCase().includes(needle)", arg="cohance lifesciences", timeout=30000)
            assert "cohance lifesciences" in page.locator("#results").inner_text().lower()

            # Historical aliases from the separate evidence register must be searchable and remain source-labelled.
            page.locator("#company").fill("Interactive Financial Services Limited")
            page.locator("#find").click()
            page.wait_for_function("(needle) => document.querySelector('#results').innerText.toLowerCase().includes(needle)", arg="ideaum technologies limited", timeout=30000)
            alias_result = page.locator("#results").inner_text().lower()
            assert "ideaum technologies limited" in alias_result
            assert "provisional" in alias_result

            # Primary-source historical legal names must resolve to the current issuer.
            for old_name, current_name in [
                ("The Associated Cement Companies Limited", "ACC Limited"),
                ("The Birla Jute Manufacturing Company Limited", "Birla Corporation Limited"),
                ("Infosys Technologies Limited", "Infosys Limited"),
                ("Infosys Consultants Private Limited", "Infosys Limited"),
            ]:
                page.locator("#company").fill(old_name)
                page.locator("#find").click()
                page.wait_for_function("(needle) => document.querySelector('#results').innerText.toLowerCase().includes(needle)", arg=current_name.lower(), timeout=30000)
                results_text = page.locator("#results").inner_text().lower()
                assert current_name.lower() in results_text, f"Historical name did not resolve: {old_name}"

            # The latest supplemental issuers must resolve from the public issuer evidence.
            for company, expected, source_title in [
                ("ACC Limited", "seven dividend periods", "ACC Limited Annual Report 2025-26"),
                ("Birla Corporation Limited", "34,14,704.55", "Birla Corporation Limited Annual Report 2025-26"),
                ("Infosys Limited", "14,35,117", "Infosys Limited Integrated Annual Report 2025-26"),
            ]:
                page.locator("#company").fill(company)
                page.locator("#find").click()
                page.wait_for_function("(needle) => document.querySelector('#results').innerText.toLowerCase().includes(needle)", arg=expected.lower(), timeout=30000)
                results_text = page.locator("#results").inner_text().lower()
                assert expected in results_text, f"Missing expected evidence for {company}: {results_text}"
                assert source_title.lower() in results_text, f"Missing source title for {company}"
                assert "open supporting source" in results_text, f"Missing source link for {company}"

            # IEPF workqueue results should expose the issuer's primary annual report, not only the MCA portal.
            page.locator("#company").fill("Apollo Hospitals Enterprise Limited")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#results a[href*=\"AR_30122_APOLLOHOSP\"]') !== null", timeout=30000)
            assert page.locator('#results a[href*="AR_30122_APOLLOHOSP"]').count() >= 1, "Primary Apollo annual report link missing from IEPF results"

            # A full legal suffix must not collapse a private company into a public-company name.
            page.locator("#company").fill("Akshar Spintex Private Limited")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#noResults').hidden === false", timeout=30000)
            assert "akshar spintex" not in page.locator("#results").inner_text().lower()

            # Live coverage disclosure is generated from the five registers actually loaded.
            assert page.locator("#coveragePanel").is_visible(), "Coverage panel did not appear after a successful search"
            assert page.locator("#coverageRows tr").count() == 39, "Coverage must report each of the 39 loaded registers"
            assert "coverage denominator: not available" in page.locator("#coveragePanel").inner_text().lower()
            assert "no nationwide company/investor denominator is available" in page.locator("#coverageSummary").inner_text().lower()
            assert "39 of 39 public registers loaded" in page.locator("#coverageSummary").inner_text().lower(), "Not all public source registers loaded"

            # Non-issuer fields such as action type must not be treated as company-name matches.
            page.locator("#company").fill("Bonus Issue")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#resultSummary').textContent.startsWith('0 public issuer-level record(s)')", timeout=30000)
            assert page.locator("#noResults").is_visible(), "A corporate-action label was incorrectly treated as an issuer name"

            # A hostile javascript: source URL in a synthetic issuer CSV must be withheld.
            malicious_csv = (
                "record_id,issuer_name,record_type,financial_year,disclosure_date,dividend_year_or_period,"
                "unpaid_amount,amount_unit,transfer_due_date,security_or_share_note,evidence_status,"
                "source_title,source_url,review_note\n"
                "SYN-URL-01,Synthetic Link Safety Limited,Pre-transfer notice,2026-27,2026-12-20,,,,"
                "Synthetic issuer notice,Partial,Synthetic URL safety fixture,javascript:alert(1),Synthetic-only test\n"
            )
            page.route("**/issuer-dividend-disclosures.csv", lambda route: route.fulfill(
                status=200, content_type="text/csv", body=malicious_csv
            ))
            page.locator("#company").fill("Synthetic Link Safety Limited")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#results').innerText.includes('Synthetic Link Safety Limited')", timeout=30000)
            assert page.locator('#results a[href^="javascript:"]').count() == 0, "Unsafe javascript: evidence URL was rendered as a link"
            assert "not a valid HTTPS URL" in page.locator("#results").inner_text(), "Unsafe source URL was not explicitly withheld"

            # Two synthetic companies with the same display name but distinct CINs must remain separate.
            duplicate_csv = (
                "record_id,issuer_name,record_type,financial_year,disclosure_date,dividend_year_or_period,"
                "unpaid_amount,amount_unit,transfer_due_date,security_or_share_note,evidence_status,"
                "source_title,source_url,review_note,cin\n"
                "SYN-DUP-01,Synthetic Duplicate Issuer 839205 Limited,Unpaid dividend notice,2025-26,2026-05-31,"
                "2025-26,1000,INR,2026-09-30,Issuer record A,Unverified,Synthetic notice A,https://example.com/a,"
                "Separate synthetic legal entity A,L12345MH2020PLC000001\n"
                "SYN-DUP-02,Synthetic Duplicate Issuer 839205 Limited,IEPF transfer notice,2025-26,2026-06-30,"
                "2025-26,2000,INR,2026-10-31,Issuer record B,Conflicting,Synthetic notice B,https://example.com/b,"
                "Separate synthetic legal entity B,L54321DL2021PLC000002\n"
            )
            page.route("**/issuer-dividend-disclosures.csv", lambda route: route.fulfill(
                status=200, content_type="text/csv", body=duplicate_csv
            ))
            page.locator("#company").fill("Synthetic Duplicate Issuer 839205 Limited")
            page.locator("#find").click()
            page.wait_for_function("document.querySelectorAll('#results article.result').length === 2", timeout=30000)
            duplicate_text = page.locator("#results").inner_text()
            assert "L12345MH2020PLC000001" in duplicate_text and "L54321DL2021PLC000002" in duplicate_text
            assert "Multiple distinct issuer identities appear" in page.locator("#resultSummary").inner_text()
            normalised_duplicate_text = " ".join(duplicate_text.split())
            assert "Evidence status: Unresolved" in normalised_duplicate_text
            assert "source status: Unverified" in normalised_duplicate_text
            for request in requests:
                assert "synthetic duplicate issuer 839205" not in request["url"].lower()
                assert "synthetic duplicate issuer 839205" not in request["body"].lower()

            # The public guidance must remain generic and must not embed a real claimant's case narrative.
            guidance_text = page.locator("#language-guidance").inner_text().lower()
            assert "radico khaitan" not in guidance_text and "abhishek cements" not in guidance_text

            # Evidence navigator filters by research track and status without merging distinct issuers.
            page.locator("#evidenceTrack").select_option("dividends-iepf")
            page.locator("#evidenceStatus").select_option("Conflicting")
            assert page.locator("#results article.result").count() == 1
            assert "Showing 1–1 of 1 filtered evidence records" in page.locator("#evidencePageStatus").inner_text()
            page.locator("#evidenceTrack").select_option("all")
            page.locator("#evidenceStatus").select_option("all")
            assert page.locator("#results article.result").count() == 2

            # More than one page of evidence must be reachable; export contains public evidence only.
            pagination_csv = (
                "record_id,issuer_name,record_type,financial_year,disclosure_date,dividend_year_or_period,"
                "unpaid_amount,amount_unit,transfer_due_date,security_or_share_note,evidence_status,"
                "source_title,source_url,review_note,cin\\n"
                + "".join(
                    f"PAG-{i:02d},Synthetic Pagination Issuer 839299 Limited,Public dividend disclosure,2025-26,"
                    f"2026-06-30,2025-26,1000,INR,2026-09-30,Public issuer record {i},Partial,"
                    f"Synthetic pagination source,https://example.com/source-{i},Synthetic public record,"
                    f"L12345MH2020PLC000001\\n"
                    for i in range(1, 26)
                )
            )
            page.route("**/issuer-dividend-disclosures.csv", lambda route: route.fulfill(
                status=200, content_type="text/csv", body=pagination_csv
            ))
            page.locator("#company").fill("Synthetic Pagination Issuer 839299 Limited")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#resultSummary').textContent.includes('25 public issuer-level record(s) matched')", timeout=30000)
            assert page.locator("#results article.result").count() == 20, "First page must show 20 records"
            assert "1–20 of 25" in page.locator("#evidencePageStatus").inner_text()
            assert not page.locator("#evidencePageNext").is_disabled()
            page.locator("#evidencePageNext").click()
            assert page.locator("#results article.result").count() == 5, "Second page must expose the remaining five records"
            assert "21–25 of 25" in page.locator("#evidencePageStatus").inner_text()
            with page.expect_download() as download_info:
                page.locator("#exportEvidence").click()
            evidence_download = download_info.value
            with open(evidence_download.path(), encoding="utf-8-sig") as evidence_file:
                evidence_csv = evidence_file.read()
            assert evidence_csv.count("\\n") == 26, "Evidence worksheet must include all 25 matched public rows"
            for sentinel in sentinel_values.values():
                assert sentinel.lower() not in evidence_csv.lower(), f"Private clue exported: {sentinel}"
            assert "Synthetic Pagination Issuer 839299 Limited" in evidence_csv
            assert "https://example.com/source-1" in evidence_csv
            # Clear removes all clue values and closes the results panel.
            page.locator("#clear").click()
            for field in sentinel_values:
                expected_value = {"familyRelation": "unknown", "holdingType": "unknown", "holderStatus": "alive"}.get(field, "")
                assert page.locator(f"#{field}").input_value() == expected_value, f"Clear did not reset {field}"
            assert page.locator("#resultsPanel").is_hidden()
            assert page.locator("#privacyStatus").inner_text().startswith("Clues cleared")

            # Network failure must produce a usable message, not a blank or false success.
            page.route("**/issuer-dividend-disclosures.csv", lambda route: route.abort())
            page.locator("#company").fill("SYNTHETIC NETWORK FAILURE ISSUER")
            page.locator("#find").click()
            page.wait_for_function("document.querySelector('#resultSummary').textContent.includes('register(s) were unavailable')", timeout=30000)
            assert "coverage is partial" in page.locator("#resultSummary").inner_text().lower()
            assert "38 of 39 public registers loaded" in page.locator("#coverageSummary").inner_text().lower()
            assert page.locator("#coveragePanel").is_visible()
            assert "unavailable" in page.locator("#coverageRows").inner_text().lower()
            # The IEPF index page must expose live counts, a keyboard skip link and a named data table.
            for width in (360, 768):
                page.set_viewport_size({"width": width, "height": 844})
                response = page.goto(f"{base}/iepf-filing-index.html", wait_until="domcontentloaded")
                assert response and response.status == 200
                page.wait_for_function("document.querySelector('#issuerRows').textContent.trim() === '164'", timeout=30000)
                assert page.locator("#issuerCount").inner_text() == "82"
                assert page.locator("#issuerRowsText").inner_text() == "164"
                assert page.locator("#iepf2ChecksText").inner_text() == "82"
                assert page.locator("#verifiedForms").inner_text() == "0"
                assert "23 dated public issuer disclosure(s) shown." in page.locator("#disclosureCount").inner_text()
                assert page.locator("#count").get_attribute("role") == "status"
                assert page.locator("table caption").inner_text() == "Issuer-level IEPF filing research workqueue"
                assert page.get_by_role("navigation", name="Primary navigation").count() == 1
                dimensions = page.evaluate("({viewport:document.documentElement.clientWidth,document:document.documentElement.scrollWidth})")
                assert dimensions["document"] <= dimensions["viewport"] + 2, f"IEPF index horizontal overflow at {width}px: {dimensions}"
                page.keyboard.press("Tab")
                assert page.evaluate("document.activeElement.classList.contains('skip-link')"), "IEPF index skip link is not first keyboard stop"
                focus = page.locator(".skip-link").evaluate("(el) => ({outline:getComputedStyle(el).outlineStyle,width:getComputedStyle(el).outlineWidth})")
                assert focus["outline"] != "none" and focus["width"] != "0px", f"IEPF index skip link focus indicator missing: {focus}"
                page.keyboard.press("Enter")
                assert page.evaluate("document.activeElement.id") == "main-content", "IEPF index skip link does not reach main content"
            browser.close()
    finally:
        server.shutdown()

    print("PASS: Individual Wealth Finder privacy, five responsive widths, 39 source registers, duplicate-name separation, unsafe-link rejection, partial-source errors, no-result, clear and keyboard/contrast checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
