# VARTA Research Protection — Run 18 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR:** #158 — open, Draft, unmerged  
**PR base:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR branch:** `research-protection-controlled-individual-2026-12-25`  
**Exact PR head at start:** `c3c5f6158f83ded3f36f6724ef03048a6b521c88`  
**Comparison:** 88 ahead, 0 behind; merge base equals current main.  
**Mergeability:** GitHub PR metadata reported `mergeable=true` at this run's fresh read.  
**Open PR search:** 41 total, including #158; 40 other open PRs (numbers recorded in live tool result), left untouched.

## Exact-head workflow evidence
- Exact starting head `c3c5f6158f83ded3f36f6724ef03048a6b521c88`: VARTA site checks run `51859564732`, completed successfully, event `pull_request`.
- This confirms the returned site-check workflow only. It is not an independent privacy, security, accessibility or legal review.

## Current protection artifacts
- Exposure audit on PR branch: `docs/RESEARCH-EXPOSURE-AUDIT.md`, blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`.
- Public reuse policy on PR branch: `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`.
- Asset inventory: `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`, blob `992bf05308be8514973f8a55c05b2885acfb3cb2`, 60 non-empty data rows plus header.
- Dependency graph: `docs/RESEARCH-DEPENDENCY-GRAPH.csv`, blob `92185c95411f5112f7d3284acfdea176a0387a57`, 73 non-empty data rows plus header.
- Previous handoff: `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-16.md`, blob `cf7790d515495bc83edb095b95b44b68c348902f`; contains Run 17 reconciliation.

## Reconciliation and discrepancies
- Fresh GitHub repository metadata confirms public repository `ashubagri/Varta`, default branch `main`.
- Current main commit SHA and PR base SHA agree at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.
- The GitHub connector returned commit metadata and PR comparison but did not expose the recursive Git tree object/entries in this run. Therefore the current recursive tree SHA, entry count and blob count were **not independently re-fetched here**; do not repeat prior tree figures as newly verified.
- Live PR comparison confirms 88 commits ahead, 0 behind, with merge base equal to main. It lists 21 changed paths. The PR remains a large, 88-commit review unit, not a small isolated documentation patch.
- A second PR listing endpoint returned 39 results while repository-scoped open-PR search returned 41; use the repository-scoped search count (41 including #158) for this run. Do not infer missing PRs are closed from the shorter endpoint.
- Main does not contain the audit or policy paths (main-branch fetch returned 404); these are PR additions, not existing main controls.
- Current inventory and graph counts are confirmed directly from the exact PR-branch CSV contents: 60 and 73 data rows respectively. They are partial coverage, not exhaustive inventories.

## Current implementation observations
- PR description explicitly says GitHub Pages cannot enforce server-side per-query access control and that the private data tier/query gateway is future work, not deployed.
- The 39-register Finder, public issuer panels, recovery pathway, Old Shares Problem Solver, exchange/lifecycle search and certificate decoder still have documented full-file browser-fetch dependencies. Local filtering does not prevent direct retrieval of the underlying public files.
- The 60-row inventory still contains candidate-level and targeted scan statements; provenance/licensing, complete consumers, row-by-row personal-data review and rollback ownership remain incomplete for the whole repository.
- The 73-row dependency graph is not exhaustive across all HTML/JS consumers, workflows, tests, build outputs, generated assets, direct-download links and historical files.
- The PR modifies five workflow files. Token permissions, app installation scope, trigger/fork behaviour, secret handling, action pinning, artifact exposure and duplicate-PR handling still require a dedicated supply-chain/security review before treating automation changes as accepted.
- The five case-intelligence subtree files were previously re-fetched and inspected as schemas/templates/specification; no populated claimant dossier or live credential was confirmed in that bounded review. This is not repository-wide or history-wide S1/C1 clearance.
- Historical Run 03 S1 alert remains unresolved because its exact path has not been recovered from an authoritative private record. Run 04 clears only the specifically reinspected Radico current file. Do not infer the old alert refers to that file.
- Commercial prospect/outreach research was classified R1 for unpublished strategy/sequencing; no claimant S1 finding was established from the inspected current files.

## Validation and blockers
- No test suite was run in this read/reconciliation batch.
- Exact starting-head VARTA site checks passed: run `51859564732`.
- New handoff commit requires its own exact-head workflow lookup.
- Full recursive tree retrieval was unavailable through the connected GitHub actions exposed in this run; tree-level exhaustive claims remain blocked.
- Remaining gates: complete per-file inventory and dependency graph; full case-adjacent and repository S1/C1 scan; Git history/forks/caches review; synthetic-only selective-response prototype and tests for access control, rate limiting, anti-enumeration, privacy-safe logs and appeal; independent privacy/security/accessibility reviews; qualified Indian legal review; migration/rollback plan and tests.
- Repository metadata does not declare a licence. Source-specific terms must be checked per asset.
- No vendor/provider/database/WAF/analytics/AI/package/external script was selected or introduced.

## Safety
- No main modification, merge, deployment, dataset movement/deletion, robots.txt change, copy/print/accessibility restriction, history rewrite, external contact or investor-claim handling.
- Keep PR #158 Draft.
- Preserve free, login-free individual investor discovery, official source links, evidence/provenance, print/save and accessibility.
- Do not claim screenshots, OCR or manual copying can be prevented.
- Do not claim legal enforceability before qualified Indian counsel review.

**Rollback:** this is a new handoff-only file on the PR branch. Revert this file's commit on the PR branch if necessary; no production data or main files are affected.

**Next:** verify the exact-head workflow for this handoff; obtain a complete recursive main/PR tree through an available GitHub tree API or local authenticated checkout; continue systematic content and consumer inspection; recover the historical S1 path privately; review the five workflow diffs and permissions before implementation work.
