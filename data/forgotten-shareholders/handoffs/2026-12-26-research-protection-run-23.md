# VARTA Research Protection — Run 23 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main commit:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Main recursive tree:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; 499 entries; 480 tracked blobs; `truncated=false`.  
**PR #158:** open, Draft, unmerged; base `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; head `ad2395a80abbc712cd8785c3a7bad3b6c3b5c8f9`; comparison 96 ahead, 0 behind; mergeable=true at final metadata fetch.  
**PR branch:** `research-protection-controlled-individual-2026-12-25`  
**Other open PRs:** 40 (41 total including #158).  
**PR recursive tree:** `ad2395a80abbc712cd8785c3a7bad3b6c3b5c8f9`; 519 entries; `truncated=false`.

## Exact-head workflow evidence
- Starting head `da730d41a97f2545b81eb596741dc11124482b0b`: pull_request workflow run `51893153977`, completed successfully.
- New head `ad2395a80abbc712cd8785c3a7bad3b6c3b5c8f9`: no pull_request workflow run returned at the final lookup. Do not claim this head passed CI.
- This batch changed audit documentation and dependency evidence only; no application code or tests were changed or run.

## Run 23 work completed
1. Re-fetched repository, PR #158, all open PRs, recursive trees, exact-head workflow runs, current audit, policy, inventory, dependency graph and Run 22 handoff.
2. Parsed the actual CSVs. The asset inventory has 60 rows and all 13 declared fields populated in each row. This is schema/field completeness, not proof that classifications, provenance, licensing or scans are correct.
3. The dependency graph has 73 rows. Eight Old Shares Problem Solver rows had empty evidence cells. Fetched all eight corresponding main files and `old-shares-problem-solver.html`; recorded exact source blob SHAs, content sizes, bounded scan outcomes and the inline `issuerData()` consumer region.
4. Targeted scans of the eight CSVs and consumer source found no email, PAN-like, Aadhaar-like, private-key or common GitHub-token pattern. Phone-like numeric heuristic hits occurred in four files; their semantics remain unresolved. They are not treated as confirmed personal phone numbers or cleared false positives.
5. Updated `docs/RESEARCH-DEPENDENCY-GRAPH.csv`: 8 evidence cells filled; resulting blob `b4573cf9522a3996870cd6f7c2414bcab9ec7785`; commit `1707df7e45cd1da8c1b72ae28a18cd2eadba7db5`.
6. Updated `docs/RESEARCH-EXPOSURE-AUDIT.md` with the bounded Run 23 findings; resulting blob `ac1b22434cf97833e8a6a5aaa407592ce6966433`; commit `ad2395a80abbc712cd8785c3a7bad3b6c3b5c8f9`.
7. Re-fetched PR head and both trees after the updates. Branch head matched the final commit; PR remained open and Draft.

## Current protection artifact counts
- Public asset inventory: 60 rows; 13/13 fields populated for every row.
- Dependency graph: 73 rows; 0 rows with an empty evidence field after this batch.
- The graph's evidence entries do not establish full row-by-row provenance, source licensing, semantic personal-data clearance or complete workflow/test/build dependencies.
- The 39-register Finder still performs full-browser retrieval; client-side filtering is not selective server-side delivery.
- The public policy remains draft and awaits qualified Indian legal review.

## Case/privacy status
- The nine-file case/claimant-adjacent bounded inspection recorded in Run 22 remains the latest completed scope.
- No S1/C1 exposure was confirmed by the bounded eight-file Run 23 scan.
- Historical Run 03 S1 alert remains unresolved because its exact affected path has not been recovered. Do not mark it cleared.
- No sensitive values are reproduced in this handoff.

## Changed files
- `docs/RESEARCH-DEPENDENCY-GRAPH.csv`
- `docs/RESEARCH-EXPOSURE-AUDIT.md`
- `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-23.md` (this file)

## Tests and safety
- No application tests run; no application code changed.
- Exact-head CI for final head is pending.
- No merge, deployment, main modification, dataset deletion/movement, robots.txt change, history rewrite, external service integration, or accessibility/print/save restriction.
- No new infrastructure, package, provider, database, WAF, analytics, AI service or external script introduced.

## Blockers and next steps
1. Verify CI on the exact final head.
2. Continue file-by-file inspection of the remaining public assets and all 480 main blobs, including binaries and downloadable assets.
3. Complete provenance/licensing verification and all workflow/test/build dependencies.
4. Resolve the four files' phone-like numeric matches by safe semantic review without exposing values.
5. Recover the historical S1 alert path privately.
6. Complete repository-wide credential, Git history, fork and cache review.
7. Design and test a synthetic-only selective-response prototype before selecting infrastructure.
8. Obtain independent privacy, security and accessibility reviews, qualified Indian legal review, and tested migration/rollback evidence.

**Rollback:** this batch changed only the two audit documents on the PR branch. Restore the previous exact blobs using the pre-batch PR head `da730d41a97f2545b81eb596741dc11124482b0b` after verifying current branch state; do not force-update a diverged ref. Main remains unchanged.
