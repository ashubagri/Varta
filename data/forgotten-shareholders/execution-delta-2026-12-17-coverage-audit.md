# VARTA Forgotten Shareholders — 17 December 2026 coverage audit

## Scope and method

This checkpoint was compiled from the current `main` branch CSV registers and workflow status manifest. Counts below are file-row counts, not counts of legally verified issuers or shareholder entitlements. No investor-level personal data was accessed.

## Audited coverage

| Register / workstream | Current rows | Interpretation |
|---|---:|---|
| SEBI 1999 starter-cohort issuer verification | 123 | Research observations; unresolved/conflicting identities remain separate |
| Historical listing evidence | 62 | Evidence rows; not all establish legal/security continuity |
| Issuer security history | 99 | Identifier observations; not all are confirmed successor links |
| Issuer identity evidence | 101 | Evidence observations, not unique verified issuers |
| Company history events | 31 | Event rows; each retains its own evidence status |
| Normalized exchange lifecycle feed | 22 | Source-gated events across 6 issuers; separate from legacy events |
| CSE notice research queue | 217 | Notice-index cohort; 6 rows currently normalized into the lifecycle feed |
| Annual-report workqueue | 350 | 14 reviewed; 5 access-restricted; 331 not yet checked; 336 not reviewed |
| IEPF-2 / IEPF-4 workqueue | 140 | All 140 remain unverified for issuer-specific original MCA filing history |
| Public issuer-level IEPF disclosures | 4 | Separate public disclosures; do not prove original MCA filing history |
| MCA OGD candidate checkpoint | 60 of 70 | 1 exact-name candidate; 30 alias-variant candidates; 27 no-match/manual-review; 2 API-unavailable; 10 cohort names have no completed checkpoint |

## MCA OGD limitation

Official OGD resource:
- Catalogue: https://data.gov.in/catalog/company-master-data
- Resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- Resource ID: `4dbe5667-7b6b-41d7-82af-211562424d9a`

The official resource page states that its underlying company data are up to **3 November 2023**. Its catalogue metadata was updated on 13 October 2026; that page-update date must not be misrepresented as the underlying dataset's vintage. It is a candidate-discovery snapshot, not a current national register or historical listed-company universe.

The latest committed `ogd-sync-status.json` at audit time records an unsuccessful import after authenticated preflight, with a partial candidate checkpoint. The 60 candidate rows are not a completed 70-name cohort, and are not a nationwide import. Do not mark this workflow successful until a complete response is fetched, validated, deduplicated, checkpointed and the workflow exits successfully.

The public MCA CDM company-master page exposes CAPTCHA-protected export controls. VARTA must not bypass CAPTCHA, authenticated access or rate limits. A lawful official export can be manually downloaded and imported through the browser-local importer, with source vintage and file hash recorded.

## IEPF access boundary

Official MCA pages:
- IEPF services and form descriptions: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA CDM data-framework catalogue: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf

The MCA data framework classifies the IEPF-2 corporate entity/compliance master and investor-level IEPF-4 share-transaction dataset as restricted access (CAT-3). VARTA must not attempt to obtain restricted investor-level attachments. Public issuer-level disclosures can be indexed with precise source and period, but they do not prove the original MCA form filing history unless the official filing record itself is lawfully captured.

## Current blockers and next execution order

1. **MCA import:** obtain a lawful full OGD export or resolve the API query/import failure; record exact source vintage, file hash, raw row count, duplicate count and schema validation before any national import claim.
2. **Annual reports:** complete the 337 unreviewed issuer-year rows using actual issuer/exchange-hosted reports or record an explicit access limitation. A located link is not a reviewed report.
3. **IEPF:** keep all 140 original filing-history checks unverified until an issuer-specific official filing record is captured. Expand the four public disclosures only when an actual dated issuer/RTA/exchange source is preserved.
4. **Exchange history:** retrieve each operative BSE/NSE/CSE order or notice, identify issuer and security identifiers, and preserve source page/clause plus effective date before promoting a normalized event.
5. **Successor securities:** require primary corporate-action/scheme/depository evidence for each old-to-new ISIN or successor link. Similar names, CIN candidates, exchange codes and current active status do not prove continuity.
6. **Release:** run site checks and Pages deployment on the latest main commit, then independently verify the live platform page and linked data feeds.

## Repository actions on 17 December 2026

