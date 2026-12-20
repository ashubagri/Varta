# VARTA Individual Wealth Finder — execution handoff
**Date:** 20 December 2026 (IST)  
**Repository:** `ashubagri/Varta`  
**Base main SHA:** `3ab611f9d978a785239532a3ffafeefb5ebf918b`  
**Working branch:** `feature/individual-wealth-finder-20261220`

## Priority instruction
Individual Wealth Finder is the sole number-one VARTA development priority. Do not advance other VARTA feature, case-study, research, SEO/analytics, archive or cosmetic work until this feature passes its acceptance gates and is deployed. Continue this same automation; do not create another one.

## Main-branch audit
Latest main was re-fetched at the SHA above. Recent open PRs included #120 (corporate-action calculator) and #121 (IEPF claimant workflow), alongside older research PRs. These were inspected but not advanced as part of this feature-first run. Main's push workflow lookup showed GitLab mirror success for the base SHA; no site-check or Pages deployment pass was inferred from that result.

Existing components inspected:
- `forgotten-shareholders.html`
- `iepf-filing-index.html`
- `old-shares-problem-solver.html`
- `investor-entitlement-checker.html`
- `data/forgotten-shareholders/forgotten-shareholders-product-blueprint.md`
- `data/forgotten-shareholders/mvp-acceptance-matrix.md`
- Public issuer datasets: dividend disclosures, corporate-action history, company-name/successor events and IEPF issuer filing index.

## Gap finding
The requested personal discovery journey did not exist on main. Existing tools search issuer-level public records and guide users; they do not search a complete national individual folio/holder database. The existing product blueprint prohibits public people-search for sensitive investor identifiers and directs personal searches to authenticated official services.

## Work started on this branch
- `individual-wealth-finder.html`: new mobile-friendly guided entry flow. Personal clues are tab-local only; no localStorage/sessionStorage, query-string, analytics or VARTA request includes personal clue values. Company clue searches only the four public issuer-level CSV indexes. Results explicitly state they do not prove personal ownership.
- `data/forgotten-shareholders/individual-wealth-finder-gap-audit.md`: audit and remaining gaps.
- `data/forgotten-shareholders/individual-wealth-finder-data-model.md`: evidence model, private clue boundary, candidate-vs-verified gates and synthetic test matrix.
- `forgotten-shareholders.html`: added a prominent feature card and navigation link.

## Known limitations / next actions
1. Re-fetch branch and main; reconcile any newer commits before every edit.
2. Inspect the new HTML for valid syntax, keyboard/accessibility, CSV fetch/error behaviour and mobile layout.
3. Add automated synthetic browser tests proving private clue values never enter network requests, URLs, storage or telemetry.
4. Add tests for all issuer datasets, name variants/alias ambiguity, father/husband distinction, joint/deceased holders, IEPF, unpaid dividend, physical/demat routes, no-result and restricted-source cases.
5. Verify official MCA/IEPFA investor-search flow and link labels against current primary sources; do not invent query parameters or claim direct API access.
6. Quantify public issuer dataset coverage and freshness; empty search results must not imply no assets.
7. Run GitHub site-check, Pages deployment and mirror workflows on the final PR/main commit; inspect job results and verify deployed URLs.
8. Update this handoff with exact commit SHA, test results, workflow IDs and deployment URLs. Do not call the feature complete until every acceptance criterion in the active automation passes.

No real shareholder/client personal data was added. No claim, email, registrar contact or external submission was made.

## Current branch / review checkpoint
- Draft PR: https://github.com/ashubagri/Varta/pull/122
- Added static privacy/routing test file: `tools/test_individual_wealth_finder.py` (7 test cases; CI execution still required).
- Latest branch checkpoint after the test assertion correction: `aacbad545f54738ad96359fc412c967f313f76a2`.
- Added the new page to `sitemap.xml` so the existing site checker can validate the canonical URL.
- CI / Pages status is not yet confirmed; do not describe this branch as deployed or test-passed.

- Pull-request workflow run observed: `50567148896` (VARTA site checks) was in progress for the PR-opening commit `b813342cbf768a42ef3eafdfb155196941e9bcd7`; a check for the latest head SHA has not yet appeared. Do not treat this older run as validation of the final branch head.

