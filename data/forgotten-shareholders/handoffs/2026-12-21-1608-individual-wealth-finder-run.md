# VARTA Individual Wealth Finder — exact-main run handoff

**Run evidence date:** 21 December 2026, 16:08 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Parent main SHA inspected immediately before write:** `8bc7dd1b292a8b8743c6c61c610d17e64b557a6e`  
**Scope:** Individual Wealth Finder only.

## Repository and concurrency check
- Re-fetched repository metadata and latest main history. Default branch is main.
- Inspected open PRs: #120, #118, #98, #90 and older CSE/research/dependency PRs remain open; no unrelated PR was edited, merged or advanced.
- Inspected latest Actions runs. No application code was changed in this run.

## Exact-SHA CI and deployment
For `8bc7dd1b292a8b8743c6c61c610d17e64b557a6e`:
- Finder live acceptance: PASS — https://github.com/ashubagri/Varta/actions/runs/50771796675
- VARTA site checks: PASS — https://github.com/ashubagri/Varta/actions/runs/50771796589
- GitHub Pages deployment: PASS — https://github.com/ashubagri/Varta/actions/runs/50771793920
- GitLab mirror: PASS — https://github.com/ashubagri/Varta/actions/runs/50771796836
- Handoff workflow: PASS — https://github.com/ashubagri/Varta/actions/runs/50771795237

These are automated results attached to the exact main SHA, not an independent third-party audit.

## Fresh official-source research — 21 December 2026
1. MCA's official IEPF services directory lists IEPF-1, IEPF-1A, IEPF-2 (unclaimed/unpaid amounts), IEPF-4 (shares transferred and unpaid dividend not transferred), IEPF-5 (claim application), search and nodal-officer lookup: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
2. MCA FAQ describes mandatory investor-wise Excel attachments in IEPF-2 and IEPF-4 filing workflows. Public filing information and investor-wise attachments must not be conflated: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
3. MCA says nodal-officer search is based on the latest IEPF-2 and should be verified with the concerned company; it is not for legal use: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
4. Government guidance identifies the IEPFA Search Facility at https://iepfa.gov.in/login. Personal investor verification remains on the official service: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2128092
5. A PIB release dated 7 August 2026 described Portal 2.0 through a proposed UAT/training/pilot roadmap. Do not claim proposed capabilities or launch milestones are live without newer official confirmation: https://www.pib.gov.in/newsite/erelcontent.aspx?lang=2&reg=48&relid=292998

## Coverage and limitations
- The latest committed work reports 39/39 configured public source registers loaded in a healthy-source test. This is not a nationwide issuer or investor denominator.
- VARTA searches public issuer-level evidence only; it does not search restricted investor-wise IEPF records, private folios or demat accounts.
- A missing result does not prove no holding exists. Candidate matches are leads, not proof of ownership or entitlement.
- IEPF transfers, issuer-held unpaid dividends, physical folios, suspense accounts and demat/depository routes must remain separately classified.

## Independent live URL check
The web access service returned an internal access error for both:
- https://ashubagri.github.io/Varta/forgotten-shareholders.html
- https://ashubagri.github.io/Varta/individual-wealth-finder.html

This is a failed external fetch attempt, not proof the site is down. Exact-SHA Actions live-browser acceptance and Pages deployment passed. Do not describe the separate web fetch as successful.

## Files changed
- Added only this handoff: `data/forgotten-shareholders/handoffs/2026-12-21-1608-individual-wealth-finder-run.md`.
- No feature code, datasets, unrelated workstreams, PRs or automation definitions changed.
- No email sent, registrar contacted, claim filed or representation made.

## Remaining acceptance work and next action
1. Obtain independent review of privacy threat model, false-positive controls and accessibility.
2. Verify all requested synthetic scenarios are present and exercised: father/husband distinction, joint holders, old addresses, duplicate names, issuer rename/merger, physical folio, IEPF transfer, unpaid dividend, demat handoff, missing/restricted sources, false positives and deceased-holder/legal-heir route.
3. Publish per-register freshness and source coverage denominators where supportable; never equate 39/39 configured registers with nationwide coverage.
4. Reconcile historical issuer/successor/security links only against primary evidence and preserve conflicts.
5. Re-fetch main before every edit, reconcile concurrent changes, rerun tests and publish final acceptance only when every criterion is evidenced.

No other VARTA work may resume before full Finder acceptance.
