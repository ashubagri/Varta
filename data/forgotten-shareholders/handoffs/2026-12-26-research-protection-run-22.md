# VARTA Research Protection — Run 22 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Main tree:** 499 entries, 480 blobs; recursive response not truncated.  
**PR:** #158 — open, Draft, unmerged; base `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**PR branch:** `research-protection-controlled-individual-2026-12-25`  
**Starting PR head:** `d5245370028f2ca551ac7564cd49bca5ae02f6bb`  
**PR comparison:** 93 ahead, 0 behind; compare status `ahead`; PR metadata reported mergeable=true at initial fetch.  
**Other open PRs:** 40 (41 total including #158).

## Exact-head workflow evidence
- Starting PR head `d5245370028f2ca551ac7564cd49bca5ae02f6bb`: pull_request workflow run `51886521341`, completed successfully.
- This is the exact-head result for the run's starting commit. The handoff-only commit below requires its own workflow lookup.
- No application tests were run in this documentation-only batch.

## Recursive tree evidence
- Main recursive tree: 499 entries, 480 blobs, `truncated=false`.
- PR recursive tree at starting head: 518 entries, 499 blobs, `truncated=false`.
- Both trees were fetched from GitHub's Git Data API; no filename-only inference was used for the case-related inspection below.

## Protection artifact evidence
- Exposure audit: `docs/RESEARCH-EXPOSURE-AUDIT.md`, blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`, 70,630 characters.
- Asset inventory: `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`, blob `992bf05308be8514973f8a55c05b2885acfb3cb2`, 60 data rows plus header.
- Dependency graph: `docs/RESEARCH-DEPENDENCY-GRAPH.csv`, blob `92185c95411f5112f7d3284acfdea176a0387a57`, 73 data rows plus header.
- Policy: `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`; draft for qualified Indian legal review.
- Prior handoff: Run 21, blob `10ebfc04ded0f83e8d44293d7f965456d5af2397`.

## Case and claimant-adjacent content inspection
Fetched actual current-main contents and scanned nine tracked files:
1. Five files in `data/forgotten-shareholders/case-intelligence/`.
2. `data/forgotten-shareholders/handoffs/2026-12-19-case-intelligence-foundation.md`.
3. `data/forgotten-shareholders/research/iepf5-claimant-workflow-2026-12-20.md`.
4. `tools/case_dossier.py`.
5. `tools/test_case_dossier.py`.

Targeted pattern scan covered email, Indian mobile, PAN-like, Aadhaar-like, long numeric strings, private-key markers and common GitHub token shapes. No personal-data or credential pattern was detected in the five case-intelligence files, claimant workflow, dossier code or tests. Four long numeric matches in the dated foundation handoff were manually context-checked: they are GitHub Actions run identifiers, not bank/account or claimant identifiers. No sensitive values are reproduced here.

This is a bounded content/pattern review, not semantic proof or a full repository/history/forks/cache clearance. The historical Run 03 S1 alert remains unresolved because its original exact affected path has not been recovered. Do not equate that historical alert with the separately inspected Radico file.

## Public exposure and dependency status
- Inventory remains 60 records and graph 73 records; both are partial. Schema includes blob SHA, size, URL, classification, content review, provenance/licensing, consumers, delivery, scan, decision, owner and rollback, but many entries still need evidence completion.
- Audit records full-browser retrieval of the Finder's 39 registers, plus other full-file consumer patterns. Client-side filtering does not stop retrieval of source files.
- Repository-wide mapping of every HTML/JS/workflow/test/build/archive/Markdown/download reference remains incomplete.
- No synthetic selective-response endpoint is implemented. No provider, database, WAF, analytics, AI service, package or external script was introduced.
- Public individual discovery, official source links, provenance, evidence status, print/save and accessibility remain required parity conditions.

## Change and rollback
- This batch changes only this handoff file.
- No main modification, merge, deployment, robots.txt change, dataset movement/deletion, history rewrite, claimant action, external contact or accessibility restriction.
- Rollback: revert this handoff-only commit on the PR branch; no production data or application behaviour is affected.

## Blockers and next steps
1. Recover the exact path from the historical Run 03 S1 alert through an authoritative private record; do not guess.
2. Complete the public-file inventory and all consumer/dependency mapping.
3. Perform a full tracked-blob and Git-history S1/C1 review with redacted findings.
4. Finish workflow token/action supply-chain review.
5. Specify and test the synthetic-only selective-response design, including server-side access control, rate limits, anti-enumeration, privacy-safe logs and appeal.
6. Obtain independent privacy, security and accessibility review, qualified Indian legal review, and migration/rollback evidence.
7. Re-fetch live main, PR #158, other open PRs and exact-head workflow checks before every subsequent write.

**Acceptance is not complete. Keep PR #158 Draft.**
