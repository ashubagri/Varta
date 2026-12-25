# VARTA Research Protection — Run 16 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Main tree SHA:** `1f75698cf0a629d1f157a349e695d537f001a12e`  
**Main tree:** 499 entries, 480 blobs, not truncated  
**PR:** #158 — open, Draft, unmerged  
**PR base SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR head at start:** `4535147aac3bc4bba3e8ab8e04bf02728f308c3d`  
**PR comparison:** 86 commits ahead, 0 behind  
**PR mergeability:** true / clean at initial re-fetch  
**Open PRs:** 41 total, including #158; 40 other open PRs, untouched  
**Branch ref:** `research-protection-controlled-individual-2026-12-25`, verified at the starting PR head.

## Exact-head workflow evidence
- Pull-request event lookup for exact starting head `4535147aac3bc4bba3e8ab8e04bf02728f308c3d` returned VARTA site checks run `51838721736`, completed successfully.
- This is one workflow only; it does not establish independent privacy/security/accessibility review or all-workflow completion.

## Re-fetched protection artifacts
- Exposure audit: `docs/RESEARCH-EXPOSURE-AUDIT.md`, blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`.
- Dependency graph: `docs/RESEARCH-DEPENDENCY-GRAPH.csv`, blob `92185c95411f5112f7d3284acfdea176a0387a57`.
- Asset inventory: `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`, blob `992bf05308be8514973f8a55c05b2885acfb3cb2`.
- Architecture: `docs/RESEARCH-PROTECTION-ARCHITECTURE.md`, blob `aab52e46ebc4b597a8e79f1210ff75bf193aa2aa`.
- Reuse policy: `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`.
- Previous handoff: `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-15.md`, blob `5edcc0b23ff2d1a9df5625b4ea8665da24c4072e`.

## Count reconciliation — corrections required
Physical CSV line counts were rechecked from the exact PR-head blobs:
- Dependency graph: 73 non-empty data rows plus header (74 non-empty lines); the CSV contains one trailing blank line. The earlier 74-data-row statement was incorrect.
- Public asset inventory: 60 non-empty data rows plus header (61 non-empty lines); the CSV contains one trailing blank line. The earlier 59-data-row statement was incorrect.
These are row counts, not exhaustive coverage. Existing audit/handoff statements that say 73 graph rows or 60 inventory data rows are stale and should be corrected in a subsequent controlled documentation edit. No rows were added or removed in this run.

## New source-inspection evidence
- Current main tree is fully returned (499 entries, 480 blobs, `truncated=false`); exact tree SHA recorded above.
- Current-main `recovery-pathway.html` fetches seven CSVs in parallel at lines 23–30. The issuer-verification register is one of them.
- Current-main `forgotten-shareholders.html` fetches seven CSVs in parallel at lines 338–345, including the issuer-verification register.
- Current-main `old-shares-problem-solver.html` defines `issuerData()` near line 37 and fetches eight full CSVs in parallel for issuer evidence.
- Current-main `individual-wealth-finder.html` has one full-file fetch loader and a `Promise.all` load path; its complete register list remains 39.
- Current-main `company-history-tracker.html` is the lifecycle-data consumer previously identified.
- GitHub code-search matches for `issuer-verification-register.csv` returned 17 files, including the three issuer pages above, Finder, tests, dictionary and operational research records. Search hits are leads; a filename mention is not automatically a runtime dependency.
- Dependency graph currently has rows for recovery pathway (7), public issuer search (7), Old Shares Problem Solver (8), and Finder (39-register loader relationships). Graph completeness across every script, workflow, test, build output and generated asset remains unproven.

## Case-intelligence and adjacent-content review
- Re-fetched and inspected all five current-main files under `data/forgotten-shareholders/case-intelligence/`: README, schema, blank dossier template, illustrative evidence-ledger template and proposed private-document architecture.
- No populated claimant dossier, live folio, signature image, private identity document, bank record or credential was confirmed in these five files. Numeric/identifier pattern matches in the illustrative ledger/template context are not evidence of live claimant data.
- Re-inspected commercial prospect research, outreach drafts, synthetic issuer sample and historical case-intelligence handoffs. The prospect research contains organisation/contact-route material and unpublished targeting/sequencing; this is R1 commercial research exposure, not automatically S1. Contact-like strings were not copied into this handoff.
- No confirmed S1/C1 exposure was established in this batch.
- Historical Run 03 S1 lead remains unresolved because its exact path has not been recovered from an authoritative private record. Run 04 clears only the specifically reinspected Radico current file. Do not infer that the old alert concerned that file.

## Validation and blockers
- No application, production dataset, policy, inventory or dependency-graph file changed.
- No test suite was run; this was a read-only source and metadata inspection plus a handoff update.
- Starting-head site checks: success (run `51838721736`).
- New handoff commit requires its own exact-head workflow check.
- Full 480-blob content inspection, complete public asset inventory, exhaustive dependency mapping, history/fork/cache review, synthetic selective-response prototype, anti-enumeration tests, independent privacy/security/accessibility reviews, qualified Indian legal review, and tested migration/rollback remain outstanding.
- GitHub repository metadata reports no declared licence; source-specific reuse terms must be assessed file by file.
- Main branch protection is disabled; no settings were changed.

## Safety and next actions
1. Keep PR #158 Draft; no merge, deployment, main change, robots.txt change, data movement/deletion, history rewrite, external contact or claim handling.
2. Correct the inventory and graph row-count statements using the exact CSV physical/data-row counts above.
3. Continue per-file content, source/licence, consumers, browser fetch, personal-data/credential scan, owner and rollback assessment.
4. Recover the historical S1 alert path privately and inspect without copying sensitive values into public artifacts.
5. Build only a synthetic-data selective-response prototype after documenting threat model and vendor/operational risks.
6. Verify exact-head workflows after this handoff commit.

**Rollback:** revert this handoff-only file on the PR branch to its parent commit. No production or main data is affected.


## Run 17 — live reconciliation and count correction

**Date:** 26 December 2026 (Asia/Kolkata)

- Fresh repository metadata: public repository; default branch `main`.
- Current main SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.
- Main recursive tree SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; 499 entries, 480 blobs, `truncated=false`.
- PR #158: open, Draft, unmerged; base `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; branch `research-protection-controlled-individual-2026-12-25`; exact starting head `f69494658dd88bdc38b56c3c374549629a20974a`; 87 commits ahead, 0 behind; GitHub reported mergeable=true before this documentation update.
- Open PR search: 41 total, including #158; 40 other open PRs, left untouched.
- PR recursive tree: 514 entries, 495 blobs, `truncated=false`.
- Exact-head pull_request workflow: VARTA site checks run `51853067012`, completed successfully for `f69494658dd88bdc38b56c3c374549629a20974a`.
- Re-fetched inventory blob `992bf05308be8514973f8a55c05b2885acfb3cb2`: 60 non-empty data rows plus header; one trailing blank line. This corrects the earlier Run 16 report of 59.
- Re-fetched dependency graph blob `92185c95411f5112f7d3284acfdea176a0387a57`: 73 non-empty data rows plus header; one trailing blank line. This corrects the earlier Run 16 report of 74.
- The exposure audit blob on the PR head remains `73045dc61134e13faa54c2f551f4da30d38eb8ed`; it is a first-pass audit and explicitly does not claim exhaustive classification.
- PR #158 changes 21 paths; the 87-commit branch includes workflow changes, policy, architecture, inventory, dependency graph, audit and handoffs. No main changes.
- This batch corrects only the handoff's row-count statements and records exact current evidence. No application, policy, inventory, graph or production data changed.
- No tests were run in this documentation-only reconciliation; exact-head site workflow above is green.
- Mergeability and CI must be rechecked after this commit. Keep PR Draft.

**Next actions:** complete file-by-file inspection of remaining public assets and case-adjacent files; recover the historical Run 03 S1 path privately; assess workflow token scope and supply chain; implement synthetic-only query-response tests only after threat-model and operational/vendor review. No merge, deployment, main modification, dataset movement/deletion, history rewrite, robots.txt change, external contact or claim handling.

**Rollback:** restore this handoff file to blob `5030364a2c844f6395f659efbae1b1e51a535c05` on the PR branch. Main and public datasets are unaffected.
