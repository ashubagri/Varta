# VARTA Individual Wealth Finder — exact-main run handoff

**Run evidence date:** 21 December 2026, 15:07 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Canonical branch:** `main`  
**Main SHA inspected before this handoff:** `dbb4000fd7298b5a384ff55f96ef703059e205d8`  
**Scope:** Individual Wealth Finder only. No other VARTA work was advanced.

## Repository and concurrency check

- Confirmed the public repository and `main` as the default branch.
- Fetched the current `main` branch head, recent commits, full recursive tree, open pull requests and current Actions runs.
- Latest commits at inspection: `dbb4000` (corrected 39-register totals), `0589518` (aggregate register correction), `55da2a7` (evidence audit and acceptance report).
- The repository has unrelated open PRs, including #120, #118, #98, #90 and others. They were inspected but not merged, edited or advanced.
- `main` was re-fetched immediately before creating this handoff. No force-push or overwrite was used.

## Exact-SHA workflow and deployment evidence

For main SHA `dbb4000fd7298b5a384ff55f96ef703059e205d8`:

| Check | Result | Evidence |
|---|---|---|
| Individual Wealth Finder live acceptance | PASS | [Run 50770376504](https://github.com/ashubagri/Varta/actions/runs/50770376504) |
| VARTA site checks | PASS | [Run 50770376534](https://github.com/ashubagri/Varta/actions/runs/50770376534) |
| GitLab mirror | PASS | [Run 50770376500](https://github.com/ashubagri/Varta/actions/runs/50770376500) |
| GitHub Pages deploy job | PASS | [Run 50770373871](https://github.com/ashubagri/Varta/actions/runs/50770373871) |

Inspected job steps: the Finder live job checked out the exact pushed SHA, waited for the Pages deployment for that SHA, then ran the published Finder journey; all steps passed. Site checks passed HTML/local-link validation, sitemap validation, responsive browser checks and Finder privacy/failure-state browser tests. The Pages build and deploy jobs both passed.

The current source contains:
- `individual-wealth-finder.html` — guided privacy-first Finder;
- `forgotten-shareholders.html` — Forgotten Shareholders entry point;
- synthetic fixture catalogue and unit/browser/live test modules;
- `.github/workflows/individual-wealth-finder-live.yml` — exact-SHA live acceptance gate;
- the public issuer evidence registers and historical issuer/security evidence files.

## Fresh official-source check

A fresh public-web search was performed during this run.

- MCA's IEPF-related services page lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, the search service and nodal-officer lookup as distinct services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- The Ministry of Corporate Affairs' PIB release dated **10 May 2025** confirms the IEPFA search facility at https://iepfa.gov.in/login and explains the distinction between checking transfer status, physical-share verification and contacting the issuer/RTA: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2128092
- The current product links already include the IEPFA login, MCA services, MCA claimant FAQ, NSDL and CDSL routes. No private login, CAPTCHA or restricted investor-wise data was accessed.
- The MCA data-framework evidence already recorded in the repository classifies investor-level IEPF datasets as restricted access. The public product must therefore remain an issuer-evidence discovery and official hand-off tool, not a private investor-record search engine.

## Current product coverage and boundaries

- All **39 of 39 configured public source registers** loaded in the tested healthy-source scenario. This denominator describes VARTA's configured registers only; it is not a denominator of all Indian issuers or investors.
- Personal clue handling and synthetic privacy checks are designed to keep private clues out of URLs, public indexes, telemetry and browser storage. No real personal identifiers were introduced in this run.
- Candidate/company matches remain research leads, not proof of ownership or entitlement. Missing records do not mean that no holding exists.
- IEPF, issuer-held unpaid dividend, physical folio, suspense/unclaimed account and demat/depository routes remain separate.

## Remaining release blockers

The latest exact-SHA Actions runs are green, but the full product should not be declared nationwide-complete or final-accepted:

1. The 39 configured registers are not a complete national issuer/investor denominator. Publish only the bounded coverage statement and per-register freshness that can be evidenced.
2. The synthetic journeys exercise the configured scenarios, but cannot establish discovery of real restricted investor-wise records. Personal verification remains with the official issuer/RTA, MCA/IEPFA and depository routes.
3. Historical issuer, successor and security links require primary-source reconciliation; unresolved/conflicting edges must remain visible and must not be promoted to verified.
4. A genuinely independent privacy, false-positive and accessibility review is still needed beyond repository-authored automated checks.
5. Fresh direct web fetches of the two GitHub Pages URLs failed in the web access service during this run. The exact-SHA Playwright live acceptance workflow passed against the published site, but this run does not claim a separate successful external web fetch.

## Files changed in this run

- Added this handoff only: `data/forgotten-shareholders/handoffs/2026-12-21-1507-individual-wealth-finder-run.md`.
- No application code, unrelated workstream, PR or dataset was changed.

## Next action

Continue the Finder-only release gate: obtain independent review of privacy/false-positive/accessibility behaviour, reconcile only Finder-relevant issuer/security evidence against primary sources, and keep the configured-register coverage/freshness ledger explicit. Re-fetch `main` and reconcile before every further edit. Do not resume any other VARTA work until all ten acceptance criteria are evidenced.

No registrar was contacted, no email was sent, no claim was submitted and no representation was made.