## Official search-flow correction (20 December 2026)
MCA's official IEPF services page lists the personal “Search Unclaimed/ Unpaid Amount and Shares” service. MCA21 help documents Investor Name, Father/Husband Name, Folio Number and DP ID–Client ID–Account Number fields, including name+father/husband or exact folio search combinations. Updated the finder instructions to guide users directly to that MCA route and not collect PAN or other sensitive identifiers. Primary source references are linked from the finder.

## Measured source coverage snapshot (20 December 2026)
- Dividend disclosure CSV: 30 rows / 15 distinct issuer names.
- Corporate-action CSV: 7 rows / 6 distinct issuer names.
- Company-name/successor CSV: 2 rows / 2 old legal names.
- IEPF issuer workqueue: 140 rows / 70 distinct issuer names (two form rows per issuer); all 140 rows remain “Not verified; no issuer-specific original filing captured”.
- These are overlapping curated public issuer datasets, not national holder coverage. Do not interpret empty results as no assets or the 70-company IEPF workqueue as verified filings.

## Run-now checkpoint (20 December 2026, latest observed)
- Latest main SHA re-fetched: `3ab611f9d978a785239532a3ffafeefb5ebf918b`; no Individual Wealth Finder code has been merged to main.
- Latest feature-branch SHA before this handoff refresh: `46c0c8dd9127a023af00e3b965bb3199c98d28d6`.
- Draft PR #122 remains open: https://github.com/ashubagri/Varta/pull/122 . Do not merge until acceptance gates pass.
- Site-check workflow `50567313914` passed on earlier branch SHA `9c655b69aa7aea455043e64f38af1d9ece434b95`, including Python compilation, HTML/local-link checks, sitemap validation and mobile/tablet browser tests.
- Newer site-check runs for the MCA-route and coverage updates are still queued/in progress at this checkpoint; latest queued run observed: `50567964834` on SHA `46c0c8dd9127a023af00e3b965bb3199c98d28d6`. Do not report these latest changes as fully tested until that run completes.
- Official MCA personal-search guidance has been checked against current MCA IEPF services and MCA21 help. The finder now tells users to use MCA's “Search Unclaimed / Unpaid Amount and Shares” and documented Investor Name + Father/Husband Name or Folio Number combinations.
- Current source-coverage snapshot is recorded above: 30 dividend rows / 15 issuer names; 7 corporate-action rows / 6 issuers; 2 successor/name events; 140 IEPF-2/IEPF-4 workqueue rows / 70 issuers, all 140 still unverified.
- Next action: monitor site checks on the latest head; inspect browser/privacy results and fix any failures; then complete source freshness/coverage, accessibility and live Pages deployment verification. Keep all other VARTA work paused.


## Release 1 — merged and live (20 December 2026, IST)

- PR #122 was merged by squash merge. Merge commit on `main`: `157fcf20ee2433221a64e7fc66d51882a6c731db`.
- Live page verified by a fresh public fetch: https://ashubagri.github.io/Varta/individual-wealth-finder.html
- Forgotten Shareholders landing page verified to link to the live finder: https://ashubagri.github.io/Varta/forgotten-shareholders.html
- GitHub Pages build and deployment run `50568633666`: completed successfully; build and deploy jobs passed.
- Main-branch site-check run `50568634939`: completed successfully on the merge commit. It passed Python compilation, 141 unit tests, HTML/local-link validation across 174 HTML files, sitemap validation (163 unique URLs), 87 responsive checks across 29 pages / 3 viewport widths, existing functional recovery journeys, and the dedicated Individual Wealth Finder privacy/browser test.
- Dedicated browser test output: PASS for synthetic personal-clue network checks, no URL/query-string or browser-storage leakage, fixed public CSV requests, no-result, clear, failed-source and basic accessible-label checks at 360px, 390px and 768px.
- GitLab mirror run `50568634914`: completed successfully.
- The live fetch returned the page title, canonical URL, responsive viewport metadata, official MCA/IEPFA/depository links and the finder content without fetch errors.
- No real shareholder data was used in tests or committed.

### Release boundary — do not overstate the feature