- Merged PR #43, which corrected the IEPF public-disclosure browser smoke-test counts, after all seven reported checks on its head commit passed. Merge commit: `8dce07b22842ec4088ee6eafcd013a72bb1d0bfe`.
- Refreshed `forgotten-shareholders-platform.html` with the audited register counts and explicit OGD/IEPF coverage limitations. This new commit requires its own CI and Pages verification.
- Opened PR #45 for the SEBI delisting lifecycle regulatory-controls panel. It is not merged; GitHub initially reported it as not mergeable against the then-current main base. Reconcile its branch with main and rerun CI before merge. Regulatory controls are guidance metadata, not issuer event evidence.
- The hourly OGD workflow remains enabled, but an enabled schedule is not proof of a successful data import. Inspect the latest workflow run and status manifest before claiming progress.

## Incremental research — 17 December 2026\n\nThree annual reports were reviewed for VFS-0021 Front Line Financial Services Limited (FY2022-23, FY2023-24 and FY2024-25). The issuer-year coverage register, public IEPF-disclosure register, dividend-disclosure register and historical RTA-evidence register were updated. The annual-report workqueue now contains 13 reviewed rows, 5 access-restricted rows and 332 not-yet-checked rows (337 not reviewed).\n\nThe reports' no-dividend recommendations and Section 125(2) wording are recorded as period-specific issuer disclosures only. They do not establish that no historic IEPF transfer or filing occurred. Secretarial-audit statements that BSE trading was suspended are historical report-period observations, not a current exchange-status determination. The RTA names are historical report-period disclosures, not verified present mandates.\n\nThe original IEPF-2/IEPF-4 queue remains 140 rows and no issuer-specific original MCA filing history has been verified by this work.\n\n## Additional issuer review — Gujarat Winding Systems (VFS-0027), FY2024-25\n\nReviewed the issuer annual report submitted to BSE on 22-Aug-2025. Recorded the former-name link from Hi-Tech Winding Systems Limited to Gujarat Winding Systems Limited, CIN L22122GJ1988PLC010503, scrip 541627; report-period RTA Skyline Financial Services Private Limited; no dividend recommendation; Section 125(2) wording; and the absence of searchable IEPF/suspense text. Added corresponding issuer-year, IEPF disclosure, dividend disclosure and RTA evidence rows. No original MCA IEPF-2/IEPF-4 filing was verified. The report's no-delisting statement is limited to FY2024-25 and is not a current exchange-status determination.\n\nThe annual-report workqueue now contains 14 reviewed rows, 5 access-restricted rows and 331 not-yet-checked rows (336 not reviewed). The 140-row original IEPF-2/IEPF-4 workqueue remains unverified.\n\n## Completion standard

VARTA is not complete merely because the interface and workqueues exist. Completion requires: validated national issuer source data; issuer-by-issuer primary evidence; resolved identity and security continuity; 350 annual-report reviews or explicit per-row access dispositions; 140 issuer-specific IEPF filing checks where lawful evidence is available; reproducible corporate-action chains; and successful release checks. Unknown and restricted cases must remain explicitly labelled.


## IEPF-2 public search clarification — 17 December 2026

The Supreme Court judgment *Sucheta Dalal v. Union of India & Ors.*, W.P. (C) 185/2022, 2026 INSC 1282, paragraph 14 (PDF page 12), records that MCA21 provides a publicly accessible search facility for company-filed IEPF-2 information, including unclaimed/unpaid amounts and nodal-officer particulars. The CAT-3 classification of the underlying MCA dataset must not be read as meaning that no public IEPF-2 search route exists. The 70 issuer-level IEPF-2 checks remain outstanding until the exact issuer/CIN search result and review date are captured. IEPF-4 investor-wise records remain restricted. See `iepf-2-public-search-update-2026-12-17.md`.


## Additional annual-report review — VFS-0027 (17-Dec-2026)

Reviewed the BSE-filed Gujarat Winding Systems Limited (formerly Hi-Tech Winding Systems Limited) FY2024-25 annual report: https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/22082025/5a39dd62-7fe6-455d-8e96-277ee99af3b5.pdf. The report identifies CIN L22122GJ1988PLC010503 and scrip 541627; records the 26-Dec-2024 name-change resolution; names Skyline Financial Services as RTA; records no dividend recommendation and the period-specific Section 125(2) statement; and states no delisting/proposed delisting during FY2024-25. The searchable text did not expose IEPF/suspense terms; that is not proof of no filing or no unclaimed shares. RTA mandate dates and original MCA IEPF-2/4 filing history remain unverified.

Annual-report register recomputation: 350 rows = 14 reviewed + 5 access-restricted + 331 not yet checked; 336 not reviewed. Public issuer-level IEPF disclosure register contains 8 rows; these do not prove original MCA IEPF-2/4 filing history.
