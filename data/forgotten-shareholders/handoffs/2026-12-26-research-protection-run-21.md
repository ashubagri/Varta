# VARTA Research Protection — Run 21 handoff

**Date:** 26 December 2026 (Asia/Kolkata)  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Default branch:** `main`  
**PR:** #158 — open, Draft, unmerged  
**PR branch:** `research-protection-controlled-individual-2026-12-25`  
**Exact PR head at start and end of this run:** `73016afb8ea63e7520873801c246e68618123246`  
**PR base SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR comparison:** 92 commits ahead, 0 behind; PR metadata reports mergeable=true.  
**PR changed paths:** 24.  
**Other open PRs:** 40 (41 total including #158).

## Exact-head workflow evidence
- Exact PR head `73016afb8ea63e7520873801c246e68618123246`: VARTA site checks run `51879711960`, completed `success`, event `pull_request`, run number 3023.
- No other runs were returned for this head/event query.
- This is site CI only; it is not a privacy, security, accessibility, legal or production acceptance result.
- This handoff-only commit requires a fresh exact-head workflow lookup.

## Freshly retrieved protection artifacts
- Exposure audit: `docs/RESEARCH-EXPOSURE-AUDIT.md`, blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`, 70,630 characters.
- Public reuse policy: `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, blob `dbb944ea5d529bdadb8849fca2bdd9707d740369`, 4,995 characters; remains Draft, last updated 25-Dec-2026.
- Asset inventory: `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`, blob `992bf05308be8514973f8a55c05b2885acfb3cb2`, 60 data rows plus header; 68,487 characters.
- Dependency graph: `docs/RESEARCH-DEPENDENCY-GRAPH.csv`, blob `92185c95411f5112f7d3284acfdea176a0387a57`, 73 data rows plus header; 47,012 characters.
- Prior handoff Run 20: `data/forgotten-shareholders/handoffs/2026-12-26-research-protection-run-20.md`, blob `d90fc7ef08604f7d52f10a0b890f572ab744ea74`.

## Current tree verification limitation
- Main commit `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499` was re-fetched and confirmed.
- The GitHub connector exposed repository metadata and commit metadata but did not expose a recursive tree endpoint in this run. Therefore the latest recursive main/PR tree counts are not independently refreshed here; Run 20's recorded main tree is 499 entries / 480 blobs, and branch tree is 516 entries / 497 blobs. Do not present those as newly verified Run 21 counts.
- An attempt to fetch the audit from `main` returned 404 because the audit file is on the PR branch; the file was then fetched successfully from the exact PR branch.

## Inventory and dependency findings
- Actual CSV files were fetched and parsed; counts above are 60 and 73 respectively.
- Inventory schema contains path, main blob SHA, byte size, public URL, preliminary class, content inspection, provenance/licensing, consumers, delivery mode, personal-data/secret scan, decision, owner and rollback.
- The inventory itself still contains explicitly provisional entries. Example: the compiled playlist catalogue records its metadata origin and rights uncertainty, but complete consumer mapping and platform-terms review remain pending. A synthetic Finder fixture is identified as test-only, with 14 synthetic scenarios.
- Dependency graph rows cover documented asset-to-consumer edges, but the audit says test-suite, workflow, build, archive, Markdown-link, binary and complete repository-reference coverage remains unfinished.
- Current audit describes the Finder's 39 registers as full browser responses parsed locally. This is not selective server-side delivery; a browser visitor can retrieve the complete source files.
- The public search conducted this run returned similarly named unrelated VARTA projects and no authoritative public result about this repository. Repository findings are therefore grounded in the connected GitHub repository, not those unrelated search results.

## Case-intelligence and S1/C1 position
- Run 20 handoff records a bounded scan of the five case-intelligence files with no detected email, Indian-mobile, PAN-like, Aadhaar-like, bank-account-length or common credential/private-key patterns. It emitted no matched values.
- This does not clear claimant/case-adjacent files outside that five-file subtree, semantic edge cases, Git history, forks, mirrors or caches.
- Historical Run 03 S1 alert still lacks an authoritative exact path. Run 04 clears only the separately inspected Radico file. Do not conflate these records.
- No new S1/C1 exposure was confirmed by the Run 21 metadata and document review. No sensitive values were copied into this handoff.

## Review and change control
- PR #158 remains open, Draft and unmerged; base SHA equals current main. It has 92 commits ahead and 24 changed paths, so it remains a large review unit.
- PR metadata reports mergeable=true at this run's fresh check. No rebase, force push, merge or deployment was attempted.
- Main, application code and public datasets were not modified.
- No robots.txt, crawler, copy/print or accessibility change; no provider/vendor, database, WAF, analytics, AI service, package or external script introduced.
- No emails, registrar contacts or investor claims were handled.

## Remaining gates
1. Obtain a fresh complete recursive tree listing for main and PR head, with tree SHAs and truncation status.
2. Complete every file's actual-content review, classification, provenance/licence, all consumers, scan, decision, owner and rollback record; do not treat 60 rows as exhaustive.
3. Complete workflow, test, build, archive, Markdown, binary and direct-download dependency edges.
4. Inspect all claimant/case-adjacent material and recover the historical Run 03 S1 exact path privately.
5. Complete repository-wide C1/PII and Git history/fork/mirror/cache assessment.
6. Finish GitHub App installation-scope, workflow permissions, action pinning and artifact-handling review.
7. Design and test a synthetic-only selective query-response prototype: minimum fields, server-side controls, rate limits, anti-enumeration, privacy-safe logs, appeal path, and investor-access parity.
8. Obtain independent privacy, security and accessibility reviews; qualified Indian counsel review; migration and rollback tests.
9. Keep PR #158 Draft. Do not merge, deploy, alter main or restrict print/save/accessibility without explicit user approval.

**Rollback:** this is a new handoff-only file on the existing PR branch. Revert only this commit/file if needed; no production data or main files are affected.

**Investor-access invariant:** preserve free, login-free individual discovery, source links, provenance, evidence status, personal print/save and accessibility. Screenshots, OCR and manual copying of visible material cannot be guaranteed impossible.