Release 1 is a deployed privacy-first discovery guide plus local company-clue search across four existing public issuer-level registers. It is **not** a nationwide person-wise search engine and does not automatically match a person's name/father-husband name to all Indian folios or investor-wise IEPF records. The official personal search must be completed on MCA/IEPFA or through the issuer/RTA/depository. The four VARTA public registers remain small and incomplete; all 140 IEPF issuer workqueue rows remain unverified.

### Remaining work for the broader Individual Wealth Finder programme

1. Expand public issuer-level disclosure coverage from primary official sources, with issuer denominators, source dates, retrieval dates and provenance.
2. Verify historical issuer aliases and CIN/ISIN continuity before using them as candidate matches; explicitly show ambiguous/common-name results.
3. Improve the on-page local workflow so each company clue gives clear source-by-source results and an actionable next-step checklist, while personal identity clues remain browser-only and are never sent to VARTA.
4. Add Hindi and accessible plain-language guidance; manually review keyboard navigation, focus visibility and contrast.
5. Keep official investor-level checks on MCA/IEPFA/issuer/RTA/depository channels unless a lawful, documented and technically supported public interface becomes available.
6. Re-run all browser/privacy tests and the live deployment verification after every material change.

Do not describe nationwide individual search coverage as complete until a lawful source, coverage denominator, privacy review and tested end-to-end investor-level workflow actually exist. Continue Individual Wealth Finder as the sole VARTA priority.


## Release 2 candidate — evidence expansion and accessibility (20 December 2026, IST)

- PR #123: https://github.com/ashubagri/Varta/pull/123 (open; do not describe as merged or deployed until CI and live verification pass).
- Branch: `feature/iwf-verified-issuer-accessibility-20261220`; latest observed head: `51607713ce06bb223855a60f938224766b71cd9c`.
- Added three issuer-level primary annual-report disclosures: Blue Star Limited (₹63,57,862.50 FY2016-17 unpaid dividend transferred to IEPF during FY2024-25); UltraTech Cement Limited (₹1,66,23,660 FY2016-17 unpaid dividend transferred during FY2024-25); Akshar Spintex Limited (₹36,333.59 FY2023-24 unclaimed dividend, with annual report stating IEPF-2 filed and the seven-year period not elapsed; not a completed IEPF transfer).
- Primary source links: Blue Star BSE filing https://www.bseindia.com/xml-data/corpfiling/AttachHis/9e3eb47f-875f-4aa8-9db9-22dd8c73a23a.pdf#page=176 ; UltraTech BSE filing https://www.bseindia.com/xml-data/corpfiling/AttachHis/d7e47648-aef8-427b-b56e-b442f5e5ac3d.pdf#page=148 ; Akshar Spintex NSE annual report https://nsearchives.nseindia.com/annual_reports/AR_32267_AKSHAR_2025_2026_U_8680774_04122026141108.pdf#page=61 .
- Added matching rows in the IEPF issuer workqueue with CINs, review date, source URLs and careful filing status. Original MCA IEPF-2 filing receipts are not independently retrieved for Blue Star or UltraTech; Akshar's report explicitly says IEPF-2 was filed but its original MCA receipt has not been retrieved. No IEPF-4 personal investor data was copied.
- Company clue matching now normalises Unicode accents, punctuation and common legal suffixes and supports token-based match. This is a discovery aid, not legal identity resolution; ambiguous/common-name matches must be manually confirmed.
- Accessibility updates: skip-to-main link is first keyboard stop; visible focus; labelled primary navigation; main landmark; result/privacy live status; reduced-motion handling; search button busy/disabled state; keyboard and normalised matching assertions added to browser tests.
- Measured data after the additions (recompute from committed CSVs at PR head): dividend disclosure records and distinct issuers: 33 / 16; IEPF workqueue rows and distinct issuer names: 146 / 71. These remain curated issuer-level evidence, not a national investor register.
- PR checks observed at handoff: site checks run 50569543300 queued; CodeQL run 50569540259 queued; GitLab mirror run 50569533905 queued. Re-fetch statuses before any merge decision.
- Next actions: resolve all CI failures; add more primary-source issuer coverage with denominator and freshness metadata; verify CIN and historical-name/ISIN continuity from MCA/SEBI/exchange/depository records; conduct keyboard/screen-reader/contrast audit; then merge, deploy and verify live site. Keep nationwide investor-name matching on official authenticated services unless a lawful, public and technically supported interface is documented.


