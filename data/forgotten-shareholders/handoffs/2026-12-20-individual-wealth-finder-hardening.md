# Individual Wealth Finder completion hardening — 20 December 2026

## Authoritative repository checkpoint
- Repository: `ashubagri/Varta`
- Main SHA at branch creation and last pre-edit re-fetch: `26fbc9b875f91f9831d1fde2ba8b5fa272523ddc`
- Branch: `iwf-completion-hardening-20261220-1015`
- Current branch head before this checkpoint update: `e6e1f08531a5c9d2bba3f389cb3c8a7810355825`.
- No force-push; no main files overwritten.

## Sole scope
This batch advances only the Individual Wealth Finder acceptance criteria. No unrelated VARTA feature, case study, research stream, automation or cosmetic work is part of this batch.

## Public issuer/source registers included
At the base-main snapshot, the Finder now loads 39 fixed CSV registers containing 2,821 rows in total (2,731 issuer evidence/workqueue/candidate rows plus 90 source-access, exchange-coverage and RTA-provider rows) (row counts: 46 dividend disclosures; 23 public IEPF disclosures; 7 corporate-action records; 10 company-name/successor events; 32 company-history events; 84 company-identity alias candidates; 13 primary-source alias evidence records; 115 issuer identity evidence rows; 114 issuer/security identity rows; 63 historical listing rows; 155 delisting/lifecycle rows; 164 IEPF issuer/form workqueue rows; 18 issuer IEPF evidence rows; 352 issuer-year coverage rows; 71 RTA routing research rows; 5 issuer/RTA service-route rows; 136 issuer verification rows; 10 national source coverage rows; 52 official data-access rows). These are mixed issuer-level evidence, candidate aliases, workqueue and source-access rows—not 1,470 verified issuers, investor records or claims. The four meta-registers (regional exchange directory, national source coverage, official data-access classification and public RTA provider directory) are displayed in coverage but are not used for company-name matching. The live UI computes counts from the actual loaded files and marks each register Loaded or Unavailable. The additional sources include raw BSE 2017/2023 delisting notices, CSE 217-company delisting and OGD crosswalks, NSE delisting/scheme indexes, SEBI 1999 notice/debarment records, MCA OGD company-master candidates, Lok Sabha 2000 crosswalks, and issuer/RTA mandate evidence.

## Files changed
1. `individual-wealth-finder.html`
   - Replaced broad substring/token matching over action labels and detail fields with issuer-name-only matching.
   - Preserves Private Limited vs Limited boundary.
   - Returns a human-readable match rationale (exact, normalized, or distinctive-token match).
   - Rejects unsafe external evidence URLs: HTTPS only, no embedded credentials, no non-standard port, and no localhost target.
   - Adds per-register live row counts, distinct issuer-label counts and latest available source/review date.
   - States explicitly that no nationwide denominator is available and restricted investor-wise data is not searched.
   - Shows source publisher/evidence class, publication date, source vintage, retrieval/review date, source locator and VARTA row number when available.
   - Clarifies official MCA/IEPFA route separation, legacy MCA search help, Nodal Officer directory, current IEPF-5 claimant guide, and distinct physical/issuer-dividend/IEPF/suspense/demat/joint/deceased paths.
2. `tools/test_individual_wealth_finder.py`
   - Adds static acceptance tests for issuer-only match scope, HTTPS source URL validation, live coverage disclosure and official route distinctions.
3. `tools/test_individual_wealth_finder_browser.py`
   - Adds browser tests for five-register coverage display, non-issuer action-label false-positive prevention and rejection of a synthetic `javascript:` source URL.
4. `data/forgotten-shareholders/research/individual-wealth-finder-privacy-model.md` — static-browser privacy threat model, data minimisation, consent, encryption/access-control requirements, retention/deletion and audit safeguards.
5. This handoff document.

