# VARTA Handoff — 404 Provenance Audit + WAP Research Method

**Date:** 2026-12-24  
**Branch:** `research/404-provenance-wap-report-2026-12-24`  
**Production baseline:** `28dd4cfd42024044f71437b6bbca292653bd181e`  
**Status:** Isolated research/documentation branch; not merged; not deployed.

## Completed in this batch

1. Re-read current `main`, open PRs and workflow history before writing.
2. Parsed the two exact-main CSV sources and reconciled 404 distinct rows:
   - 336 issuer-year rows missing `document_url` (331 not yet checked; 5 access restricted).
   - 68 historical RTA-directory rows missing both `evidence_source_url` and `secondary_source_url`.
3. Generated a row-level 404-gap CSV with source row numbers, VARTA IDs, issuer/notice names, FY, status, gap classification and next action.
4. Wrote the WAP-only scientific/financial methodology and data-readiness report. No market data was fabricated; no empirical signal was run because no authorised dataset/provider is available.
5. Preserved HLE-0061's blank optional `last_reviewed` and VFS-0116's unresolved CSE-scrip/SEBI-ISIN relationship. No automatic identity/security join was made.

## Files added

- `data/forgotten-shareholders/research/register-audits/404-provenance-gap-register-2026-12-24.csv`
- `data/forgotten-shareholders/research/register-audits/404-provenance-gap-audit-2026-12-24.md`
- `data/forgotten-shareholders/research/scientific-financial-research-wap-method-2026-12-24.md`
- This handoff.

## Data and methodology controls

- No URLs invented or backfilled.
- Historical SEBI notice is not misrepresented as an RTA appointment or current contact.
- Annual-report identity triage is not counted as annual-report review.
- Daily SMA/EMA use daily `VAvg`/WAP only; missing WAP invalidates the affected value/window and is never replaced by Close.
- No external market data, new package, model, API, credential or investor personal data used.
- Synthetic arithmetic values are labelled synthetic and are not market observations.

## Exact source snapshot

- `issuer-year-coverage.csv`: blob `4593f73418e000c334961692815704a641ca9d7a`
- `issuer-rta-contact-directory.csv`: blob `8def81bc50a8053e4917d1d830a87a2a487d9555`
- `market-data-integration-contract.md`: blob `d7df344852f20e33afbe97e0c9da66ffa6b4d6da`
- Base `main`: `28dd4cfd42024044f71437b6bbca292653bd181e`

## Tests / validation

- Deterministic CSV parsing and whitespace-trimmed blank-field checks completed against the exact source blobs.
- Reconciled gap count: 404 = 336 + 68.
- Synthetic WAP formula arithmetic checked manually in the report.
- No code execution test is claimed; no empirical financial calculation was possible without authorised input data.
- Exact-head GitHub Actions checks must be re-fetched after all files are committed.

## Blockers / next steps

1. Retrieve exact issuer-period annual reports for the 331 not-yet-checked rows from public issuer/exchange sources; classify the five access-restricted rows without bypass.
2. For the 68 historical RTA rows, resolve issuer identity/current status before any RTA search. Do not bulk-fill generic contacts.
3. Obtain the original user-supplied or licensed daily market dataset with `VAvg` and instrument/date keys; then run WAP-only calculations and independent checks.
4. Re-fetch PRs #131–#133, current `main`, this branch head, changed files and exact-head workflow results before further writes.
5. Keep all changes isolated and Draft until independently reviewed. No merge/deployment without explicit approval.

**Principle:** Evidence first, security second, deployment last.
