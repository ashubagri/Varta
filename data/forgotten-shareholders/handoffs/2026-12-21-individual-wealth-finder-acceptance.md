# Individual Wealth Finder — cross-device acceptance handoff

**Checkpoint:** 21 December 2026, 00:08 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Canonical branch:** `main`  
**Main SHA inspected before this handoff:** `2bf994fb8b2e00d2f8cb3e664eb6a302aff75445`  
**Priority:** Individual Wealth Finder remains the only VARTA development workstream. No unrelated PR, case dossier, issuer research batch, SEO/analytics or cosmetic work was advanced in this run.

## 1. Current repository state

- Main head: `2bf994fb8b2e00d2f8cb3e664eb6a302aff75445`, commit message `Refresh MCA OGD candidates and sync status`.
- The latest commit changes only `data/forgotten-shareholders/ogd-sync-status.json`; it records a successful no-op against the existing 70-name SEBI 1999 starter cohort. Zero issuer rows were queried in that run. The underlying OGD data cutoff remains 3-Nov-2023; this is not a national issuer denominator.
- Finder implementation remains in `individual-wealth-finder.html`; the entry link is in `forgotten-shareholders.html`.
- The public Finder loads 39 fixed issuer/source CSV registers. The 2,821-row release snapshot is a mixed total of issuer evidence, candidate, workqueue and metadata records—not 2,821 verified issuers, investors or recoverable claims. Four metadata registers are not used for company-name matching. There is no validated nationwide denominator.
- Public personal-investor records, private demat data and restricted investor-wise IEPF attachments are not searched or copied. Personal clue fields remain local to the browser tab; the company clue is the public issuer-register search input.

## 2. Current release evidence

- GitHub Pages deployment for main SHA `2bf994fb8b2e00d2f8cb3e664eb6a302aff75445`: [run 50663871975](https://github.com/ashubagri/Varta/actions/runs/50663871975) — success.
- Main push workflow for that SHA: [run 50663872602](https://github.com/ashubagri/Varta/actions/runs/50663872602) — success.
- Previous full VARTA site checks: [run 50658087991](https://github.com/ashubagri/Varta/actions/runs/50658087991) — success on `198a6fae050a65026b48ba3a2a525a5abf045119`.
- Previous post-deployment live Finder Playwright acceptance: [run 50658087966](https://github.com/ashubagri/Varta/actions/runs/50658087966) — success on the same `198a6fae050a65026b48ba3a2a525a5abf045119` SHA. Its steps confirm successful deployment wait and published Finder journey test at 390px mobile and 1366px desktop, official links, Hindi/Marwari presence, synthetic local clues, no URL/storage/cookie/network leakage and clear/reset.
- Current independent live content fetch (21-Dec-2026) succeeded for:
  - https://ashubagri.github.io/Varta/individual-wealth-finder.html
  - https://ashubagri.github.io/Varta/forgotten-shareholders.html
  The landing page contains the Finder link; the Finder contains the clue workflow, public-register disclosure, privacy boundary, Hindi and Marwari guidance, official IEPFA/MCA/depository hand-offs and result-category explanations. This is content verification, not a separate interactive browser session.
- Direct page-open through a separate web reader is not reliable for GitHub Pages in this environment. The successful TinyFish content fetch returned both pages with no per-URL errors.
- The latest main SHA has not yet received a new Finder-specific live Playwright run or fresh site-check run. The last successful live Playwright evidence is for the preceding code SHA; the only intervening commit is the OGD sync-status JSON no-op. Re-run automated checks on this exact checkpoint before claiming final acceptance.

## 3. Current product boundary and acceptance

The Finder is a privacy-preserving public issuer evidence discovery tool and official verification guide. It is not a nationwide person-wise investor matching engine. It must never claim that an absent public match proves absence of shares or dividends.

The current page accepts optional local notes for name variations, father/husband relationship, former locality, company, non-identifying certificate clues, holding category and holder status. It does not transmit or match private name/family/address clues against investor-wise records. Only public issuer evidence is searched using the company clue. Exact personal ownership and entitlement must be verified by the issuer/RTA, IEPFA/MCA or authorised depository route.

The existing completion report records 39 public registers, mixed-row coverage, explainable issuer-name matching, confidence/evidence labels, duplicate-CIN separation, unsafe-link rejection, partial-source handling, no-result handling and privacy/accessibility tests. The separate older release-gate file still says NOT ACCEPTED and is an earlier checkpoint; do not treat that stale report as the latest state without reconciling its chronology.

### Remaining acceptance controls

1. Re-run full Python unittest discovery, site/link/sitemap/responsive checks, Finder browser tests, privacy-leak checks, CodeQL and Pages deployment against the latest main SHA after this handoff.
2. Re-run the live post-deployment Finder Playwright test against the exact current SHA, not only the prior code SHA.
3. Verify each synthetic scenario required by the product brief: exact/variant names; father vs husband distinction; old address; joint holders; duplicate/common names; old company/merger; physical folio; IEPF transfer; unpaid dividend; demat hand-off; missing/restricted data; false-positive candidate; deceased holder/legal-heir route. Do not treat a general browser pass as proof of each scenario unless the fixture and assertion exist.
4. Verify primary evidence for each historical issuer/successor/security relationship and retain unresolved conflicts. Do not infer ISIN continuity from a name change.
5. Keep source coverage and freshness denominators honest. The 39-register count is not a national issuer denominator. The 70-name OGD checkpoint is not national ingestion.
6. Keep private data server-side disabled unless the threat model, consent, encryption/key management, access control, retention/deletion, audit and incident-response requirements have been implemented and independently reviewed.
7. Do not claim user acceptance; the user has not yet provided final acceptance.

## 4. Official route research refreshed 21-Dec-2026

- MCA IEPF-related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, and Search Unclaimed/Unpaid Amount and Shares. Company filing forms must remain distinct from personal investor search.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — explains form purposes and IEPF-4 filing attachments. Original investor-wise attachments are not to be scraped or republished.
- IEPFA official login/search entry: https://iepfa.gov.in/login. Government guidance describes searches by PAN, basic information, or company name with demat/folio clue; use the live official interface and do not assume legacy MCA fields remain unchanged.
- PIB official guidance: https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&id=156739&lang=1&reg=3 — explains the IEPFA search facility and seven-year transfer context.
- MCA legacy help PDF: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45 — describes older investor name/father-husband and folio search combinations; label as legacy guidance, not current UI proof.
- Demat holdings must be checked by the investor using their own NSDL/CDSL/Depository Participant statement and authorised service request. VARTA must never request credentials or access private accounts.

## 5. Next action

Fetch latest main again. Inspect the new commit, PR queue and workflows. Run the full acceptance suite and the live Finder test on the exact current SHA. Fix only Finder-owned files, re-fetch main before every edit, reconcile concurrent changes and preserve all unrelated PRs untouched. Publish an acceptance decision only when every criterion is supported by current evidence; otherwise record each remaining blocker and exact next step.

No email, registrar contact, claim submission or representation was made in this run.