## Additional primary issuer evidence batch — PR #123 update (20 December 2026)

- Added The Sandesh Limited: FY2017-18 unpaid dividend ₹1,54,285 and 6,194 shares reported transferred to IEPF in FY2025-26, from its NSE-filed Annual Report 2025-26, printed page 75.
- Added Cohance Lifesciences Limited: FY2018-19 unpaid dividend ₹6,19,168 and 72,367 shares reported transferred to IEPF in FY2025-26, from its NSE-filed Annual Report 2025-26. The report identifies Cohance as formerly Suven Pharmaceuticals Limited and provides current CIN L24299MH2018PLC422236 and ISIN INE03QK01018. Historical ISIN continuity and legal effective date remain unverified.
- Added Allied Blenders and Distillers Limited: FY2025-26 annual report reports ₹43,901.40 in unpaid dividend account and says no amount/shares were required to be transferred to IEPF during that year. This is not a statement about all historical years or any holder.
- Added a former-name record for Suven Pharmaceuticals Limited → Cohance Lifesciences Limited, explicitly leaving effective date and old ISIN unresolved pending MCA/depository primary evidence.
- New source links: Sandesh https://nsearchives.nseindia.com/annual_reports/AR_32231_SANDESH_2025_2026_A_6493975_27102026192359.pdf#page=75 ; Cohance https://nsearchives.nseindia.com/annual_reports/AR_30685_COHANCE_2025_2026_A_19070825_26082026195427.pdf#page=151 ; Allied Blenders https://nsearchives.nseindia.com/annual_reports/AR_29386_ABDL_2025_2026_A_12967305_12062026224123.pdf#page=116 .
- IEPF workqueue adds Sandesh and Cohance issuer-level evidence rows, but original MCA IEPF-2/IEPF-4 receipts are not independently captured. These rows remain explicitly not verified as original MCA filings.


## Additional verified-source batch — PR #123 (20 December 2026)

Three further issuer annual reports were checked against their published tables and added as aggregate-only evidence:

- Mahindra & Mahindra Financial Services Limited (CIN L65921MH1991PLC059642): FY2017-18 dividend ₹12,43,340 remitted to IEPF on 4-Sep-2025; separately, 5,921 shares transferred during FY2025-26 across eligible years. A further ₹5,89,099.50 on shares already held by IEPF is a distinct remittance and is not combined with the FY2017-18 dividend. Source: https://nsearchives.nseindia.com/annual_reports/AR_29455_M%26MFIN_2025_2026_A_14497256_25062026233609.pdf#page=139 (corporate governance section, printed pages 206-207).
- Apollo Hospitals Enterprise Limited (CIN L85110TN1979PLC008035): FY2017-18 dividend ₹26,10,000 and 38,137 shares transferred during FY2025-26. Source: https://nsearchives.nseindia.com/annual_reports/AR_30122_APOLLOHOSP_2025_2026_A_16882027_01082026125310.pdf#page=7 (annual report table, notice page 2).
- Ponni Sugars (Erode) Limited (CIN L15422TN1996PLC037200): FY2017-18 unpaid dividend ₹1,83,000 for 2,400 shareholders transferred 4-Sep-2025; separately 6,652 shares relating to 114 holders transferred 29-Sep-2025. Source: https://nsearchives.nseindia.com/annual_reports/AR_29281_PONNIERODE_2025_2026_A_5972534_27052026120531.pdf#page=63 (printed annual report page 63).

The three entries have corresponding issuer-level IEPF-2 / IEPF-4 workqueue rows, but the original MCA filing receipts were not independently captured. They are not labelled as verified MCA form filings and contain no investor-level names. All amounts and share quantities remain separate units.


## Latest candidate snapshot and expanded accessibility gate — 20 December 2026