## Privacy invariants
- Personal clues remain browser-tab-only and are not transmitted, persisted, placed in URLs, or added to analytics. The UI includes optional name variants, an explicit father/husband relationship selector, and a non-identifying certificate description; full folio/DP/certificate/distinctive-number identifiers are not requested.
- Public CSVs remain issuer-level only.
- No PAN, Aadhaar, OTP, bank data, folios, DP/client IDs, certificate images, signatures or investor-wise restricted filing rows are added.
- No CAPTCHA, login or access-control bypass is attempted.
- A missing public match is not evidence that a holding does not exist.

## Official-source refresh for route guidance
- MCA IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html (retrieved 2026-12-20).
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html (retrieved 2026-12-20).
- MCA IEPF-5 claimant FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html (retrieved 2026-12-20).
- MCA legacy investor search help: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45 (retrieved 2026-12-20; explicitly labelled legacy, not assumed to be current UI).
- MCA Nodal Officer directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html (retrieved 2026-12-20).
- IEPFA portal: https://www.iepf.gov.in/content/iepf/global/master/Home/Home.html (retrieved 2026-12-20).
- NSDL guide: https://nsdl.com/an-investors-guide-to-claim-unclaimed-shares-and-dividends (retrieved 2026-12-20).

## Validation state
- First browser run on the initial PR head: 159 Python unit tests passed; HTML/local-link and sitemap checks passed; 87 responsive checks across 29 pages and 3 widths passed. The first Finder browser run exposed an asynchronous test race while asserting a no-result state; the test now waits for the completed zero-result summary. The product search logic was not relaxed. A later browser test also exposed a five-register assumption; the Finder now includes 19 relevant public issuer/source registers and partial-source loading is explicitly tested.

Existing main push checks at base SHA `26fbc9b875f91f9831d1fde2ba8b5fa272523ddc`: VARTA site checks and GitLab mirror completed successfully.
- First browser run: Python suite passed (159 tests), site/link/sitemap checks passed, and 87 responsive checks across 29 pages passed. Finder browser suite exposed a test synchronization race: it asserted the no-result state while the async search was still pending. The test now waits for the completed zero-result summary; this is a test correction, not a relaxation of the expected no-match behavior. The updated branch run is pending.
- Required next checks: full `python -m unittest discover -s tools -p 'test_*.py'`, site/link/sitemap validation, Playwright browser suite, 360/390/768/1280/1366px mobile, tablet and desktop responsive checks, privacy network inspection, then Pages deployment and live URL verification.
- No completion claim is made until all checks pass.

