# VARTA Research Protection — Run 20 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Main recursive tree:** 499 entries, 480 blobs, 19 tree entries; not truncated.  
**Main tree URL:** https://api.github.com/repos/ashubagri/Varta/git/trees/b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499  
**PR:** #158 — open, Draft, unmerged  
**PR base SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR branch:** `research-protection-controlled-individual-2026-12-25`  
**Exact PR head at start:** `aa9ce676961f28ac6a12548335df3345fe43c284`  
**Comparison:** 90 ahead, 0 behind; merge base equals current main.  
**PR mergeability:** fresh metadata returned `mergeable=true`.  
**Open PR search:** 41 total including #158; 40 other open PRs. No other PR was changed.

## Exact-head workflow evidence
- Exact starting head `aa9ce676961f28ac6a12548335df3345fe43c284`: VARTA site checks run `51872965350`, completed `success`, event `pull_request`.
- No other exact-head workflow runs were returned by the commit/event query.
- This verifies site CI only, not privacy, security, accessibility or legal acceptance.
- The new Run 20 handoff commit requires its own exact-head workflow lookup.

## Current protection artifacts on the PR branch
- Exposure audit: `docs/RESEARCH-EXPOSURE-AUDIT.md`, blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`.
- Public reuse policy: `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`.
- Asset inventory: `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`, blob `992bf05308be8514973f8a55c05b2885acfb3cb2`, 60 data rows plus header.
- Dependency graph: `docs/RESEARCH-DEPENDENCY-GRAPH.csv`, blob `92185c95411f5112f7d3284acfdea176a0387a57`, 73 data rows plus header.
- Latest prior handoff: `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-19.md`, blob `8e9c0606dea92bf446943933f292dc895c3f1a80`.

## Fresh tree and PR reconciliation
- Re-fetched recursive main tree: 499 entries, 480 blobs, not truncated.
- Re-fetched recursive PR branch tree: 516 entries, 497 blobs, not truncated. This corrects the prior Run 19 handoff's branch-tree count of 515 entries / 496 blobs.
- PR comparison: 90 commits ahead, 0 behind; 23 changed paths. It is a large review unit; do not treat it as a small isolated change.
- Current five-file case-intelligence subtree paths and blob/size:
  - `data/forgotten-shareholders/case-intelligence/README.md` — `e482356c2af8ced19214bddc98e693297ff39881`, 6,776 bytes.
  - `data/forgotten-shareholders/case-intelligence/case-record.schema.json` — `23d39dc8a325380f5fdaac81d4b7d07eb120e636`, 13,887 bytes.
  - `data/forgotten-shareholders/case-intelligence/claim-dossier-template.md` — `ca2d04b0934017b93de9e556e5c3cf747a13e190`, 6,931 bytes.
  - `data/forgotten-shareholders/case-intelligence/evidence-ledger-template.csv` — `c2ec1610812eb97f7931e30ee7d0df6c5f791248`, 591 bytes.
  - `data/forgotten-shareholders/case-intelligence/private-document-security-architecture.md` — `f69798f14e8a7bad86fca1120399aa680a2dbe72`, 10,642 bytes.
- The five current-main case-intelligence files were previously inspected as blank schema/template/specification material. No populated claimant dossier or credential was confirmed in that bounded scope. This does not clear other claimant/case-adjacent files, Git history, forks or caches.

## Inventory and dependency evidence
- Parsed the actual CSV files from the PR branch: asset inventory = 60 data rows plus header; dependency graph = 73 data rows plus header.
- Inventory columns include path, main blob SHA, size, public URL, preliminary classification, content inspection, provenance/licensing, consumers, delivery mode, scan, decision, owner and rollback.
- The current inventory is partial: examples show representative-row inspection and targeted credential-pattern scans, not a complete content/PII scan for every file. Provenance/licensing and complete consumers are still open for multiple rows.
- The dependency graph documents 73 asset-to-consumer edges. Its own audit states test-suite, workflow, build, archive, Markdown-link, binary and full repository reference coverage remains incomplete.
- The inspected Finder uses 39 configured public CSV registers and retrieves full responses in the browser before local filtering. Other issuer pages similarly retrieve complete CSV/JSON datasets. Browser-side filtering is not server-side access control and does not prevent direct bulk retrieval.
- The public reuse policy remains a draft. It preserves individual investor discovery and does not promise perfect anti-copy protection.

## PR review and changed scope
- PR #158 metadata: open, Draft, unmerged; base main SHA matches current main; head SHA at start matches branch ref.
- The PR has 23 changed paths and 90 commits ahead. It includes five workflow changes, audit/policy/architecture/inventory/graph documents, the public policy page, and accumulated handoffs.
- No rebase, force push, merge, deployment or main modification was attempted.
- The PR description explicitly states GitHub Pages cannot enforce per-query server-side access control; the selective query gateway remains a future implementation gate.

## Security and privacy findings
- No new S1/C1 exposure was confirmed by this run's bounded metadata/tree review. No sensitive value was printed or copied into this handoff.
- Historical Run 03 S1 alert still lacks its exact affected path in an authoritative private record. Run 04 clears only the specifically re-inspected Radico file; do not equate the two without evidence.
- Public commercial prospect research exists under `data/forgotten-shareholders/commercial/`; prior audit describes it as R1 unpublished commercial targeting/outreach material. Its current publication status and licensing/use review remain open; this is not automatically an S1/C1 incident.
- Repository-wide C1/PII scan, claimant/case-adjacent file review, Git history, forks, mirrors and caches remain incomplete.
- The audit and policy docs were re-fetched. Policy last-updated date remains 25 December 2026 and status remains Draft pending qualified Indian counsel.

## Validation and safety
- Exact starting-head site CI passed: run `51872965350` on `aa9ce676961f28ac6a12548335df3345fe43c284`.
- No tests were run in this handoff-only batch.
- New handoff commit requires its own exact-head workflow lookup.
- No main modification, merge, deployment, dataset movement/deletion, robots.txt change, copy/print/accessibility restriction, history rewrite, external contact, vendor selection or investor-claim handling.
- Preserve free, login-free individual investor discovery, official source links, provenance, evidence status, personal print/save and accessibility.
- Screenshots, OCR and manual copying of visible material cannot be guaranteed impossible.

**Rollback:** this is a new handoff-only file on the existing PR branch. Revert only this file's commit if needed; no production data or main files are affected.

**Next:** verify CI for this new handoff commit; systematically finish the file-by-file asset inventory and all consumer edges; inspect all claimant/case-adjacent content and resolve the historical S1 path privately; complete C1 and Git-history/fork/cache review; finish action supply-chain and GitHub App permission review; design and test a synthetic-only selective-response prototype; obtain independent privacy/security/accessibility and qualified Indian legal reviews; test migration and rollback. Keep PR #158 Draft.


## Additional Run 20 case-template pattern scan
Re-fetched the five current-main case-intelligence blobs by their exact tree blob SHAs and ran a bounded pattern scan in memory. No matched values were emitted or logged. Email-address, Indian-mobile, PAN-like, Aadhaar-like, bank-account-length and common credential-token/private-key patterns produced no matches in these five files. Terms such as “folio”, “certificate” and “signature” occur as schema/template field names and policy instructions; these are structural references, not evidence of populated claimant data. The dossier remains a blank template and the evidence ledger a template. This is a limited pattern scan, not a semantic review of every possible identifier or a repository/history/fork/cache scan. Exact paths and blob SHAs are listed above. No sensitive values were copied into this report.
