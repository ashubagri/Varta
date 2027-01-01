# VARTA Research Protection — Run 19 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Main recursive tree:** 499 entries, 480 blobs, 19 tree objects; not truncated.  
**PR:** #158 — open, Draft, unmerged  
**PR base SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR branch:** `research-protection-controlled-individual-2026-12-25`  
**Exact PR head at start:** `1ea8e66bf231af64e7bb95f97712cc1ea6caf45e`  
**Comparison:** 89 ahead, 0 behind; merge base equals current main.  
**PR mergeability:** GitHub returned `mergeable=true` on fresh PR metadata.  
**Open PR search:** 41 total including #158; 40 other open PRs. All other PRs left untouched.

## Exact-head workflow evidence
- Exact starting head `1ea8e66bf231af64e7bb95f97712cc1ea6caf45e`: VARTA site checks run `51866226402`, completed successfully, event `pull_request`.
- No other exact-head workflow runs were returned by the commit/event query.
- This is site CI evidence only; it is not independent privacy, security, accessibility or legal approval.
- The new handoff commit requires its own exact-head workflow lookup.

## Current protection artifacts (PR branch)
- Exposure audit: `docs/RESEARCH-EXPOSURE-AUDIT.md`, blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`.
- Public reuse policy: `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`.
- Asset inventory: `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`, blob `992bf05308be8514973f8a55c05b2885acfb3cb2`, 60 data rows plus header.
- Dependency graph: `docs/RESEARCH-DEPENDENCY-GRAPH.csv`, blob `92185c95411f5112f7d3284acfdea176a0387a57`, 73 data rows plus header.
- Previous handoff: `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-18.md`, blob `39cfe00bcfcafd657fee42181d57ec16860744df`.

## Fresh tree and PR reconciliation
- Fetched `GET /git/trees/main?recursive=1`: 499 entries, not truncated; 480 blobs and 19 tree entries.
- Fetched the PR-head recursive tree: 515 entries, not truncated; 496 blobs and 19 tree entries.
- PR comparison lists 21 changed paths; 89 commits ahead, 0 behind. This remains a large review unit and must not be treated as a small isolated change.
- Repository-scoped open-PR search returned 41 open PRs including #158. Forty other open PRs were not modified.
- PR remains Draft. Do not merge, rebase, force-push or deploy.

## Five workflow changes inspected
Inspected the complete current PR-head versions of:
- `.github/workflows/mca-cse-ogd-issuer-research.yml`
- `.github/workflows/mca-ogd-issuer-research.yml`
- `.github/workflows/ogd-company-master-sync.yml`
- `.github/workflows/varta-app-readonly-auth-check.yml`
- `.github/workflows/varta-app-synthetic-pr-write-check.yml`

Evidence-based observations:
- The three OGD candidate workflows use `workflow_dispatch`, create a repository-scoped GitHub App token restricted to repository `Varta`, and request contents/pull-requests write permissions for review-PR publication. Their job-level `GITHUB_TOKEN` permissions also declare contents and pull-requests write.
- The App-token action is pinned to a full commit SHA. `actions/checkout@v4`, `actions/setup-python@v5`, and `actions/upload-artifact@v4` remain major-tag references rather than immutable SHAs; supply-chain review is still required.
- The workflows pass the App token to checkout and use it for push/PR creation. Candidate outputs are staged on run-specific branches and opened as review PRs rather than pushed directly to main.
- Some publication steps use `if: always()`; partial/error checkpoints can therefore be published. PR descriptions and summaries label candidates as discovery leads and require review, but reviewers must inspect status manifests and source vintage before accepting any partial result.
- The read-only check requests only contents:read. The synthetic PR-write check is a test workflow, not proof that production permission boundaries are fully reviewed.
- No token value, private key, API key or other secret was retrieved or printed. The workflows' references to secret names are not evidence that values are exposed.
- Remaining review: verify App installation permissions out-of-band, fork/event behaviour, token lifetime/revocation, branch naming collision handling, partial-result handling, artifact retention/access, all action transitive dependencies, and whether job-level write permissions can be reduced. Do not execute these workflows as part of this audit.

## Case-intelligence boundary
The five current PR-head files were fetched and inspected:
- `data/forgotten-shareholders/case-intelligence/README.md`
- `data/forgotten-shareholders/case-intelligence/case-record.schema.json`
- `data/forgotten-shareholders/case-intelligence/claim-dossier-template.md`
- `data/forgotten-shareholders/case-intelligence/evidence-ledger-template.csv`
- `data/forgotten-shareholders/case-intelligence/private-document-security-architecture.md`

The dossier is blank, schema is a contract, ledger row is explicitly synthetic, and architecture is a specification. No populated claimant dossier or credential was confirmed in these five current files. This is not a full repository-wide, Git-history, fork or cache S1/C1 clearance. The historical Run 03 S1 alert still lacks its exact path in an authoritative private record; do not assume it refers to the Radico file cleared in the bounded Run 04 inspection.

## Scope and acceptance position
- Inventory (60 rows) and graph (73 rows) are partial, not exhaustive. Required provenance/licence terms, full consumers, full content/PII scan evidence, browser fetch mode, owner and rollback completeness remain open.
- The public issuer pages still use full-browser dataset retrieval. Client-side filtering is not a bulk-access control.
- The 480-blob main tree has not been inspected file by file. Binary assets, generated Pages outputs, archives, all data consumers, tests, build scripts, workflows, public direct-download routes, history, forks and caches need systematic review.
- No selective-response service or synthetic query prototype is deployed. Access control, per-query minimisation, rate limits, anti-enumeration, privacy-safe logs and appeal handling remain proposed.
- Independent privacy, security and accessibility reviews remain outstanding.
- Qualified Indian legal review remains outstanding; no enforceability claim is made.
- Migration, rollback and incident-response drills remain untested.
- Repository metadata does not declare a repository licence; source-specific licensing/terms must be verified per asset.

## Validation and safety
- No test suite was run in this documentation/reconciliation batch.
- Exact starting-head site CI passed as recorded above; new handoff commit requires exact-head CI.
- No main modification, merge, deployment, dataset movement/deletion, robots.txt change, copy/print/accessibility restriction, history rewrite, external contact, vendor selection or investor-claim handling.
- Preserve free, login-free individual investor discovery, official source links, provenance, evidence status, personal print/save and accessibility.
- Screenshots, OCR and manual copying of visible information cannot be guaranteed impossible.

**Rollback:** this is a new handoff-only file on the existing PR branch. Revert only this file's commit if needed; no production data or main files are affected.

**Next:** verify CI for this new commit; finish a full per-file asset and consumer inventory; complete repository/history/fork/cache S1/C1 review; recover the historical S1 path privately; complete action supply-chain review; design and test the synthetic selective-response prototype; obtain independent reviews and qualified Indian legal review. Keep PR #158 Draft.
