# VARTA Research Protection — Run 15 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR:** #158 — open, Draft, unmerged  
**PR base SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR head SHA at start:** `93186f874d1cbc8bcb875ac841bcadb91f7f3556`  
**PR compare:** 85 commits ahead, 0 behind; GitHub reports mergeable=true at inspection.  
**Open PR count:** 41 total, including #158; other 40 untouched.

## Exact-head workflow evidence
- Pull-request event workflow lookup for starting head `93186f874d1cbc8bcb875ac841bcadb91f7f3556` returned VARTA site checks run `51831317014`, completed successfully.
- The lookup returned one workflow run only. This does not establish that every workflow or every independent review has passed.

## Current protection artifacts inspected
- `docs/RESEARCH-EXPOSURE-AUDIT.md`: blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`.
- `docs/RESEARCH-DEPENDENCY-GRAPH.csv`: blob `92185c95411f5112f7d3284acfdea176a0387a57`; 73 data rows plus header.
- `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`: blob `992bf05308be8514973f8a55c05b2885acfb3cb2`; 60 data rows plus header.
- `docs/RESEARCH-PROTECTION-ARCHITECTURE.md`: blob `aab52e46ebc4b597a8e79f1210ff75bf193aa2aa`.
- `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`: blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`.
- Run 14 handoff: `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-14.md`, blob `3ad6272da145df7a63775634779f190704cd7d81`.

## New reconciliation
- Live PR comparison confirms 85 commits ahead and zero behind; prior reports stating 40 commits ahead were stale.
- PR #158 changes 19 paths. The compare includes five workflow files, policy/architecture/audit/inventory/graph documents, four protection handoffs, README, the Radico research note and a research test.
- The inventory and graph are still explicitly incomplete. The audit states that test/workflow/build dependencies and Git-history/archive/mirror scanning remain open.
- The dependency graph records 73 asset-to-consumer rows, including eight Old Shares Problem Solver full-CSV consumer edges.
- The asset inventory records 60 candidate rows. These counts are documentation coverage, not proof of exhaustive repository coverage.
- GitHub's open-PR search returned 41 open PRs. No other PR was modified.
- The GitHub commit metadata response did not expose a tree SHA in this connector response; do not reuse an old tree SHA as current. Main SHA and PR compare base SHA were independently confirmed.

## Safety and exposure status
- The five case-intelligence files were previously inspected as schemas, blank templates, synthetic examples and proposed architecture; this run did not repeat or expand that content review.
- The historical Run 03 S1 lead remains unresolved because its exact path was not recovered in the available handoffs. Run 04 clears only the specific Radico current file. Do not claim repository-wide S1/C1 clearance.
- No new S1/C1 exposure was confirmed in this run.
- Full repository, binary, Git-history, fork and cache scans remain outstanding.
- No production data, application code, robots.txt, copy/print behaviour or accessibility feature changed.

## Validation and blockers
- Exact starting-head VARTA site-check run `51831317014`: success.
- No exact-head workflow result exists yet for the new handoff commit that this file creates.
- No synthetic selective-response prototype, anti-enumeration test suite, independent privacy/security/accessibility review, qualified Indian legal review, or tested migration/rollback plan is evidenced as complete.
- No provider, package, database, WAF, analytics, AI service or external script was selected or introduced.

## Next actions
1. Verify exact-head CI for the new handoff commit.
2. Obtain a complete current tree listing and inspect all tracked public/downloadable/binary assets by content.
3. Expand the dependency graph across pages, scripts, tests, workflows and build outputs; reconcile each inventory row.
4. Recover the historical S1 alert's exact path from an authoritative private record and inspect it without publishing sensitive values.
5. Continue repository-wide current-file and separately scoped history/fork/cache S1/C1 assessment.
6. Build a synthetic-only selective-response prototype and test minimum-field responses, server-side controls, rate limiting, anti-enumeration, privacy-safe logs, appeals, genuine-investor access, accessibility and print/save parity.
7. Keep PR #158 Draft. No merge, deployment, main change, data move/deletion, history rewrite, external contact or claim handling without explicit approval.

**Rollback:** revert this handoff-only file on the PR branch to its parent commit; no production or main data is affected.