- Candidate branch head after evidence additions and test updates: `b08f3632108c08dcf4c4ec6fae23f86b0ba23978`.
- Dividend disclosure CSV now contains 40 unique records across 24 issuer names (record IDs unique). This is a curated disclosure register, not a comprehensive list of all issuers.
- IEPF issuer workqueue contains 156 rows across 78 issuer names (IEPF-2 and IEPF-4 workqueue rows). These are not 156 verified original MCA filings. Original MCA filing receipts for newly added issuers remain explicitly unverified.
- Additional primary annual-report sources checked and added: Mahindra & Mahindra Financial Services Limited, Apollo Hospitals Enterprise Limited and Ponni Sugars (Erode) Limited. The reported dividend amounts, transfer dates and share counts are kept separate and not treated as investor-specific amounts.
- Browser acceptance suite now explicitly tests first keyboard stop and skip-link activation, focus visibility, main/navigation landmarks, live result/privacy status, 4.5:1 contrast for body/muted/button text, historical former-name matching (Suven Pharmaceuticals → Cohance Lifesciences), punctuation/legal-suffix matching, and rejection of a Private Limited false-positive, alongside privacy/network, no-result, clear, error and responsive tests.
- CI failures observed on earlier commits were traced to stale row-count assertions and the new issuer workqueue status text; the test count was corrected to 39 and all six VFS-0076–0078 form rows were corrected to say original MCA receipts are not verified. Recheck CI on this latest head before merge.
- Do not merge until all unit, browser, responsive, sitemap, link and CodeQL checks pass on the final PR head. Then deploy and verify the live page.


## Global issuer-ID reconciliation and master-register integration — 20 December 2026

- During cross-file QA, the provisional IDs first assigned to the supplemental issuer rows were found to collide with existing historical CSE issuer IDs. Those provisional references were not retained.
- All nine new issuer names now have newly allocated IDs VFS-0125 through VFS-0133, continuing after the existing VFS-0124 master-register entry. The IEPF workqueue uses these IDs; the nine records are also added to the canonical issuer verification register, issuer identity evidence register and issuer security history as CIN-only legal-identity observations. This does not create an ISIN/security-continuity claim.
- Cohance Lifesciences / former Suven Pharmaceuticals is now cross-referenced in the alias evidence register as ALIAS-0006, VFS-0129. The former/current name relationship is supported by the FY2025-26 issuer annual report; effective name-change date and old ISIN continuity remain unverified.
- Allied Blenders and Distillers is included as VFS-0133 with its FY2025-26 statement that no dividend or shares were required to be transferred during that year. This is time-bounded and does not exclude earlier IEPF transfers.
- The IEPF workqueue now has 158 rows across 79 issuer IDs; 39 dated issuer dividend disclosures remain across 24 issuer names. Original MCA filing receipts remain explicitly unverified for these supplemental issuers.
- CI must validate the master-ID uniqueness, the 9 issuer cross-file joins, all 158 workqueue rows, the dynamic page counts and browser acceptance tests before merge.


## Latest issuer disclosure and test correction — 20 December 2026

- Added Cohance Lifesciences' 17-Dec-2026 notice to shareholders: shares associated with the FY2019-20 interim dividend are liable to transfer to IEPF after 19-Mar-2027. The source is a newspaper reproduction hosted on the official IREDA site. It is a future-transfer notice, not a completed transfer; no shareholder list was copied. Added as DIV-0040 and IEPF-0015.
- Dividend disclosure register now contains 43 unique record IDs across 24 issuer names. The IEPF issuer workqueue remains 158 rows across 79 master IDs. The IEPF public-evidence register now has 18 unique evidence records.
- The Finder now searches five fixed public CSV sources, including the issuer alias evidence register. Historical alias matching is tested with Suven/Cohance and a provisional Interactive Financial Services/Ideaum relationship. Result links use the neutral label “Open supporting source”.
- The IEPF page now has a styled keyboard skip link, visible focus, reduced-motion handling, screen-reader table caption, live result status and counts derived from CSV. Browser tests check 79 issuers, 158 rows, 79 IEPF-2 workqueue issuers and 0 original MCA form rows verified, plus mobile overflow and keyboard activation.
- The privacy unit test's fixed-source count was updated from four to five after adding the alias register. A prior CI failure was solely that stale expected count; re-run the latest head before merge.


## Blue Star FY2025-26 follow-up — 20 December 2026

