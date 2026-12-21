# VARTA Individual Wealth Finder — 17:00 exact-main automation handoff

**Evidence date:** 21 December 2026, 17:00 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Parent main SHA re-fetched immediately before write:** `f9a2047c770715b1a496b408715c48cfc8242488`  
**Scope:** Individual Wealth Finder only.

## Start-of-run repository audit
- Confirmed public repository, default branch `main`, and push permission.
- Latest main commit at re-fetch: `f9a2047c770715b1a496b408715c48cfc8242488`.
- Inspected recent commit history and PR search results. PR #98 remains open and unrelated; previously merged Finder PRs #126 and #127 remain in history. No unrelated PR was modified or merged.
- No feature code or source data was changed in this run.

## Exact-SHA workflow results for f9a2047c770715b1a496b408715c48cfc8242488
- Finder live acceptance, run 50782315380: **SUCCESS**. Job `live-browser-acceptance` passed checkout of exact pushed commit, Playwright Chromium setup, wait for exact commit Pages deployment, and published Finder journey test.
  https://github.com/ashubagri/Varta/actions/runs/50782315380
- VARTA site checks, run 50782315427: **SUCCESS**. HTML/local-link checks, XML sitemap validation, shareholder mobile/tablet rendering, and Finder privacy/failure-state browser tests passed.
  https://github.com/ashubagri/Varta/actions/runs/50782315427
- GitLab mirror, run 50782315328: **SUCCESS**.
  https://github.com/ashubagri/Varta/actions/runs/50782315328
- No separate Pages deployment workflow run was returned for this push event. The Finder live-acceptance job's explicit exact-commit deployment wait and published-journey test passed.

## Independent live URL attempt
On 21 December 2026, an independent web fetch attempt failed with an internal access error for both:
- https://ashubagri.github.io/Varta/forgotten-shareholders.html
- https://ashubagri.github.io/Varta/individual-wealth-finder.html

This is a failed independent fetch, not proof of an outage. The GitHub Actions live-browser test passed; independent third-party audit remains outstanding.

## Fresh official-source research — 21 December 2026
- MCA IEPF services directory lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, investor search and nodal-officer lookup:
  https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA IEPF FAQ describes company filing workflows and investor-wise spreadsheet attachments. Do not expose or ingest restricted investor-wise attachments as public source data:
  https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA nodal-officer search is based on the latest IEPF-2 and expressly advises verification with the concerned company; it is not for legal use:
  https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
- Government guidance identifies the IEPFA investor search at https://iepfa.gov.in/login. Personal investor-level verification remains on the official service:
  https://www.pib.gov.in/PressReleasePage.aspx?PRID=2128092
- PIB's 7 August 2026 release described Portal 2.0 with a proposed UAT/training/pilot roadmap. The release is not evidence that every proposed feature is live:
  https://www.pib.gov.in/newsite/erelcontent.aspx?lang=2&reg=48&relid=292998

## Coverage and privacy boundary
- Existing project handoff reports 39 configured public source registers and 2,821 mixed evidence/workqueue/candidate rows. These are not a nationwide issuer or investor denominator and not 2,821 verified issuers or personal matches.
- Public issuer-level evidence is distinct from personal investor search. No restricted IEPF investor-wise records, private folios or demat accounts are searched.
- Personal clues remain browser-local according to merged PR #126's specification; no sensitive identifiers should enter public Git, shared indexes, URLs, logs or analytics.
- Missing matches do not establish absence of holdings. Leads do not establish ownership or entitlement.

## Files changed in this run
- Added only this handoff: `data/forgotten-shareholders/handoffs/2026-12-21-1700-individual-wealth-finder-run.md`.
- No other project, case study, automation, PR, data register or cosmetic work was advanced.
- No emails sent, registrars contacted, forms submitted or representations made.

## Remaining release gates / next action
1. Obtain independent review of privacy threat model, false-positive controls and accessibility.
2. Verify the complete requested synthetic scenario set is present and exercised, especially joint holders, deceased-holder/legal-heir, old-address, common-name and restricted-data cases.
3. Publish supportable per-register freshness and source coverage denominators; do not imply nationwide completeness.
4. Validate historical issuer/successor/security links against primary evidence and retain conflicts.
5. Continue exact-main mobile/desktop and independent live URL verification. Before each edit, re-fetch main and reconcile concurrent commits.
6. Publish the final acceptance report only when all ten criteria have evidence.

No unrelated VARTA work may resume before full Finder acceptance.
