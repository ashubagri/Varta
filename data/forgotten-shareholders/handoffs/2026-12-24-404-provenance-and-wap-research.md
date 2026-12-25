# VARTA Handoff — 404 Provenance Audit + WAP Research Method

**Date:** 2026-12-24  
**Branch:** `research/404-provenance-wap-report-2026-12-24`  
**Production baseline:** `28dd4cfd42024044f71437b6bbca292653bd181e`  
**Status:** Isolated research/documentation branch; PR #134 is open as Draft; not merged; not deployed.
**PR:** https://github.com/ashubagri/Varta/pull/134
**Last fully content-validated head before this handoff refresh:** `1954801f74bd3cee84606c4c6458f66300fe5a8e`.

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
- Repository branch-protection endpoint reports `protected: false`; do not claim enforced review/check protection is active.

## Exact remediation commits

- Gap CSV first commit: `054d22f27eb5e21cc02911c0c788f7000bf930fd`
- Gap audit first commit: `5bf446c15fa45638bd8df9283f510e77164f8f20`
- Scientific report first commit: `9399f5d04ca55250dbd40dade3bae59febc40cea`
- Handoff first commit: `c1895b68648e64ddaa864df4ed44ded7e63abb52`
- Audit count correction: `de14d2b3e3e0071609887cc894175ad9027063a5`
- WAP formula rendering correction: `8687549c26c668b0b39cf48c114797203c705350`
- HLE-0061 wording correction: `2925274f5fccfea67d11fbdd571adfcb0403205e`
- Final formula-delimiter cleanup: `1954801f74bd3cee84606c4c6458f66300fe5a8e`

## Tests / validation

- Deterministic CSV parsing and whitespace-trimmed blank-field checks completed against the exact source blobs.
- Reconciled gap count: 404 = 336 + 68.
- Synthetic WAP formula arithmetic checked manually in the report.
- No code execution test is claimed; no empirical financial calculation was possible without authorised input data.
- Exact-head GitHub Actions runs for content head `1954801f74bd3cee84606c4c6458f66300fe5a8e`: [site checks 51545765992](https://github.com/ashubagri/Varta/actions/runs/51545765992) queued; [PR gate 51545759183](https://github.com/ashubagri/Varta/actions/runs/51545759183) queued; [GitLab mirror 51545759064](https://github.com/ashubagri/Varta/actions/runs/51545759064) pending. These are not passes. Re-fetch after this handoff refresh commit.

## Blockers / next steps

1. Retrieve exact issuer-period annual reports for the 331 not-yet-checked rows from public issuer/exchange sources; classify the five access-restricted rows without bypass.
2. For the 68 historical RTA rows, resolve issuer identity/current status before any RTA search. Do not bulk-fill generic contacts.
3. Obtain the original user-supplied or licensed daily market dataset with `VAvg` and instrument/date keys; then run WAP-only calculations and independent checks.
4. Re-fetch PRs #131–#133, current `main`, this branch head, changed files and exact-head workflow results before further writes.
5. Keep all changes isolated and Draft until independently reviewed. No merge/deployment without explicit approval.

**Principle:** Evidence first, security second, deployment last.
