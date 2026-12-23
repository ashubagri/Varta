# Individual Wealth Finder — 10:02 IST ledger-path reconciliation

Repository: https://github.com/ashubagri/Varta
Verified main SHA before this handoff: `631e308ab1c7007ca28615a5a7b63474b2bc0da2`

## Current-main and workflow verification
- Re-fetched `refs/heads/main`; exact head was `631e308ab1c7007ca28615a5a7b63474b2bc0da2`.
- Repository is public; default branch is `main`.
- Exact push workflows for this SHA all completed successfully:
  - Site checks: run 51238497736 — success.
  - Individual Wealth Finder live acceptance: run 51238497758 — success.
  - GitLab mirror: run 51238497648 — success.
  - CodeQL: run 51238498602 — success.
- These results apply to `631e308ab1c7007ca28615a5a7b63474b2bc0da2` only.

## Material reconciliation
The prior 09:01 handoff said the consolidated ledger paths returned 404 and should be located. That statement was incorrect: the recursive main tree and direct fetch now confirm both files exist at:
- `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv`
- `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`

Re-fetched from `631e308ab1c7007ca28615a5a7b63474b2bc0da2`:
- Structural audit: 40 lines = header + 39 configured-file records.
- Source provenance audit: 19 lines = header + 18 individual provenance records.
- Provenance records have mixed outcomes: OPEN, individual audit recorded, and metadata-only audited. The 18 records must not be described as 18 fully verified public issuer registers.
- Structural ledger confirms 39 configured files. It includes metadata-only files such as official-data-access-register.csv and provider seed data such as rta-directory.csv; these are not 39 external public issuer datasets.
- The final acceptance report currently in main is explicitly based on older SHA `0589518f4685e08daa7021934f2deff49482014a`; it is not an acceptance report for current main.

## Files changed in this batch
- This handoff only. No source data, register rows, product code or test code changed.

## Tests/deployments
- No new tests or deployment were triggered by this handoff-only change.
- Parent SHA `631e308ab1c7007ca28615a5a7b63474b2bc0da2` has the four successful exact-SHA workflows listed above. The new handoff commit requires its own push-triggered checks.

## Blockers
- 21 configured-file records in the structural inventory still lack individual provenance rows (39 structural records versus 18 provenance records); some of the 18 provenance rows are metadata-only and not public issuer datasets.
- Existing provenance rows have differing snapshot SHAs; they need controlled reconciliation before being treated as a single current audit baseline.
- ACC former-name and Suven/Cohance CIN/ROC questions and selected historical ISIN/security continuity conflicts remain open.
- Independent reviewer issue #128 remains open with zero comments; no external human sign-off exists.
- Current exact-main success does not close the independent review or data-lineage gates.

## Next action
Reconcile the 39 structural rows against the 18 provenance rows by exact filename, preserving the existing source notes and snapshot lineage. Prioritize the remaining files with official primary sources available, and update only after re-fetching main and affected files. Keep the 39-file denominator separate from counts of external public issuer registers. Continue the synthetic UI/privacy/accessibility evidence and request independent external review.

## Product boundary
Public issuer-level evidence discovery plus official personal-verification guidance. Private holder/family/address/certificate clues remain local. A company match is only a lead, not proof of ownership or entitlement. This is not an exhaustive nationwide personal-investor search engine.
