# Individual Wealth Finder — exact-main checkpoint (12:07 IST)

Repository: https://github.com/ashubagri/Varta  
Main SHA before this handoff: `23f062a2deed5baeef0a64a36acc81a52d119061`

## Work in this batch
- Re-fetched main, recent commits, open PRs, exact-SHA workflows, Finder scenario fixtures, browser test, all-39 structural ledger, provenance ledger, final acceptance report and independent-review checklist.
- Confirmed the prior batch changed `data/forgotten-shareholders/nse-delisting-committee-orders-2016-2018.csv` only: 18 cohort rows now cite NSE Circular CML37794 and preserve the distinction between exchange-level effective delisting and missing individual committee-order/holder-payment evidence.
- No unrelated VARTA work was advanced in this batch.

## Exact-SHA workflow state
- Main SHA checked: `23f062a2deed5baeef0a64a36acc81a52d119061`.
- Finder live acceptance run [51266850349](https://github.com/ashubagri/Varta/actions/runs/51266850349): **success** on this exact SHA.
- Pages build/deployment run [51266848150](https://github.com/ashubagri/Varta/actions/runs/51266848150): **success** on this exact SHA.
- GitLab mirror run [51266850315](https://github.com/ashubagri/Varta/actions/runs/51266850315): **success** on this exact SHA.
- Site checks run [51266850386](https://github.com/ashubagri/Varta/actions/runs/51266850386): **queued** at check time; no pass claimed.
- The browser test file drives all 14 synthetic scenarios through the guided UI and checks local-only personal clues, company-only public search, no-result behavior, storage/URL/request leakage, labels and responsive widths. The exact-SHA live acceptance workflow passed; site-check workflow remains pending.
- An older live acceptance run for parent SHA `69ee337e9fe32c9618a4449d390f64ae487de073` failed and its deployment/mirror runs were cancelled during rapid sequential commits. It is not treated as evidence against the later exact-SHA successful run.

## Data/provenance state
- The configured Finder source list has 39 files. The structural audit ledger currently has 39 rows, but its own contents show only a subset have individual provenance audits; it is not truthful to say all 39 are fully audited.
- The provenance ledger currently contains 24 unique entries and leaves 15 structural files without an individual provenance entry (per latest audited handoff snapshot). Counts must be re-derived from current main before the next audit batch.
- `delisting-evidence-register.csv`: 155 event rows; 144 lack VFS issuer mapping. No speculative name-only mappings were added.
- Identity/security conflicts remain explicitly unresolved where primary evidence is insufficient, including Suven/Cohance CIN transfer history, ACC predecessor-name history and selected historical security continuity.
- Product scope remains public issuer-evidence discovery and official personal-verification guidance, not nationwide personal-investor search.

## Hard blockers
1. Full 39-file individual audit with verified counts, source lineage, vintage/retrieval, missingness and coverage boundaries.
2. Primary-source identity and successor-security lineage conflicts not fully closed.
3. Full exact-main site checks still pending for this SHA.
4. Independent human review issue [#128](https://github.com/ashubagri/Varta/issues/128) remains open, unassigned, and has no independent written report/sign-off. Checklist: `data/forgotten-shareholders/research/independent-reviewer-checklist.md`.
5. User acceptance of final evidence report not yet recorded.

## Next action
- Re-check the queued exact-SHA site-check run; inspect any failure logs and repair only demonstrated defects.
- Continue the next individual provenance audit from the 39-file ledger, selecting a configured source file with no individual provenance record. Re-fetch main and the target file immediately before editing.
- Keep the external reviewer gate open; do not self-certify or declare final acceptance.


## Post-commit provenance ledger reconciliation

After this handoff was committed, the current main provenance and structural CSVs were parsed directly with a quote-aware CSV reader. Both contain 39 data rows; the provenance ledger contains 39 unique register_file values and every structural row has a corresponding provenance entry. This supersedes the older 24-entry / 15-missing-entry statement in the preceding handoff body. The structural status distribution still has 10 rows marked `OPEN — structural count only`; therefore 39/39 files have provenance ledger entries, but not all 39 have a completed source-level freshness, missingness and coverage audit. The remaining 29 rows have individually recorded audit outcomes, several of which explicitly retain source access, primary evidence, or lineage gaps. The 39-file denominator also includes metadata and research-queue files, not 39 verified issuer registers. No claim of complete 39-register acceptance is made.