- Added the FY2025-26 Blue Star annual-report transfer statement: ₹60,72,740 unpaid dividend for FY2017-18 credited to IEPF, and separately 41,478 corresponding shares transferred. The report also states IEPF held 9,99,960 Blue Star shares at 31-Mar-2026; this is an issuer-wide balance, not any person's entitlement.
- Primary source: https://nsearchives.nseindia.com/annual_reports/AR_29774_BLUESTARCO_2025_2026_A_16432255_13072026232241.pdf#page=183 (printed page 164).
- Added DIV-0041 and IEPF-0016, refreshed Blue Star's IEPF workqueue source, and updated its CIN identity/security evidence to include the latest annual report. Amount, transfer share count and IEPF-held balance remain separate aggregate metrics.
- Current disclosure register: 41 unique records across 24 issuer names. IEPF public evidence register: 16 unique records. IEPF workqueue: 158 rows across 79 issuer IDs.


## UltraTech Cement FY2025-26 follow-up — 20 December 2026

- Added FY2025-26 Integrated and Sustainability Report evidence: ₹1.25 crore unpaid dividend for FY2017-18 transferred to IEPF. The cited passage says corresponding shares were credited to IEPF but does not state a share quantity.
- Added a separate issuer shareholder notice filed with BSE/NSE in May 2026: FY2017-18 shares had already been transferred; FY2018-19 dividend and corresponding shares were liable for transfer on or before 24-Aug-2026 if not claimed. The deadline has passed, but this notice is not proof that the FY2018-19 transfer was completed.
- Primary report: https://www.cms.adityabirla.com/uploads/ultratech_annual_reports_fy2025_26_5b24d29358.pdf#page=198 . Primary issuer notice: https://www.ultratechcement.com/content/dam/ultratechcementwebsite/pdf/stock-exchange-communication/letter-to-shareholder-transfer-of-dividend-and-corresponding-shares-to-iepf.pdf#page=2 .
- Added DIV-0042 / DIV-0043 and IEPF-0017 / IEPF-0018, refreshed UltraTech source pointers and CIN evidence. Amount, shares and future-notice status are kept separate.
- Current disclosure register: 43 unique records across 24 issuer names. Public IEPF evidence register: 18 unique records. IEPF workqueue: 158 rows across 79 issuer IDs.


## Public IEPF index synchronization — 20 December 2026

- The IEPF index page's dated-disclosure history is now synchronized with the supplemental issuer evidence: `iepf-public-disclosures.csv` contains 20 public issuer disclosure rows, including the nine supplemental issuers, Blue Star and UltraTech FY2025-26 updates, and Cohance/UltraTech pre-transfer notices.
- The page now labels these as issuer disclosures (not annual reports only) and retains source titles/links and scope notes. Browser acceptance checks the 20-row history count along with 79 issuers, 158 form-workqueue rows and zero original MCA form rows independently verified.


## Release 2 merge and live deployment verification — 20 December 2026

- PR #123 merged by squash: https://github.com/ashubagri/Varta/pull/123
- Merge commit: `e526505540c656fe014208047d97aa7e98d3d3a3`.
- GitHub Pages deployment: run 50572520665 — success. Live URLs: https://ashubagri.github.io/Varta/individual-wealth-finder.html and https://ashubagri.github.io/Varta/iepf-filing-index.html.
- Main-branch site checks: run 50572522062 — success, including Python/unit tests, HTML/local-link validation, sitemap, responsive checks and browser privacy/accessibility acceptance.
- Main CodeQL: run 50572521585 — all three analyses (Actions, Python, JavaScript/TypeScript) succeeded.
- GitLab mirror: run 50572522085 — success.
- Live TinyFish page fetch confirms both pages return the expected titles, canonical URLs and indexable metadata. Direct live CSV fetch confirms: IEPF workqueue 158 rows; public IEPF history 20 rows; issuer dividend disclosures 43 rows; issuer alias evidence 6 rows. These are public aggregate issuer-level records, not person-wise holdings.
- A separate interactive live-browser run was not started because the connected TinyFish wallet was below its minimum balance. The CI Playwright browser suite did pass on the PR head and the live CSV assets were fetched directly. Do not claim the separate live browser session ran.

### Remaining acceptance work (not complete)

