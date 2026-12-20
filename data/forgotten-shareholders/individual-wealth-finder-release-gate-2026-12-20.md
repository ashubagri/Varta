# Individual Wealth Finder — release-gate report

**Review date:** 2026-12-20 (Asia/Kolkata)  
**Reviewed main SHA:** `e8af20fa5268e6554bda3fb9863cbf1c45a76077`  
**Status:** **NOT ACCEPTED — release gate remains open.** This report records verified test results and remaining product gaps; it is not a declaration of completion.

## Work completed in this run

- Audited the latest `main` commits before editing and left all 14 open pull requests untouched.
- Fixed the live-browser privacy assertion in `tools/test_individual_wealth_finder_live.py`: the assertion lowercased rendered text but still expected uppercase `VARTA`. The corrected comparison is case-consistent.
- Committed the correction to `main` as `e8af20fa5268e6554bda3fb9863cbf1c45a76077`.
- Confirmed Pages build/deployment run [50657525321](https://github.com/ashubagri/Varta/actions/runs/50657525321) succeeded for that exact SHA.
- Confirmed live browser acceptance run [50657527846](https://github.com/ashubagri/Varta/actions/runs/50657527846) succeeded for that exact SHA. Its Playwright test passed the Forgotten Shareholders → Finder click-through, 390px mobile and 1366px desktop layouts, official links, Hindi/Marwari presence, synthetic clue privacy, no URL/storage/cookie/network leakage, and clear/reset.
- Confirmed site checks run [50657527886](https://github.com/ashubagri/Varta/actions/runs/50657527886) succeeded for that exact SHA, including compilation, local HTML/link checks, sitemap validation, mobile/tablet shareholder-page checks, and Finder privacy/failure-state browser tests.
- GitLab mirror run [50657527803](https://github.com/ashubagri/Varta/actions/runs/50657527803) and push workflow [50657526493](https://github.com/ashubagri/Varta/actions/runs/50657526493) succeeded.

## Acceptance matrix

| # | Requirement | Status | Evidence / gap |
|---|---|---|---|
| 1 | Forgotten Shareholders entry → Finder on mobile and desktop | **Pass (tested widths)** | Live Playwright click-through at 390px and 1366px; site checks also cover mobile/tablet. |
| 2 | Optional clues without sensitive identifiers entering public systems | **Partial** | Local-tab-only clue fields and synthetic privacy tests pass. No secure server-side personal-data workflow is enabled or required. |
| 3 | Search all integrated lawful public issuer datasets with exact coverage/freshness | **Partial / not accepted** | Current interface loads issuer-level public registers and discloses their limited scope. It is not a nationwide person-level search. A verified nationwide issuer universe, denominator and freshness ledger for every adapter are not established in this release report. |
| 4 | Correct official investor-level verification hand-offs | **Pass for documented routes; broader validation pending** | IEPFA, MCA, issuer/RTA, NSDL/CDSL routes are linked; the IEPFA search is distinct from issuer-level public disclosures. Current live form fields and access requirements must always be confirmed at the official portal. |
| 5 | Evidence-backed candidate matches with rationale, confidence and verification path | **Partial** | Public company evidence is shown as research leads, with non-ownership disclaimers. Full person-level candidate ranking is not available because private investor records are not searched. |
| 6 | Primary-evidence historical issuer/successor/security links and visible conflicts | **Partial** | Historical-name and duplicate-CIN safeguards exist in the current test suite. Complete security/ISIN/successor trail coverage is not demonstrated. |
| 7 | Distinct classification of issuer-held dividend, IEPF, physical, demat and suspense paths | **Partial** | Guidance distinguishes these routes, but separate end-to-end fixtures for every requested category are not all demonstrated by the current live test. |
| 8 | No personal data in public Git/indexes/URLs/logs/analytics | **Pass for tested browser boundary** | Synthetic live test verifies no URL, local/session storage, cookie, request URL or request-body leakage. No server-side personal-data feature is enabled. |
| 9 | Accessibility, links, error/no-result states, automated tests, CI, Pages and live checks | **Partial** | Current site and live acceptance workflows pass. Full scenario coverage and a complete independent accessibility/security audit are not evidenced by these workflows alone. |
| 10 | Durable main commit, exact SHA and cross-device handoff | **Pass for this checkpoint** | This report and handoff are committed on main; future changes must refresh main and update both. |

## Public-source boundary

The feature must continue to distinguish company-filed issuer-level material from personal investor-level lookup. MCA lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and the Search Unclaimed/Unpaid Amount and Shares service on its official IEPF services page: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html. The IEPFA search facility offers personal search routes described by government guidance, including PAN, basic information, or company name with demat ID/folio; these must remain on the official service: https://iepfa.gov.in/login. Legacy MCA help describing older search fields is not proof that the current interface still accepts those exact combinations. No restricted investor-wise filing, login, CAPTCHA or private database is to be scraped or bypassed.

## Remaining blockers before acceptance

1. Build and publish a source-coverage ledger that enumerates each integrated public dataset, issuer/row denominator, date vintage, last successful retrieval, failed/inaccessible sources and evidence status. Do not use the 39/39 adapter test count as a nationwide issuer coverage denominator.
2. Add distinct synthetic end-to-end fixtures for father vs husband relationship, old-address disambiguation, joint holders, physical folio, issuer-held unpaid dividend, IEPF-transferred shares, demat/DP hand-off, suspense account, deceased holder/legal-heir route and restricted/missing evidence.
3. Demonstrate matching explanations and false-positive handling against those fixtures; keep name-only matches as leads, never ownership conclusions.
4. Complete primary-evidence review of the issuer/security/successor paths surfaced by the Finder and preserve unresolved conflicts.
5. Complete a documented privacy/accessibility review beyond the current browser leakage checks, including retention/deletion and access-control requirements before any server-side personal-data feature is considered.
6. Re-run the full acceptance suite on the final reconciled main SHA and publish a final acceptance report only if every criterion is supported by evidence.

## Next action

Continue only the Individual Wealth Finder. Start with the source-coverage ledger and missing synthetic scenario fixtures in disjoint Finder-owned files; fetch latest `main` before each edit, reconcile concurrent changes, then rerun tests, Pages and live browser checks. Do not resume unrelated VARTA work until every acceptance criterion passes.
