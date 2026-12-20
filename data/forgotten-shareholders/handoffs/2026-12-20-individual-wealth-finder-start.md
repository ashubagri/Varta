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