1. Capture and independently verify original MCA IEPF-2/IEPF-4 filing records for each issuer before changing any workqueue row to original-form verified. Current 158 rows are research rows; original MCA form verification count remains 0.
2. Expand primary issuer evidence beyond the current 24 issuer names in the dividend disclosure register and 79 issuer IDs in the workqueue, with clear coverage denominator, source date and evidence class.
3. Complete CIN/name history and exchange/depository ISIN lifecycle crosswalks, especially former-name and successor relationships; do not infer old physical certificate continuity from a name match alone.
4. Continue accessibility review with real assistive technology and contrast testing across the remaining shareholder pages; current automated browser checks cover the Finder and IEPF index pages.
5. Keep the Individual Wealth Finder as the sole VARTA development priority until these gates are addressed. Never claim nationwide person-wise coverage or a confirmed personal holding based on issuer-level evidence.


## Additional IEPF source batch — ACC, Birla Corporation and Infosys (20 December 2026)

- Added three source-backed issuer identity records: VFS-0134 ACC Limited (CIN L26940GJ1936PLC149771), VFS-0135 Birla Corporation Limited (CIN L01132WB1919PLC003334), and VFS-0136 Infosys Limited (CIN L85110KA1981PLC013115).
- ACC's FY2025-26 annual report gives a seven-period unclaimed-dividend transfer due-date schedule; earliest date 28-Apr-2026. It does not prove that any transfer was completed.
- Birla Corporation's FY2025-26 annual report reports ₹34,14,704.55 cumulative unpaid dividend transferred to IEPF through 31-Mar-2026; shares are reported separately and the captured summary does not state their quantity.
- Infosys's FY2025-26 annual report reports IEPF share-transfer events on 10-Oct-2025, 09-Jan-2026 and 20-Mar-2026 and separately states 14,35,117 Infosys shares were held by IEPF at 31-Mar-2026. The year-end balance is not the number transferred during FY2025-26.
- Added DIV-0044 to DIV-0046, three public IEPF history rows, six IEPF workqueue form rows, three master identity records and three CIN-only security-history observations. No original MCA form receipt or holder-level list is copied.
- Current counts on this branch: 46 issuer dividend disclosure records across 24 issuer names; 23 public IEPF history rows; 164 IEPF workqueue rows across 82 issuer IDs; 136 unique master issuer IDs.


## Additional source batch — ACC, Birla Corporation and Infosys (20 December 2026)

- Added VFS-0134 ACC Limited (CIN L26940GJ1936PLC149771), VFS-0135 Birla Corporation Limited (CIN L01132WB1919PLC003334) and VFS-0136 Infosys Limited (CIN L85110KA1981PLC013115). These are supplemental current listed-issuer identity records, not historical SEBI starter-cohort additions.
- ACC's FY2025-26 annual report lists seven dividend periods with IEPF transfer due dates; earliest listed date 28-Apr-2026. The due-date schedule is not evidence of completed transfers.
- Birla Corporation's FY2025-26 annual report reports ₹34,14,704.55 cumulative unclaimed dividend transferred to IEPF through 31-Mar-2026; share transfers are reported separately and quantity is not stated in the captured summary.
- Infosys's FY2025-26 annual report reports IEPF share-transfer events on 10-Oct-2025, 09-Jan-2026 and 20-Mar-2026 and separately states 14,35,117 shares held by IEPF at 31-Mar-2026. The year-end balance is not the number transferred during FY2025-26.
- Added DIV-0044 to DIV-0046, three public IEPF index rows, six IEPF workqueue rows, three master identity records and three CIN-only security-history observations. Original MCA IEPF-2/IEPF-4 receipts and investor-level lists remain unverified/not copied.
- Candidate branch counts: 46 issuer dividend disclosure records across 24 issuer names; 23 public IEPF history rows; 164 IEPF workqueue rows across 82 issuer IDs; 136 unique master issuer IDs. IEPF original MCA form rows independently verified remain 0.


## Historical name matching expansion — ACC, Birla Corporation and Infosys

- Added seven source-backed former-name aliases (ALIAS-0007–0013) and seven legal-name history events (NAME-0004–0010).
- ACC: The Associated Cement Companies Limited → ACC Limited (2006; exact effective day not stated in issuer report).
- Birla Corporation: The Birla Jute Manufacturing Company Limited → Birla Jute & Industries Limited (7-Feb-1983) → Birla Corp Limited (31-Mar-1997) → Birla Corporation Limited (27-Oct-1998; ROC certificate).
- Infosys: Infosys Consultants Private Limited → Infosys Technologies Private Limited (Apr-1992) → Infosys Technologies Limited (Jun-1992) → Infosys Limited (effective 16-Jun-2011).
- Finder already loads the alias evidence register and successor events as fixed public CSV sources; browser tests now exercise these former names.
- Exact dates are left partial where the source gives only month/year. No old/new ISIN continuity or physical-certificate conversion is inferred; those require exchange/depository lifecycle records.


