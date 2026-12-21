# Individual Wealth Finder — 22 Dec 2026 register-baseline correction

**Main SHA before this handoff:** `0f6b0cef92c022fd70c3c0b09a38bcb52be2491d`  
**Repository:** https://github.com/ashubagri/Varta  
**Scope:** Individual Wealth Finder only.

## Diagnosis

Inspected the exact job log for [site checks run 50905134582](https://github.com/ashubagri/Varta/actions/runs/50905134582), job 157135269264. Python compilation and the OGD importer help check both succeeded. The workflow failed in the unit-test step, not compilation.

The failing regression test was `test_all_39_public_registers_match_audited_row_counts_and_have_no_exact_duplicate_rows`:
- `national-source-coverage-register.csv` contained 11 data rows; the test expected 10.
- The expected mixed-row total was stale at 2,837; with this register's additional row the current expected total is 2,838.
- The test's subtest assertion interrupted the loop before that register's rows were added to its running total, explaining the logged 2,827 total; it was not evidence of a second missing-register error.

## Change

Updated only `tools/test_individual_wealth_finder.py`:
- expected national-source-coverage-register.csv rows: 10 → 11
- expected total rows: 2,837 → 2,838

No source data was changed. Exact duplicate-row assertion remains.

## Verification

The fix is committed, but no post-fix workflow result is claimed yet. Exact latest-main site checks, Pages deployment and published Finder live acceptance must be rechecked after this handoff commit.

## Remaining blockers

- Row-level provenance/freshness across all 39 registers.
- Historical identity/security lineage conflicts remain unresolved/quarantined.
- Independent human privacy, false-positive and accessibility sign-off is not obtained.
- Explicit product-owner acceptance is not recorded.

## Next action

Verify the new SHA's workflows. If site checks fail again, inspect the exact job log and repair only the evidenced failure. Continue the source audit and reviewer package without claiming nationwide investor coverage. Keep hourly automation active until all release gates close.