## Latest file and workflow checkpoint
- Latest changed files: `individual-wealth-finder.html`, `tools/test_individual_wealth_finder.py`, `tools/test_individual_wealth_finder_browser.py`, `data/forgotten-shareholders/research/individual-wealth-finder-privacy-model.md`, and this handoff.
- Latest-head site-check run: [50584832036](https://github.com/ashubagri/Varta/actions/runs/50584832036) — success.
- Python unittest discovery: **161 tests passed**. Evidence status normalization distinguishes Verified, Partial, Unresolved, Conflicting, Restricted / inaccessible and Not checked; Unverified cannot be promoted to Verified.
- HTML/local-link validation and XML sitemap validation: passed.
- Site-wide responsive smoke: **87 page/viewport checks across 29 pages and 3 widths**; nine recovery journeys smoke-tested.
- Individual Wealth Finder Playwright: passed at **360, 390, 768, 1280 and 1366 px**; all **39 source registers loaded**; duplicate-name/CIN separation, HTTPS-only URL safety, hostile `javascript:` rejection, partial-source failure, no-result, clear, local-only personal clues, keyboard navigation, labels and WCAG AA contrast checks passed.
- PR/CodeQL workflow [50584827537](https://github.com/ashubagri/Varta/actions/runs/50584827537): success.
- GitLab mirror [50584827328](https://github.com/ashubagri/Varta/actions/runs/50584827328): success.
- No client or personal investor data was added.
- Remaining release gate: merge PR #126, wait for GitHub Pages deployment, and independently verify the deployed Finder and Forgotten Shareholders pages.

## Next action
Re-fetch main, confirm this branch is still based on the latest main with zero commits behind, inspect the final PR diff, and squash-merge PR #126 using the expected head SHA. Then wait for the Pages deployment and independently verify the live Finder and Forgotten Shareholders URLs on desktop and mobile. Commit a final acceptance report with the post-merge main SHA, tested source coverage counts and any remaining lawful-access limitations.


## Post-merge release checkpoint — 20 December 2026

- Feature PR #126 was squash-merged to `main`: `0bb75fb6f8b5db26901d9afce972a4fbfe2ab500`.
- Main site-check run [50585284717](https://github.com/ashubagri/Varta/actions/runs/50585284717): success.
- Main push workflow [50585284020](https://github.com/ashubagri/Varta/actions/runs/50585284020): success.
- GitHub Pages build/deployment [50585283236](https://github.com/ashubagri/Varta/actions/runs/50585283236): success.
- GitLab mirror [50585284762](https://github.com/ashubagri/Varta/actions/runs/50585284762): success.
- Live Pages fetch (20 Dec 2026): both `individual-wealth-finder.html` and `forgotten-shareholders.html` returned successfully, with correct titles, navigation link, privacy-model link and official-source hand-offs. The live fetch is a page/content check, not a dynamic search interaction.
- GitHub Actions acceptance suite on the merged PR head passed: 161 Python tests; 87 site-wide responsive checks across 29 pages/3 widths; Finder Playwright at 360/390/768/1280/1366 px; all 39 public registers loaded; duplicate-name separation, six-state evidence taxonomy, unsafe URL, partial-source, no-result, clear and privacy checks passed.
- Interactive live browser automation was not started because the connected browser wallet reported a negative balance (-$0.424). This does not affect the passing CI Playwright suite or the successful live page fetch. If an additional live interaction is required, the user must top up the connected wallet first.
- No unrelated VARTA workstreams, Case A/B enhancements or new automations were advanced. Existing unrelated PRs were left untouched.

## Current release limitations

- The Finder is a lawful public issuer-evidence discovery tool plus official personal-search hand-off. It is not an exhaustive nationwide investor-name database.
- Coverage at the release snapshot: 39 fixed CSV registers / 2,821 rows (2,731 issuer evidence, workqueue and candidate rows plus 90 source/access/exchange/RTA metadata rows). These are mixed records, not unique verified issuers or shareholder matches. No nationwide company/investor denominator is available.
- Investor-wise IEPF attachments and authenticated/private investor records are not indexed or scraped. Users must verify their own records on official MCA/IEPFA, issuer/RTA and NSDL/CDSL/DP services.
- Personal clues are browser-tab-only; the company clue searches public issuer records. No server-side personal-data storage is enabled.
- Some source records are candidate, partial, unresolved, conflicting, restricted or not checked. The UI preserves these states and source limitations.
- English guidance is live; Hindi/Marwari translation content remains future work within this feature scope.

## Next action

Treat Individual Wealth Finder as the sole active VARTA priority. Maintain only its source freshness, link validity, privacy and accessibility until the user accepts this release. Do not resume unrelated VARTA work without explicit direction.


## Final Hindi blocker closure — 20 December 2026

- Re-fetched and reconciled the current `main` before merge: base SHA `ecf8fb2e2612dab745cf2eb193f9dd01b1c2853a`; PR #127 head `73c9fcf4d49d54136b4d145e704fbb1adb8694da` was exactly 1 commit ahead / 0 behind.
- PR #127 changed only `individual-wealth-finder.html`, adding the Hindi-script transliteration “अभिषेक सीमेंट्स लिमिटेड” beside “Abhishek Cements Limited”.
- PR-head GitHub Actions site-check run [50597530223](https://github.com/ashubagri/Varta/actions/runs/50597530223) completed successfully. All listed steps passed: Python maintenance compilation, HTML/local-link validation, sitemap validation, responsive shareholder-page tests and Individual Wealth Finder privacy/failure-state browser tests.
- PR #127 was squash-merged with expected head SHA. Merge commit: `d97d87a40dae5cfef4e337d883635d892933f7c0`.
- Re-fetched `main` after merge and compared it with the merge commit: identical, 0 ahead / 0 behind. This is the current main checkpoint before this handoff update.
- Main Finder HTML was re-fetched and contains the Hindi transliteration; Forgotten Shareholders entry page and the existing completion report were also re-fetched successfully from main.
- Prior release acceptance evidence remains: 161 Python tests, 87 site-wide responsive checks across 29 pages/3 widths, Finder Playwright at 360/390/768/1280/1366 px, 39 register loads, privacy/no-result/partial-source/unsafe-URL/accessibility checks, and successful Pages deployment [50585283236](https://github.com/ashubagri/Varta/actions/runs/50585283236).
- The Pages deployment run above predates PR #127. A separate post-merge Pages deployment for `d97d87a` was not yet returned by GitHub Actions at this checkpoint. Live URL retrieval via the available web fetch returned an accessibility error, so post-merge live content is not independently certified here. Do not represent the Hindi correction as live until a deployment for the post-merge main revision is successful and the deployed page is checked.
- No unrelated VARTA feature, case study, research stream or automation was advanced.

### Exact next action

Wait for the GitHub Pages deployment triggered by the main update, verify its build and deploy jobs succeed, then fetch the live Finder and Forgotten Shareholders pages and confirm the Hindi string and entry link. If GitHub Pages does not trigger on the main update, use the repository's normal Pages deployment control in GitHub Actions. Keep the Individual Wealth Finder as the sole active priority.


## Final release verification — 20 December 2026

- Final main site-check run [50601299459](https://github.com/ashubagri/Varta/actions/runs/50601299459) completed successfully. Job "Validate HTML, links and mobile rendering" passed every step, including Python compilation + `python -m unittest discover -s tools -p 'test_*.py'`, HTML/local-link validation, XML sitemap validation, Chromium responsive shareholder-page checks and Individual Wealth Finder privacy/failure-state browser checks.
- GitLab mirror run [50601299402](https://github.com/ashubagri/Varta/actions/runs/50601299402) completed successfully.
- Re-fetched the deployed GitHub Pages Finder with a cache-busting URL tied to main SHA `5e4c0cb8b497d88549985cdb2e85af1d79770a82`. The live HTML includes the Hindi guidance and the exact transliteration “अभिषेक सीमेंट्स लिमिटेड” beside “Abhishek Cements Limited”. Response reports Last-Modified: Sun, 20 Dec 2026 08:21:54 GMT.
- Re-fetched the live Forgotten Shareholders page. It returns the expected title and includes the Individual Wealth Finder entry/link.
- Re-fetched the main-branch source files: `individual-wealth-finder.html` contains the Hindi correction; `forgotten-shareholders.html` is present on main. Both live pages were independently retrieved successfully.
- Responsive browser checks in the main workflow passed; the prior detailed acceptance run recorded desktop/mobile widths 360, 390, 768, 1280 and 1366 px, 87 responsive checks across 29 pages/3 widths, 161 Python unit tests, and privacy, no-result, partial-source, unsafe-URL and accessibility assertions. The final main workflow re-ran the repository unit suite and the Finder browser suite successfully after the handoff checkpoint.
- No separate GitHub Pages Actions deployment workflow was triggered by this commit; Pages is served from the configured branch source. The live HTTP response and deployed page content are the deployment verification evidence.
- Final code/main checkpoint at time of live verification: `5e4c0cb8b497d88549985cdb2e85af1d79770a82`.
- No unrelated VARTA work was started. Individual Wealth Finder remains the sole active VARTA priority.

### Acceptance result

The PR #127 Hindi browser-test blocker is closed, merged, and visible on the live site. The main-branch automated checks, unit tests, responsive browser checks, privacy/failure-state browser checks, link/sitemap checks and live-page content verification have passed. This closes the release gate for the Individual Wealth Finder Hindi correction.