## Release 3 merge and live deployment verification — 20 December 2026

- PR #124 merged by squash: https://github.com/ashubagri/Varta/pull/124
- Merge commit: `30cfd2c98ac3128538b86bc7436daeb2effd6ffa`.
- GitHub Pages deployment: run 50574711476 — success. Live pages: https://ashubagri.github.io/Varta/individual-wealth-finder.html and https://ashubagri.github.io/Varta/iepf-filing-index.html.
- Main-branch site checks: run 50574712791 — success, including unit tests, HTML/local-link validation, sitemap, responsive and Finder browser privacy/search acceptance.
- Main CodeQL: run 50574713711 — Actions, Python and JavaScript/TypeScript analyses succeeded.
- GitLab mirror: run 50574712714 — success.
- Live public CSV fetch after deployment confirmed: IEPF workqueue 164 rows; public IEPF disclosure history 23 rows; issuer dividend disclosures 46 rows; issuer alias evidence 13 rows; company-name successor events 10 rows. These are issuer-level public records, not person-wise holdings.
- Finder search result cards now show aggregate amounts where reported, record type, period/date, evidence status, supporting note/limitations, and source title/link.

### Remaining work after release 3
1. Capture and independently verify original MCA IEPF-2/IEPF-4 filing records for each issuer before changing any workqueue row to original-form verified. Current 164 rows are research rows; original MCA form verification count remains 0.
2. Expand primary issuer evidence beyond the current 24 issuer names in the dividend disclosure register and 82 issuer IDs in the workqueue, with a clear coverage denominator, source date and evidence class.
3. Complete CIN/name history and exchange/depository ISIN lifecycle crosswalks, especially former-name and successor relationships; do not infer old ISIN continuity from legal-name matches alone.
4. Continue accessibility review with real assistive technology and contrast testing across remaining shareholder pages; automated checks currently cover the Finder and IEPF index pages.
5. Keep Individual Wealth Finder as the sole VARTA development priority until these acceptance gates are addressed. Do not claim nationwide person-wise coverage or a confirmed personal holding based on issuer-level evidence.


## TBZ and Akme issuer evidence batch — 20 December 2026

- Added VFS-0137 Tribhovandas Bhimji Zaveri Limited (CIN L27205MH2007PLC172598) and VFS-0138 Akme Fintrade (India) Limited (current NSE CIN L67120RJ1996PLC011509).
- TBZ: official issuer notice dated 29-Apr-2025 states FY2017-18 dividend and corresponding shares were liable for transfer after 06-Aug-2025 if not claimed by 15-Jul-2025. Both dates have passed; the notice is not proof of completed transfer. The previous IEPF-Details.pdf link returned 404, so the evidence register now points to the current official TBZ investor IEPF resource page.
- Akme: NSE-filed notice dated 06-Oct-2026 encloses a 05-Oct-2026 notice with a 05-Jan-2027 claim deadline and 10 listed cases totalling ₹8,866. The PDF contains holder-level names/folios/addresses; VARTA records only the aggregate count and amount. No names, folios, addresses, DP IDs, bank details or signatures are copied.
- Akme CIN discrepancy is preserved: current NSE annual report/notice show L67120RJ1996PLC011509; a third-party LEI record shows U67120RJ1996PLC011509; a similar-name profile shows L65910GJ1995PLC026064. These are not merged without authoritative MCA identity history.
- Added DIV-0047 and DIV-0048, two public IEPF history rows, four issuer/form workqueue rows, two issuer master/identity records and two CIN-only security-history observations. Existing IEPF evidence records IEPF-0001 and IEPF-0002 were refreshed; no duplicate evidence rows added.
- Candidate branch counts: 48 issuer dividend disclosure records across 24 issuer names; 25 public IEPF history rows; 168 IEPF workqueue rows across 84 issuer IDs; 138 unique master issuer IDs; 18 IEPF evidence records; 13 alias evidence rows and 10 name-history events. Original MCA form rows independently verified remain 0.
