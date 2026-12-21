# Individual Wealth Finder — scheduled run handoff

**Run date:** 2026-12-21 (Asia/Kolkata)  
**Verified main SHA before this handoff:** `8f5f0d6be08d54f2a25dfbeae7604e3c28d7be0f`  
**Priority:** Individual Wealth Finder only  
**Acceptance:** NOT ACCEPTED — release gate remains open.

## Repository state inspected

- Public repository: https://github.com/ashubagri/Varta
- Default branch: `main`; latest branch SHA fetched immediately before this handoff: `8f5f0d6be08d54f2a25dfbeae7604e3c28d7be0f`.
- The branch API reports branch protection disabled. No force-push was used.
- Open pull requests were inspected. PRs #120 (corporate-action calculator), #118 (case validation), #98 (Nexome dividend case) and other non-Finder PRs remain open and untouched. No unrelated PR was merged or advanced.
- The Individual Wealth Finder live acceptance, site checks and GitLab mirror are enabled.

## Exact-SHA workflow results

All three push-triggered workflows for `8f5f0d6be08d54f2a25dfbeae7604e3c28d7be0f` completed successfully:

| Workflow | Run | Conclusion |
|---|---:|---|
| Individual Wealth Finder live acceptance | [50729027208](https://github.com/ashubagri/Varta/actions/runs/50729027208) | success |
| VARTA site checks | [50729027092](https://github.com/ashubagri/Varta/actions/runs/50729027092) | success |
| GitLab mirror | [50729027170](https://github.com/ashubagri/Varta/actions/runs/50729027170) | success |

These are the exact current-main SHA's runs, not results copied from an older parent. The live acceptance workflow checks out the pushed SHA, waits for the successful Pages deploy job for that SHA, and runs the published Finder Playwright journey.

## Current implementation audit

Inspected:
- `individual-wealth-finder.html`
- `forgotten-shareholders.html`
- `tools/test_individual_wealth_finder.py`
- `tools/test_individual_wealth_finder_browser.py`
- `tools/test_individual_wealth_finder_live.py`
- `tools/test_individual_wealth_finder_synthetic_scenarios.py`
- `.github/workflows/individual-wealth-finder-live.yml`
- `data/forgotten-shareholders/individual-wealth-finder-data-model.md`
- `data/forgotten-shareholders/individual-wealth-finder-release-gate-2026-12-20.md`

The browser test already exercises real Chromium interactions at 360, 390, 768, 1280 and 1366 CSS-pixel widths; navigation from the Forgotten Shareholders page; labels, keyboard skip-link, landmarks, live regions and selected contrast checks; synthetic private clues; absence of personal values from URLs, storage, cookies and requests; no-result behavior; company-name normalization; former-name/successor lookup; and further historical issuer aliases. This is materially more than a fixture-catalogue test, but it does not demonstrate every one of the 14 scenarios as a complete independent end-to-end personal recovery workflow. The dedicated live test checks the published site; the local browser test covers more interactions.

The page loads 39 fixed public issuer-level CSV registers. The test that checks 39 configured CSV sources is an adapter/configuration count, not a national issuer universe or coverage denominator. The current UI correctly discloses that a nationwide company/investor denominator is unavailable. Exact per-register row counts, freshness and failed retrievals still need a durable ledger.

Personal clues remain in page memory and are not transmitted; public company evidence matching is separate from personal investor verification. No restricted investor-wise filing or private account is accessed. A possible company match is not proof of ownership or entitlement.

## Fresh official-source findings checked this run

1. MCA IEPF services page lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, Search Unclaimed/Unpaid Amount and Shares, and the nodal-officer directory:  
   https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
2. MCA IEPF FAQ describes IEPF-2 as the statement of unclaimed/unpaid amounts and IEPF-4 as the statement of shares transferred plus information on shares and unclaimed/unpaid dividend not transferred to IEPF; IEPF-5 is the investor claim form:  
   https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
3. MCA nodal-officer search expressly says its details are based on the latest IEPF-2 submitted, cannot be used for legal purposes, and should be verified through the concerned company's nodal officer:  
   https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
4. MCA General Circular 07/2024, dated 17 July 2024, documents the merger of IEPF-3 into IEPF-4 and IEPF-7 into IEPF-1 in MCA V3:  
   https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open

Restricted investor-wise filing attachments must not be copied into VARTA indexes. Official service distinctions and historical form transitions must be shown with source dates.

## Acceptance matrix — current disposition

| Criterion | Status |
|---|---|
| 1. Forgotten Shareholders → Finder on mobile/desktop | Tested in browser; live journey passed |
| 2. Optional clues without public transmission | Browser privacy checks passed for tested fields |
| 3. All integrated public registers with exact coverage/freshness | Partial; 39 files are not a national denominator; per-source row/freshness ledger missing |
| 4. Official investor-level hand-offs | Implemented/documented; current portal routes need periodic verification |
| 5. Evidence-backed candidate rationale and false-positive controls | Partial; public issuer leads are not personal ownership matches |
| 6. Primary-evidence historical issuer/security/successor links | Partial; full trail audit and conflicts ledger not demonstrated |
| 7. Separate issuer dividend, IEPF, physical, demat and suspense paths | Guidance present; every category needs explicit scenario-level interaction assertions |
| 8. No personal data in public indexes/URLs/logs/analytics | Browser tests pass for inspected request/storage boundary; independent review remains |
| 9. Accessibility, links, errors, tests, CI, Pages and live verification | Current workflows pass; full independent audit and scenario matrix remain |
| 10. Exact main SHA and cross-device handoff | This handoff records exact parent SHA; resulting commit SHA to be recorded after commit |

## Next action

Continue only Individual Wealth Finder work:
1. Extend Playwright tests so every synthetic scenario asserts visible UI result category, explanation, evidence state and official next-step route, not just catalogue presence.
2. Produce a source-by-source coverage ledger with source ID/title/publisher/URL, retrieval timestamp, publication vintage, HTTP/result state, row count and denominator availability; do not invent a denominator where none exists.
3. Audit primary evidence for historical issuer, CIN, ISIN, merger and successor links; retain conflicts.
4. Run privacy and accessibility review, then rerun exact-SHA Python, site, Pages and live browser acceptance.
5. Publish final acceptance only when all ten criteria are evidenced.

Do not merge or advance unrelated PRs, case dossiers, national issuer research, hydrogen, SEO/analytics or cosmetic work. Do not contact registrars, send emails, submit claims or access restricted investor records.
