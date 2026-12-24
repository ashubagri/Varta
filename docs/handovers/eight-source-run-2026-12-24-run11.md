# Eight-Source Programme — Run 11 Handoff

**Date:** 2026-12-24 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Production main SHA checked:** `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
**Research PR:** [#131](https://github.com/ashubagri/Varta/pull/131)  
**Code/test commit checked:** `c060c95b0527202ca5b2ae160d53e521e05d7ed8`  
**Parent of handoff commit:** `c060c95b0527202ca5b2ae160d53e521e05d7ed8`

## 1. Work completed — workstream 2 (daily WAP integrity)

Added a fail-closed check to `tools/varta_research/financial_indicators.py`:

- Parse the daily date column.
- Reject duplicate calendar dates with `ValueError("daily WAP input must contain one observation per date")`.
- Keep the existing invariant: moving averages use daily `VAvg`/WAP only; `Close` is never a fallback.
- No market-data network access, exchange scraping, or new dependency was introduced.

Added a synthetic regression test to `tools/varta_research/tests/test_research_utilities.py` proving duplicate dates are rejected.

Exact blob SHAs at code/test commit:

- `financial_indicators.py`: `52392a3ff87f3a1391f43d55a63f2716fd7b8c58`
- `test_research_utilities.py`: `11c679353a434e1fc1cdeaa25d3156d4be245b79`

## 2. Exact-head checks

For code/test commit `c060c95b0527202ca5b2ae160d53e521e05d7ed8`:

| Workflow | Run | Result |
|---|---:|---|
| Hash-locked dependency-backed research tests | `51641193376` | Passed — 34 tests |
| Standard-library-only safety tests and structural audit | `51641193376` | Passed — 78 tests |
| PDF worker in networkless restricted container | `51641193365` | Passed — 12 tests |
| GitLab repository mirror | `51641193414` | Passed |

The dependency-backed run used the existing exact-platform hash lock and isolated virtual environment. The PDF workflow downloaded only the locked binary wheels, installed offline inside the immutable official Python image, and ran with network disabled and the configured container restrictions.

No OSV scan was triggered by this push. The earlier OSV run `51537247975` passed on the preceding branch head; rerun on the current head before any merge decision.

## 3. Scope and source-audit limits

The standard-library workflow's structural audit reports 39 files and 2,465 rows, 38 structural passes and one data-quality review flag. Its embedded `source_revision` is the older base `28dd4cfd42024044f71437b6bbca292653bd181e`, not current main. It must not be represented as a fresh audit of main SHA `69cff183e8f3f744c57cd1fd329d9d521db09d03`.

The current main is one commit ahead of the PR's merge base. PR #131 remains Draft and must be reconciled/rebased against current main before review. No merge or production deployment is authorised.

## 4. Security decision

This increment uses only existing research-branch code and the already reviewed, exact-platform dependency lock. No new package, model, dataset, API, external service, workflow permission or production integration was added. Inputs remain user-supplied/licensed local data and synthetic test fixtures. No investor personal data or credentials were used.

Residual risks remain: independent Sigstore attestation verification, external PDF sandbox validation, adversarial document corpus, full source-authority/freshness review, human review of identity matches, and production privacy/security/accessibility review. This is not production approval.

## 5. Related CI baseline finding

PR #143's exact-head run `51635250218` did not fail Python compilation: compilation and CLI help passed, then 179 unit tests ran with nine stale evidence assertions failing. PR #141 exact-head run `51553232689` subsequently passed all site/browser checks, including mobile/tablet rendering and Finder privacy/failure states, after correcting the test expectations. PR #141 remains Draft; its fixes have not been merged into main. Do not describe the #143 failure as a syntax/compile failure.

## 6. Next steps

1. Reconcile PR #131 against current main without merging or deploying.
2. Rerun OSV scan on the exact reconciled head.
3. Re-run all exact-head checks after any rebase.
4. Complete the remaining 39-register source authority/freshness and provenance review; the structural audit is not a source verification.
5. Keep all eight workstream gates and Finder acceptance gates open until evidence is complete and the user explicitly accepts.

**Run 11 result:** one tested, documented WAP data-integrity improvement was committed on the isolated research branch. Main remains unchanged.
