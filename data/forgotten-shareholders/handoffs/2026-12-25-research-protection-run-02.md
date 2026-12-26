# VARTA Research Protection — run handoff

**Date:** 25 December 2026  
**Repository:** `ashubagri/Varta`  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Protection branch:** `research-protection-controlled-individual-2026-12-25`  
**PR:** #158 — open, draft, mergeable; base main SHA `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**PR head before this run's batch:** `bc14a561d64fbf02df5208c99bcc64cc67ff8446`  
**Latest batch commit:** `9f36debb168b44f876af412f9f492a84c828f1ed`

## Verified live state
- Main re-fetched from GitHub; SHA unchanged.
- Recursive tree at main is complete: 499 entries / 480 blobs.
- 60 structured/downloadable asset candidates identified by extension.
- PR #158 remains draft and open; no merge/deploy/main modification.
- Exact-head workflow run `51734979704` (VARTA site checks) passed for the pre-batch PR head `bc14a561d64fbf02df5208c99bcc64cc67ff8446`.
- Combined commit status returned no entries.
- 40 open PRs were returned by repository search; none other than #158 was modified.
- Latest dated main handoff found is `data/forgotten-shareholders/handoff-rendered-blueprint-audit-pages-2026-12-25.md`; no dedicated Research Protection handoff existed on main.

## Files changed on protection branch
1. `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv` — new 60-row asset baseline with exact main blob SHA, byte size, public raw URL, provisional class, inspection state, unresolved dependency/provenance fields, and rollback reference.
2. `docs/RESEARCH-EXPOSURE-AUDIT.md` — appended current-run live-state, inventory, CI and limitations update.

## Evidence and findings
- Finder source inspection on main confirms 39 configured CSV registers are downloaded in full by browser via `Promise.all(sources.map(load))`, `fetch(src.file)`, and `response.text()`.
- Existing Finder test asserts all 39 configured files exist and contain rows.
- Five-file case-intelligence subtree was inspected in prior batch; no populated claimant dossier or live case document was identified there. Scope is limited to that subtree.
- Search queries covered Finder, exchange-lifecycle events, recovery-pathway, issuer verification register and forgotten-shareholders paths; search results were broad/truncated and are not an exhaustive dependency graph.

## Test outcomes
- Pre-batch exact-head site-check workflow: success.
- No code or runtime behaviour changed in this batch; documentation-only. No new test run yet for latest batch SHA.
- Latest batch SHA must receive its own exact-head workflow run before CI status can be reported.

## Inventory counts and blockers
- 60 asset candidates inventoried by extension; 2 inventory/audit documents changed/added.
- File-by-file content inspection and provenance/licensing review: pending for 55+ asset candidates; case-intelligence five-file review done.
- Consumer/dependency map: Finder 39-register flow confirmed; full graph pending.
- S1/C1 scan: repository-wide review pending; no broad clean bill of health.
- Synthetic query-response prototype and tests: not yet implemented.
- Independent privacy/security/accessibility and qualified Indian counsel review: pending.
- No migration, deletion, robots change, copy/print restriction, history rewrite or external contact performed.

## Next actions
1. Fetch latest PR #158 head and run exact-head CI after this commit.
2. Inspect each asset's actual content, including the three Finder audit/provenance CSVs and large issuer registers; record provenance/licensing.
3. Map every consumer with targeted source inspection and code search, especially exchange-event search, recovery-pathway and public issuer panels.
4. Inspect claimant/case-related handoffs and research notes; report sensitive paths only through a private task channel, never values.
5. Build a synthetic-only selective-response prototype and threat tests without choosing infrastructure or introducing dependencies.
6. Keep PR #158 draft and main unchanged.



## Run 03 — dependency graph and sensitive-material triage

**Run date:** 25 December 2026.  
**Live main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**PR #158 at run start:** open, Draft, base main at the live SHA; head `495232a460c65f707853d344f9dd0236f587461d`.  
**Branch:** `research-protection-controlled-individual-2026-12-25`.  
**Batch commits:** inventory/dependency graph update `fb525922c72c2ba17ecbdc1dc854f3e35144bdfb`; dependency graph file commit `bf2c73c8a7cbe6a512d5df9c091f14194477fb7c`; audit update commit `18d75c2564b85cd87fd20749adc6f9a668877bc7`; handoff update is recorded in the current branch history.  
**Files changed:** `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv` (updated), `docs/RESEARCH-DEPENDENCY-GRAPH.csv` (new), `docs/RESEARCH-EXPOSURE-AUDIT.md` (updated), this handoff (updated). No main or production data changes.

### Exact inspected evidence
- Finder: 39 CSV sources; full browser fetch and parse for every search (`individual-wealth-finder.html` lines 111–153, 154–160, 281–286). Existing test checks no transmission/persistence of personal clues and validates the 39 source files.
- Exchange search: full CSV download link at `exchange-event-search.html` line 46; full browser fetch at lines 96–99; expected 155 rows.
- Recovery issuer panel: seven CSVs fetched in parallel at `recovery-pathway.html` lines 24–30; issuer-level IEPF/source rendering at line 58. No claimant values submitted by inspected panel code.
- Exchange lifecycle JSON: 26 normalized events, 8 issuers, 217 CSE notice rows in cohort and 6 normalized CSE rows. Not consumed by the inspected exchange-event-search page; other consumers remain to be mapped.
- Issuer verification and issuer-year files opened; inspected content is issuer-level identity/coverage and research notes, not investor-wise claim schedules.
- Provenance audit file opened; it documents mixed publishers, source dates, gaps and limitations; not a licence grant.

### Inventory and dependency counts
- Extension-based public data/downloadable candidate baseline: 60 rows, unchanged as a baseline.
- Finder source dependencies mapped: 39.
- Recovery pathway panel datasets mapped: 7.
- Exchange search CSV dependency mapped: 1.
- Dependency graph rows: 47 (39 + 7 + 1; one asset may be shared by pages).
- Case-intelligence subtree: 5 tracked files inspected earlier (schemas/templates/synthetic example/architecture).
- Six selected case-related files received pattern scanning; no PAN-like/Aadhaar-like/Indian-mobile-number matches in those inspected texts. This is not a full repository or history scan.

### Sensitive-material alert (private; do not copy into public issue/PR/audit)
One claimant/case-related file in the public research tree contains real-case context and case-specific folio/certificate identifiers and contact references despite anonymisation language. Treat as potential S1 exposure. Exact path was provided privately to the user in the run response; keep it out of public commits and reports. No file deletion, edit, history rewrite or containment action was performed. Next step is private maintainer review and an evidence-preserving containment plan, with explicit user approval before any removal or history operation.

### Tests / CI
- No runtime code changed in this batch; no new automated test run was started for the documentation/data-map changes.
- Exact-head workflow must be fetched for the final commit after the audit and handoff updates. Previous exact-head run at run start was `51742892701` (VARTA site checks, success) for the pre-batch head `495232a460c65f707853d344f9dd0236f587461d`; it does not validate this batch.
- Combined status endpoint returned no status entries at run start.

### Blockers / next steps
1. Private S1 triage, decide approved containment, review history/forks; no speculative public action.
2. Complete content/provenance/licensing/consumer review for all 60 candidates and non-extension assets.
3. Map all JSON lifecycle consumers and remaining issuer/search panels.
4. Full secret and binary-aware privacy scan.
5. Synthetic-only selective-response prototype; test rate limits, anti-enumeration, access control, privacy-safe logs, appeal/correction, provenance, print/save, accessibility and mobile.
6. Independent privacy/security/accessibility and Indian legal review; migration and rollback plan.


## Run 04 — Radico file reinspection and approved public minimisation

**Date:** 25 December 2026. The file flagged in Run 03 was re-fetched from current main and PR #158 head and inspected in full. The prior S1 alert was overstated for the current blob: the document contains issuer-level corporate-action research and published registrar contact routes, but no claimant names, folio/certificate identifiers, distinctive numbers, personal addresses/contact details, bank details, signatures, PAN/Aadhaar or investor-wise schedules. This is a file-specific correction, not a repository-wide clearance or history scan.

With the user's approval, the PR branch copy was updated to remove direct registrar email/telephone lines, add a strict public-data boundary and direct users to official issuer websites for current contacts. Issuer-level research and evidence were preserved. No main edit, merge, deployment, history rewrite, dataset migration or deletion was performed.

- Replacement blob: `1d9afb67fe86472afbf45ab2276596832e2554d2`
- Replacement commit: `1962cd27029cd33ac17df5cb4df1c83882427f89`
- Audit correction appended to `docs/RESEARCH-EXPOSURE-AUDIT.md`.
- Exact-head CI for the final PR head remains to be checked.
- Historical Git objects, forks, caches and generated Pages artifacts were not remediated; history rewriting remains unapproved and separately gated.


## Run 05 — 25 December 2026, 14:15 IST

### Live refs and workflow evidence
- Main base SHA re-fetched from live PR metadata: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.
- PR #158: open, Draft, mergeable; base `main` at that SHA; branch `research-protection-controlled-individual-2026-12-25`; head at run start `220a56bce62c1b31a7d7a33d6459528a67db7bcd`.
- Exact-head pull_request workflow: VARTA site checks run `51752945810`, success. Job steps included HTML/local links, sitemap, mobile/tablet shareholder pages, Finder privacy/failure states. Python regression step label notes known main-branch baseline failures; green workflow must not be represented as all regressions passing.
- Exact-head push workflow: mirror run `51752941625`, success; not a protection test.
- Open PR search re-fetched; #158 remains the protection PR. Other open PRs were not changed.

### This run's work
- Re-fetched live PR #158, current branch inventory/dependency graph/audit/handoff, exact-head workflows and changed-file list.
- Verified current audit and inventory are still a first-pass 60-candidate extension-based baseline, not complete file-by-file review. Dependency graph contains 47 edges: 39 Finder, 7 recovery-pathway, 1 exchange-search.
- No safe code or dataset change was warranted. No files moved/deleted/hidden; no main edit, merge, deployment, history rewrite, external contact or access restriction.

### Current blockers / next batch
1. Complete exhaustive public tree inventory, including extensionless files, HTML/JS, binary/LFS, generated Pages artifacts and workflow exposures.
2. Inspect actual contents and provenance/licensing for each asset; record exact main blob SHA, size, URL, scan outcome, consumers, decision, owner and rollback.
3. Expand dependency graph beyond 47 mapped edges and inspect all claimant/case-adjacent research notes/handoffs.
4. Build isolated synthetic-only selective-response prototype and tests; no provider/package/service selection before risk review and approval.
5. Independent privacy/security/accessibility review, Indian counsel review, migration and rollback plan remain outstanding.
6. Historical Git objects, forks and caches remain unreviewed; history rewrite is not approved.

### Counts
- Extension-identified public candidates: 60 (baseline, not exhaustive).
- Mapped dependency edges: 47 (39 + 7 + 1).
- Case-intelligence subtree files inspected: 5 (scope-limited).
- PR files changed: 8; latest commit for this run's handoff/audit update will be recorded after the sequential writes complete.


## Run 06 — live revalidation and case-intelligence boundary review

**Run date:** 25 December 2026.
**Live main SHA:** b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499.
**PR #158:** open, Draft, mergeable; base main at the exact live SHA; head at run start 24817c0d78bbc86825d26cc4194f561634e810a8.
**Exact-head workflows:** VARTA site checks run 51757599231 completed successfully; PR #158 run 51757592629 completed successfully; GitLab mirror run 51757591506 completed successfully. All three are attached to the exact PR head above.
**Other open PRs:** GitHub returned 40 open PRs in this repository; #158 remains the only PR touched in this protection task. Other branches target older base SHAs and were not modified.

### Current tree and documents
- Main recursive tree: 480 tracked blobs; PR tree: 506 entries, complete (truncated=false).
- Existing public asset inventory: 60 extension-based candidates; not exhaustive and not fully classified.
- Dependency graph: 47 mapped rows (39 Finder CSVs, 7 recovery-pathway CSVs, 1 exchange-search CSV).
- Current inventory blob: bf96d7265dd28a0113f18d47cc3d7545a7188162.
- Current dependency graph blob: c49cc23646a7968839f7746de551c8086182e549.
- Current audit blob: b1d6b40078cfc4c70cb38f216f626942e34c7fac.

### Case-intelligence content review
Re-fetched and inspected all five tracked files under data/forgotten-shareholders/case-intelligence/ on the PR branch: README operating model; case-record JSON schema; blank claim-dossier template; evidence-ledger CSV template; private-document security architecture.
The five files describe a public/private boundary and contain schemas, blank templates, architecture guidance and an explicitly synthetic example row. No populated claimant dossier or live client document was identified in these five files. This finding is limited to those five current blobs; it does not clear all claimant/case-related files, Git history, forks or caches.

Also re-inspected the public Radico restructuring page and IEPF claimant-workflow note. The Radico page currently contains issuer-level corporate-action research and a public-data boundary, not claimant-specific personal records. The IEPF workflow note is general process guidance. The earlier Run 03 S1 alert was subsequently corrected in Run 04 for the exact Radico file; do not treat that correction as a repository-wide S1 clearance. No actual S1/C1 value was copied into this handoff.

### New evidence and limitations
- The live main branch is not protected by branch protection (GitHub branch response reports protected=false, protection disabled). This is a repository governance risk; no setting was changed.
- Public repository code search confirms the Finder, recovery-pathway and exchange search are discoverable consumers, but search excerpts are not a complete dependency graph.
- GitHub Pages remains static; no server-side selective-response controls are deployed.
- No source licence grant was found in the inspected provenance audit. Public availability is not a licence conclusion.

### Actions and tests
- Documentation-only handoff update; no application code, dataset, robots file, deployment, main branch or PR state changed.
- Exact-head workflows listed above passed. No claim is made that these checks constitute independent privacy/security/accessibility certification.
- No new provider, package, external script, database, WAF or analytics integration was introduced.

### Remaining acceptance gates
1. Inspect every tracked public downloadable/browser-fetched asset by actual content; expand beyond extension-based 60-row candidate baseline, include non-extension assets and generated Pages artifacts; record per-file provenance/licence, consumers, classification, scan, decision, owner and rollback.
2. Finish complete consumer graph, including all search and issuer panels and lifecycle JSON consumers.
3. Complete repository-wide current-blob S1/C1 scan and separate Git-object/history/fork/cache review; maintain private handling of any confirmed sensitive path.
4. Build isolated synthetic-data-only selective-response prototype and test server-side authorisation, rate limits, anti-enumeration, privacy-safe logs, appeal/correction, provenance, source links, print/save, keyboard/screen-reader and mobile access.
5. Obtain independent privacy/security/accessibility review and qualified Indian counsel review of policy; legal enforceability remains unassessed.
6. Produce migration and rollback plan before any production movement. No migration or history rewrite is authorised.
7. Keep PR #158 Draft and preserve free, login-free individual discovery and accessibility.

**Run 06 disposition:** safe progress is evidence capture and scope clarification only. No production changes. Main remains unchanged.


## Run 07 — current exact-head checkpoint

**Run date:** 25 December 2026, 16:18 IST.
- Live main SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; main tree SHA: `1f75698cf0a629d1f157a349e695d537f001a12e`.
- PR #158: open, Draft, mergeable; base main SHA matches live main; branch `research-protection-controlled-individual-2026-12-25`; starting head SHA `3382c84ba0f85eac42016f64ef9d0f94a9bdfd8f`.
- PR recursive tree: 506 entries; main tree: 480 tracked blobs. Audit and handoff files are present on the PR branch, not at their corresponding main paths.
- Exact-head pull_request site-check run `51765430241`: completed/success. Exact-head push mirror run `51765424025`: completed/success. These are automated workflow results, not independent certification.
- GitHub search returned 41 open PRs total, including #158; 40 others were left untouched.
- Existing inventory: 60 extension-based candidate assets; dependency graph: 47 rows (39 Finder, 7 recovery pathway, 1 exchange search). Neither is exhaustive.
- No additional S1/C1 finding is made. Case-intelligence review is limited to the five files already inspected; repository-wide case-adjacent material, history, forks and caches remain open.
- This batch changes only audit/handoff documentation on the existing PR branch. No main, merge, deployment, data migration, robots/copy/print/accessibility change, history rewrite or external contact.

### Next actions
1. Continue actual-content inspection beyond the five-file case-intelligence subtree, prioritising claimant/case-adjacent material.
2. Expand the 60-candidate inventory to every tracked public data/download/browser-fetched asset, recording blob SHA, byte size, URL, provenance/licence, consumers, fetch mode, scan, decision, owner and rollback.
3. Complete the Finder, exchange search, recovery pathway, search, issuer-panel and lifecycle JSON dependency graph.
4. Build synthetic-only selective-response prototype and negative tests before evaluating infrastructure.
5. Obtain independent privacy/security/accessibility and qualified Indian legal reviews; document migration and rollback.
6. Re-fetch refs and exact-head workflows before any subsequent write. Keep PR #158 Draft.


## Run 08 — fresh live-state, exact-head CI and case-adjacent content review

**Run date:** 25 December 2026, 17:17 IST.

### Live GitHub state
- Repository default branch: `main`; repository is public.
- Live main/base SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499` (PR #158 base SHA matches).
- PR #158: open, Draft, mergeable; branch `research-protection-controlled-individual-2026-12-25`; exact head `f511b67e4e35b04dbb08cd0f530a8892d630765d`.
- GitHub search returned 41 open PRs, including #158; the other 40 were not modified.
- Exact-head `pull_request` workflow: VARTA site checks run `51773086482`, completed/success.
- Exact-head `push` workflow: GitLab mirror run `51773084759`, completed/success.
- Main audit and handoff paths requested under their current names returned 404; the protection audit and dated protection handoff are present on the PR branch. Do not describe them as already merged into main.

### Existing inventory and dependency artifacts re-fetched
- `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`: 60 data rows; blob `bf96d7265dd28a0113f18d47cc3d7545a7188162`. Columns cover path, main blob SHA, byte size, public URL, preliminary class, inspection, provenance/licensing, consumers, delivery, scan, decision, owner and rollback. Most individual-content, licence and scan fields remain pending; this is not a completed per-file audit.
- `docs/RESEARCH-DEPENDENCY-GRAPH.csv`: 47 data rows; blob `c49cc23646a7968839f7746de551c8086182e549`. The known 39 Finder + 7 recovery-pathway + 1 exchange-search mapping is not exhaustive; lifecycle JSON and broader search/issuer panels still need complete consumer mapping.

### Case-adjacent inspection increment
Read current-main content for:
- `data/forgotten-shareholders/radico-khaitan-three-company-restructuring-case.md` (blob `26f7e7a5deb0fc181fa501d70eddc331762e17f2`): issuer-level corporate-action lineage and public-source research. The note explicitly distinguishes issuer-level reconstruction from holder entitlement and says no investor-wise MCA/IEPFA data or personal shareholder information was accessed. No populated claimant folio/certificate/address/bank record was identified in this inspected content. The file is still a case-adjacent R1 review item because its detailed narrative and source trail require line-by-line public-interest/licensing review.
- `data/forgotten-shareholders/research/iepf5-claimant-workflow-2026-12-20.md` (blob `69a7e472bd55e5949cf653444cac8bb0d7517fa9`): public MCA/IEPFA process guidance; its own privacy statement says no claimant records or investor-wise filing rows. Treat as P0 guidance candidate, subject to source-link currency checks.
- `data/forgotten-shareholders/handoffs/2026-12-19-case-intelligence-foundation.md` (blob `c6ceec6b65978c58bc4729798a6bf8ace0e8212f`): historical foundation/test handoff; claims synthetic scenarios and no client personal data. It contains historical SHAs and should not be mistaken for current repository state.
- `data/forgotten-shareholders/commercial/first-outreach-drafts.md` (blob `6160ee36c09d7e72885df1248c01a54475d562ab`): draft outreach copy, no populated claimant dossier identified. R1 due to unpublished commercial strategy; keep drafts out of automated public discovery until explicit classification.
- Case-intelligence blank dossier template (blob `ca2d04b0934017b93de9e556e5c3cf747a13e190`), synthetic evidence ledger (blob `c2ec1610812eb97f7931e30ee7d0df6c5f791248`) and private-document architecture (blob `f69798f14e8a7bad86fca1120399aa680a2dbe72`) were re-read. Template is explicitly blank, ledger contains one illustrative synthetic row, architecture is design guidance and explicitly says live upload remains disabled pending gates.

**Exposure disposition:** no actual populated claimant S1 record or credential C1 was confirmed in this inspected batch. This is not a repository-wide clearance: search surfaced additional case-adjacent handoffs, shareholder roadmap, IEPF registers, issuer-specific pages and research notes not yet fully inspected. Do not expose any sensitive value in public documentation.

### Scope and next work
- No source datasets, application code, robots, copy/print/accessibility controls or main files changed.
- No Git history rewrite, merge, deployment, external service, contact or claim action.
- Next: inspect remaining case-related search results and all 60 inventory rows by actual content; validate inventory blob SHAs against current main; complete per-asset provenance/licence, consumer, scan and rollback; extend dependencies beyond 47 rows; prototype and test selective response using synthetic fixtures only.
- Keep PR #158 Draft. The two green workflows are automated checks only, not independent privacy/security/legal acceptance.


## Run 09 — live revalidation and certificate-scanner dependency increment

**Run date:** 25 December 2026, 18:23 IST.

### Live repository and PR state
- Live main SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; main tree SHA: `1f75698cf0a629d1f157a349e695d537f001a12e`.
- Main recursive tree: 499 entries, 480 blobs, complete (not truncated).
- PR #158: open, Draft, mergeable; base main at the exact live main SHA; branch `research-protection-controlled-individual-2026-12-25`; head at run start `627022f8cbfe69b7caa39391eb6d7ead969be731`.
- GitHub returned 41 open PRs including #158; 40 others were left untouched.
- Exact-head pull_request VARTA site checks for the starting head: run `51780304354`, completed/success. This is an automated site workflow, not independent privacy/security/accessibility certification.

### New dependency evidence
Inspected current-main `certificate-decoder.html` (blob `cf350c178607da1ac52b0a89c8b9708bfc1e7f1e`). At line 30 it fetches two complete CSV responses in parallel and parses them in-browser for issuer-name matching. Added both confirmed edges to `docs/RESEARCH-DEPENDENCY-GRAPH.csv`:
- `data/forgotten-shareholders/sebi-vanishing-notice-1999.csv` — blob `7388bdff0b5985f879ed010b7c10eaa441e87298`, 20,410 bytes, 70 data rows plus header.
- `data/forgotten-shareholders/company-identity-aliases.csv` — blob `77796b5f91167c66174acae706dca46f35b56e90`, 15,061 bytes, 84 data rows plus header.

Both are issuer-level discovery data. The inspected page asks for issuer/company clues and does not submit holder names or folio identifiers. The two datasets remain full-browser downloads; source terms/licensing and complete field-level review are still pending. The graph now has 49 mapped edges (39 Finder + 7 recovery pathway + 1 exchange search + 2 certificate scanner). This remains a partial dependency graph, not a complete repository-wide map.

The same page loads Tesseract.js v5 from jsDelivr at line 17. This is an existing third-party script dependency, not introduced in this run. Its integrity pinning, CDN supply-chain, worker/language-data network behaviour, licence and privacy implications remain to be assessed before any approval or change. No new external script or package was added.

### Sensitive-material alert reconciliation
The older Run 03 potential-S1 alert in this audit was followed by Run 04's full reinspection of the specifically flagged Radico restructuring file, which found issuer-level corporate-action research and no claimant-specific personal identifiers in that current blob. The Run 03 alert must therefore be treated as superseded for that exact file. This does not clear other case-adjacent material, other blobs or historical Git objects. Current Run 08/09 sampled inspections did not confirm a populated claimant dossier or credential. Repository-wide current-blob, binary, history, fork and cache review remains incomplete; no blanket clearance is claimed.

### Inventory and outstanding scope
- Main: 480 tracked blobs; the extension-based inventory remains 60 candidate rows and is not exhaustive.
- Dependency graph before this increment: 47 rows; after this increment: 49 rows.
- Five case-intelligence files previously inspected; broader claimant/case-related research and handoffs remain to be inspected.
- Audit and handoff files, as well as the inventory and dependency graph, are PR-branch artifacts and are not present at these paths on main. No claim that they are deployed or merged.

### Actions, validation and blockers
- One documentation/data-map file updated on PR branch; no application code, production data, main, robots, copy/print/accessibility settings changed.
- Starting-head site workflow passed; the new commit must receive its own exact-head workflow before CI is called current.
- No merge, deployment, dataset move/deletion, history rewrite, external contact, service/provider integration or claim processing.
- Remaining gates: inspect all tracked public data/downloadable/browser-fetched assets by actual content; validate provenance/licensing and scans; map all remaining page/script/workflow consumers; finish case-adjacent S1/C1 review; assess Git history/forks/caches; design and test a synthetic-only selective response; independent privacy/security/accessibility review; qualified Indian legal review; migration and rollback plan.

**Disposition:** continue on the existing PR only while its base remains current main and GitHub reports no conflict. Preserve free individual access, source links, evidence status, print/save and accessibility. Keep PR #158 Draft.


## Run 10 — 25 December 2026, 19:21 IST

### Live refs and exact-head checks
- Main SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; main tree SHA `1f75698cf0a629d1f157a349e695d537f001a12e`; 499 tree entries / 480 blobs.
- PR #158: open, Draft, base main at the live SHA; starting head `d58bdc8869bdf880daa9656950660e409385bb89`; GitHub mergeability refreshed to true / clean.
- 41 open PRs total; 40 other PRs untouched.
- Exact starting-head workflows: VARTA site checks `51788340082` success; mirror `51788334704` success. They do not validate the documentation commit made in Run 10.
### Files changed
- `docs/RESEARCH-DEPENDENCY-GRAPH.csv`: add two verified certificate-decoder full-fetch edges; prior file had 47 data rows, including an existing repeated SEBI/Finder relationship. Recount after update.
- `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`: complete current-content, P1 classification, provenance caveat, full-fetch consumers and scan result for the two SEBI cohort/alias CSVs.
- `docs/RESEARCH-EXPOSURE-AUDIT.md`: append Run 10 evidence, correct stale mergeability and record unresolved S1 alert limitation.
- This handoff: append Run 10.
### Test / rollback / blockers
- Documentation/data-map only; no runtime code changes. Existing exact-head workflows are green for the starting head; new head must receive its own checks.
- Inventory remains 60 extension-based candidates, not exhaustive; tree includes 480 blobs. Two rows now have actual-content review. Dependency graph contains 49 data rows (47 prior rows plus two certificate-decoder edges); still not an exhaustive repository-wide dependency graph.
- Rollback: restore each changed documentation file from its immediately preceding branch blob/commit; main and source datasets are unchanged.
- No synthetic prototype, independent review, counsel review, production migration or history/fork/cache review completed.
- S1: the Run 03 historical alert referred to the Radico restructuring research file. Run 04 re-inspected that exact current blob and superseded the alert for that file; it did not find claimant-specific identifiers or private personal records. This is not a repository-wide clearance. Other case-adjacent files, binary assets, history, forks and caches remain unreviewed.
- Next: exact-head CI; full claimant/case-adjacent content review; identify original S1 path from prior private alert if available; continue per-file inventory and provenance/licence checks.


### Run 10 final documentation-head checkpoint
- Final Run 10 documentation head before this handoff refresh: `7c2d7b2bfd25093f8bb8b24ab01ccc05a590dfd6`; the final handoff refresh commit is the branch head after this entry.
- Updated dependency graph count verified from CSV: 49 data rows. Inventory count: 60 data rows.
- Starting-head workflows `51788340082` (site checks) and `51788334704` (mirror) passed. Workflows triggered for the intermediate documentation head `7c2d7b2bfd25093f8bb8b24ab01ccc05a590dfd6` were queued at recheck: site checks `51795401852`, mirror `51795393893`; neither validates the final handoff refresh.
- Live PR recheck: open, Draft, base still current main, mergeable=true, mergeable_state=unstable while checks are pending. Main SHA unchanged.


## Run 11 — 25 December 2026, 20:17 IST

- Live main: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; recursive tree 499 entries / 480 blobs.
- PR #158: open, Draft, unmerged, base equals current main, starting head `603a486bb838d5c90bc4da41a10afa4e50ea7497`, mergeable=true; compare 34 ahead / 0 behind. 41 open PRs total; 40 others untouched.
- Exact-head site checks: `51795530015` success (pull_request). Exact-head mirror: `51795524292` success (push).
- Inventory: 60 data rows, still partial; graph: 49 data rows, still partial. Most inventory rows remain uninspected/unverified/unmapped.
- Re-inspected all five current case-intelligence files plus the case-intelligence foundation handoff, Radico research, CSE official claim-routing research and IEPF-5 workflow. No populated claimant dossier or confirmed S1/C1 value found in this batch. One published official contact route in CSE guidance is not a private claimant contact or credential.
- Run 03's S1 alert still cannot be conclusively reconciled: its handoff records the category of the exposure but not the exact path. Run 04 clears only the current Radico file. Do not infer they are the same file. Historical S1 lead remains unresolved pending exact path recovery and complete inspection.
- Repository metadata has no declared licence; dataset-specific source terms remain unverified. Attribution is not a reuse licence.
- Files changed: exposure audit (Run 11 evidence) and this handoff. Documentation only. Rollback: restore preceding PR-branch blobs. No main, app code, datasets, robots, copy/print/accessibility, deployment or history changes.
- Next: resolve historical S1 path from original private alert if available; inspect remaining claimant/case-related material and binary assets; complete actual-content/provenance/licence/consumer review for all inventory candidates; extend dependency graph; synthetic-only query prototype and tests; independent reviews and counsel.


## Run 12 — live revalidation and commercial/case-intelligence review

**Run date:** 25 December 2026, 21:18 IST.

### Live state
- Repository is public; default branch main. Live main SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.
- PR #158 is open, Draft, unmerged; base main at that SHA; current head at run start `e7a311a50a4a61401e4980c6cd25951c53a51cee`; GitHub reports mergeable=true.
- GitHub search returned 41 open PRs including #158; 40 others untouched.
- Exact-head pull_request workflow for PR head: VARTA site checks run `51802243638`, completed/success. Earlier workflow IDs are not substituted for this exact-head result.

### Newly inspected current-main material
- `data/forgotten-shareholders/commercial/first-25-prospect-research-list.md`, blob `432f53a2ef189436c1717d4f585f926ce608e8f3`, 9,841 bytes. It contains a 25-organisation prospect/channel shortlist, public directory-derived organisation contact routes, prioritisation and outreach sequencing. The inspected content says no organisation has been contacted or expressed interest. This is **R1 commercial research**, not a claimant dossier. Publicly listed organisation contact routes are present; no claimant folio, certificate, signature, bank record or credential was identified. Keep the shortlist out of automatic public discovery until its owner explicitly classifies it for publication and source terms are checked.
- `data/forgotten-shareholders/commercial/first-outreach-drafts.md`, blob `6160ee36c09d7e72885df1248c01a54475d562ab`, 3,936 bytes. Draft templates only; no populated recipient or sent message. **R1 commercial strategy**; no claimant data or credential observed.
- Re-inspected all five `data/forgotten-shareholders/case-intelligence/` current-main files: README `e482356c2af8ced19214bddc98e693297ff39881`; schema `23d39dc8a325380f5fdaac81d4b7d07eb120e636`; blank dossier template `ca2d04b0934017b93de9e556e5c3cf747a13e190`; synthetic evidence ledger `c2ec1610812eb97f7931e30ee7d0df6c5f791248`; proposed private-document architecture `f69798f14e8a7bad86fca1120399aa680a2dbe72`. No populated claimant dossier or actual S1/C1 value was confirmed in these five current blobs. The schema and templates describe sensitive fields but do not themselves contain claimant values.
- The evidence-ledger example is explicitly synthetic. The private-document architecture says live upload remains disabled pending release gates.

### Exposure and dependency disposition
- Newly reviewed commercial files are R1 because they expose unpublished prospect selection and outreach strategy. Their presence on public main is an actual public-disclosure of business research, but not a confirmed S1 claimant-data or C1 credential incident. No removal or history rewrite was performed.
- Public directory contact routes are organisation-level contacts. Their presence is not evidence of private claimant contact details. Recheck source terms and currentness before any republication or outreach.
- Existing inventory remains 60 rows and dependency graph 49 rows, both partial. No count is increased by this inspection because no new browser-fetch edge was established.
- The full case-intelligence subtree is five files and has been content-inspected in this run; wider case/claim-related repository material, binaries, history, forks and caches remain incomplete.
- Historical Run 03 S1 alert still lacks an exact path in accessible handoff text. Run 04 clears only the Radico current blob. Do not infer equivalence; the historical lead remains unresolved.

### Actions and remaining gates
- Updated only this audit and laptop handoff on the existing PR branch. No application code, data asset, main, robots, production configuration, access restriction or print/accessibility feature changed.
- Rollback: restore each updated document to its immediately preceding branch blob. No source dataset was moved or deleted.
- Still required: exhaustive 480-blob and binary review; complete 60-row actual-content/provenance/licensing/consumer/scan/owner/rollback inventory; complete dependency graph; recover and inspect historical S1 path; history/fork/cache review; synthetic-only selective-response prototype and security tests; independent privacy/security/accessibility review; qualified Indian legal review; migration/rollback plan.
- Keep PR #158 Draft. No merge, deployment, external contact, investor-claim handling, new provider or production service integration.


## Run 13 — live repository reconciliation and exact-head verification

**Run date:** 25 December 2026, 22:22 IST.

### Live GitHub state (re-fetched this run)
- Repository: public; default branch `main`; repository metadata confirms `ashubagri/Varta`.
- Latest main commit from GitHub commit search: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499` (25-Dec-2026 05:17:06 UTC). This matches PR #158 base SHA.
- PR #158: open, Draft, unmerged; base `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; branch `research-protection-controlled-individual-2026-12-25`; head `5cc6e306a9ada6b7308f4277ed8f5adced3697f0`; GitHub reports mergeable=true.
- Compare current main to PR head: 38 commits ahead, 0 behind; merge base is current main. Nine changed paths; 1,098 additions and 6 deletions in compare summary. No rebase or force update required for this documentation-only append.
- Repository open-PR search returned 41 entries in the first result page; PR #158 is included. No other PR was modified.

### Exact-head workflows
- Pull-request event on exact head `5cc6e306a9ada6b7308f4277ed8f5adced3697f0`: VARTA site checks run `51809789419`, completed/success.
- Push event on exact head: GitLab mirror run `51809785546`, completed/success. Mirror success is not a security test.
- The successful site workflow is automated repository validation only; it is not independent privacy, security, accessibility or legal certification.

### Reconciliation of stale prior handoff claims
- The Run 12 entry above names `e7a311a50a4a61401e4980c6cd25951c53a51cee` as its final PR head. Live GitHub PR metadata and commit comparison do not identify that SHA as the current PR head. The authoritative current head is `5cc6e306a9ada6b7308f4277ed8f5adced3697f0`. Treat the Run 12 head statement as stale/unverified; do not cite it as the branch head.
- Earlier assistant status reports described additional Run 12 commits and a changed commercial-file exposure batch. The live PR compare currently lists only nine changed paths and does not show those commercial files among the PR changes. Their current-main inspection statements remain historical notes, not evidence that commercial files were changed or contained by this PR.
- The live audit and handoff are PR-branch artifacts. Fetching their paths from `main` returned 404; they are not merged or deployed. The actual public policy file is `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`, not the previously queried alternate filename.

### Re-fetched artifact state
- Audit blob: `fd74100544b762266173b7ec2ee73198a21d74b5`.
- Handoff blob before this Run 13 append: `a603f725a2888c89f72f6353f746b4b794eb8c10`.
- Inventory: 60 data rows; extension/candidate baseline only, not a completed audit.
- Dependency graph: 49 data rows; known mappings remain partial. Its rows include 39 Finder dependencies, 7 recovery-pathway dependencies, 1 exchange-search dependency and 2 certificate-decoder dependencies; duplicate/shared assets can make row count differ from unique asset count.
- Case-intelligence README current-main blob: `e482356c2af8ced19214bddc98e693297ff39881`; it explicitly distinguishes public issuer research from private claimant data. The five-file subtree review is scope-limited and does not clear other claimant/case material, Git history, forks, caches or generated artifacts.
- No actual S1/C1 exposure is newly confirmed by this run. The Run 03 historical S1 alert was corrected for the exact Radico file in Run 04 only; no repository-wide clearance is asserted.

### Safe work and blockers
- This run is a read-only live reconciliation plus this handoff update. No application code, source dataset, policy, robots, copy/print/accessibility behaviour, main, deployment or infrastructure was changed.
- The public research policy remains a draft requiring qualified Indian counsel; it is not represented as enforceable or technically enforced. No server-side selective-response service or synthetic security prototype is implemented.
- Outstanding: full tracked-blob and binary/Pages/history exposure inventory; actual-content/provenance/licensing review per asset; complete consumer graph; unresolved historical S1 path recovery; synthetic-only selective-response prototype and negative tests; independent privacy/security/accessibility review; legal review; migration/rollback; history/fork/cache assessment.
- Rollback: restore this handoff to preceding blob `a603f725a2888c89f72f6353f746b4b794eb8c10` using the PR branch's normal reviewed commit process. Main and production assets remain unchanged.

**Next:** continue only after fresh ref/workflow checks; prioritize content inspection of remaining claimant/case-adjacent and binary assets, then close the per-file inventory and dependency graph. Keep PR #158 Draft and preserve free individual discovery, source links, provenance, print/save and accessibility.


## Run 10 — live revalidation and dependency-search reconciliation

**Run time:** 25 December 2026, 23:17 IST.  
**Live main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; tree SHA `1f75698cf0a629d1f157a349e695d537f001a12e`. The recursive main tree returned 499 entries, 480 blobs, not truncated.  
**PR #158 at run start:** open, unmerged, Draft; base main at the exact live main SHA; head `6cfc3a9c5743d7a8e6a42f55b5335e140f87773d`; GitHub mergeable=true. Compare: 40 commits ahead, 0 behind; nine changed paths.  
**Other open PRs:** repository search returned 41 open PRs including #158 (40 others); none modified.  
**Exact-head pull_request workflow:** `51817706968`, VARTA site checks, completed/success for starting head `6cfc3a9c5743d7a8e6a42f55b5335e140f87773d`. No other exact-head run was returned by this query.  
**Audit blob at run start:** `04aee09991f435f872c910c2f43850d1691ab6d7`. **Handoff blob:** `d779cf48459d5bf89e04c4b3e0329d6679f0ef2d`.

### Dependency-search findings (main code-search index)
- `company-history-tracker.html` fetches `data/forgotten-shareholders/exchange-lifecycle-events.json` and renders normalized lifecycle events. `tools/test_forgotten_shareholders_evidence.py` checks that feed's separate rendering and evidence status. This is a verified consumer not previously represented in the 49-row graph summary; graph completeness must be reconciled against this additional consumer/asset relationship.
- `recovery-pathway.html` is a consumer of the recovery-pathway register family; full file/line mapping remains to be recorded in the graph.
- Code search for Finder provenance surfaced structural/provenance audit CSVs and numerous dated issuer-register handoffs. These are not necessarily browser consumers; distinguish research lineage documents from runtime data dependencies.
- Search results are not exhaustive. Continue targeted source inspection and enumerate all consumers before claiming a complete graph.

### Safety and current blockers
- Main reports branch protection disabled (`protected=false`; required status checks off). No repository settings changed.
- Audit and handoff exist on the PR branch, not main; fetching those paths from main returns 404. They remain unmerged/unpublished artifacts.
- No new S1/C1 exposure was confirmed by this run. The Run 03 historical S1 lead remains unresolved because its exact path is not recorded in the accessible handoff; Run 04's Radico correction is limited to that exact file. Do not infer a repository-wide clearance.
- No code, data, policy, robots, copy/print/accessibility behaviour, deployment, infrastructure or main content changed. This run only revalidated refs/workflows and searched source dependencies.
- Inventory remains 60 candidate rows; dependency graph remains 49 rows pending correction/expansion. Main has 480 blobs; not all 480 have been content-inspected. Provenance/licensing and binary/history/fork/cache reviews remain incomplete.
- Synthetic-only selective-response prototype, threat tests, independent privacy/security/accessibility review, qualified Indian legal review, migration/rollback plan remain outstanding.

### Next actions
1. Inspect `company-history-tracker.html` and lifecycle JSON fully; add the exact dependency edge only after confirming whether it is already represented under another graph key.
2. Continue exhaustive current-main blob inventory, claimant/case-adjacent content review and provenance/licensing assessment.
3. Recover the historical Run 03 S1 path from an authoritative private task record before closing that alert; do not publish a potentially sensitive path.
4. Keep PR #158 Draft and main unchanged. No rebase or merge is required while base matches and GitHub reports mergeable.



## Run 05 — eight-register review and inventory update

**Run date:** 25 December 2026. **Reviewed source:** main SHA `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Branch commit:** `2f8d2a5cb9a51af40d7db444bc99fee9186c6766` (inventory update); audit document update follows in branch history.

Eight issuer-level CSVs were fully retrieved and their schemas/representative rows inspected: issuer verification (136 rows), IEPF filing index (164), issuer-year coverage (352), issuer identity evidence (115), issuer security history (139), delisting evidence (155), CSE 217 queue (217), and Finder source-provenance audit (39). File-specific descriptions, source caveats, consumer/delivery status and safe handling decisions are now recorded in `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv`.

No claimant folio or identity-document fields were observed in inspected samples. Targeted credential-pattern scans found no match. These are bounded findings only: no complete manual row-by-row personal-data review or repository-wide/history S1/C1 scan has been completed. All eight remain R1 candidates because of consolidated research assessments, operational queues, unresolved conflicts or provenance detail. Mixed source references do not establish blanket reuse permission. Full-browser CSV delivery remains a bulk-extraction exposure; do not move or hide data before a tested selective replacement protects individual investor access.

No main modification, merge, deployment, migration, history rewrite or vendor selection. Next: finish exact per-file source/consumer mapping, inspect the remaining asset candidates and research/handoff paths, run a repository/history secret and sensitive-data scan, then build a synthetic-only selective-response prototype and threat tests.


## Run 06 — exchange/corporate-history inspection

**Run date:** 25 December 2026. **Source:** main SHA `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Inventory update:** `e324b249ba2c09377a3091be539f6cfee2eef01c`.

Inspected eight more files: company-history events (33 rows), company-name/successor events (14), corporate-action history (8), CSE Rule 21(2)(b) notice cohort (217), lifecycle event schema, lifecycle events JSON (26 normalized events / 8 issuers; partial coverage), exchange policy frameworks JSON, and historical listing evidence (63 rows). Inventory entries now capture scope, source limitations, delivery and handling. Samples are issuer/security/event-level. Targeted credential-pattern checks found no match; full row-by-row personal-data review and repository/history S1/C1 scan remain incomplete. Source URLs are not reuse licences; third-party copies and official primary records must remain distinguished. Preserve explicit no-auto-merge, partial coverage and no-entitlement caveats.

No main changes, merge, deployment, migration, history rewrite or vendor selection. Continue remaining asset review, exact consumer mapping and source/licensing checks. The exact-head CI run on the prior branch commit was still in progress at start of this batch; recheck it after the new commits.


## Run 07 — BSE delisting cohorts and corporate-action templates

**Source main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Reviewed PR head before batch:** `646a637a03d869039da643cad7599a58cd909936`.

Inspected five more main-branch assets: `bse-2017-delisting-55.csv` (55 rows), `bse-2023-compulsory-delisting-73.csv` (73 rows), `bse-delisting-status-corrections.csv` (8 rows), `corporate-action-calculator-template.csv` (header only), and `corporate-actions-template.csv` (header only). Inventory now records their scope, source limits, provisional handling and rollback reference. The BSE cohorts are notice-level issuer/event evidence only; do not infer exit price, payment, successor or holder entitlement. The 2018 rescission/status corrections and 2026 delisting notices require current-status and separate exit-process verification. Templates contain no claimant data; calculator is not validated as a valuation/entitlement engine.

Targeted credential-pattern scan found no match in these five retrieved files. No complete row-by-row scan of all remaining assets, repository-wide secret scan or Git-history S1/C1 review was performed. Source licensing remains unverified. No main changes, merge, deployment, migration, deletion, history rewrite or vendor selection. Next: inspect remaining unreviewed data assets and complete source/consumer mapping; then conduct full repository/history scans and synthetic selective-access testing.


## Run 08 — parliamentary, MCA and NSE register inspection

**Main source SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Protection branch prior head:** `3a47a74519620bbf51feb596c05a2b5ae9dc6578`.

Retrieved and inspected eight assets at full-file retrieval plus header/schema and representative-row level: `lok-sabha-2000-142-company-status-crosswalk.csv`, `lok-sabha-2000-not-traceable-24-crosswalk.csv`, `mca-national-issuer-source-register.json`, `national-source-coverage-register.csv`, `nse-70-cohort-index-crosscheck-2026-12-11.csv`, `nse-delisting-committee-order-index.csv`, `nse-delisting-committee-orders-2016-2018.csv`, and `nse-delisting-committee-orders-2020.csv`. Updated the 60-row inventory with source scope, limitations, dependency uncertainty, scan scope and handling.

Key caveats: parliamentary status is historical; MCA national source register adds zero issuer rows and zero verified identities and notes OGD cutoff 2023-11-03; the 70-name NSE cross-check uses only 30 ingested order rows and exact-name matching; NSE order datasets mix individual orders/circulars, final notices and index-only leads. No negative conclusion, legal identity, final delisting, exit payment or holder entitlement should be inferred beyond each row's evidence.

Targeted credential-pattern scans found no match in these eight retrieved files. This is not full row-by-row review, repository-wide secret scan or Git-history S1/C1 clearance. Source licensing and full dependency graph remain incomplete. No `main` modification, merge, deployment, migration, deletion, history rewrite or vendor selection.


## Run 09 — CSE/MCA, IEPF and RTA records

**Run date:** 25 December 2026. **Source main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Inventory update:** `66ff34e16b96c90feba1b32b16bf47279b6ba761`.

Inspected eight additional files: CSE 217 OGD company-master candidates (217 rows); IEPF public disclosures (23); issuer alias evidence (14); issuer dividend disclosures (46); issuer IEPF evidence (18); issuer/RTA contact directory (71); issuer/RTA contacts (5); issuer/RTA evidence (6). Inventory and exposure audit now capture each file's scope, source limits, dependency/delivery status, bounded scan and handling.

Important controls: MCA company-master cutoff is 2023-11-03 despite catalogue metadata update in October 2026; CSE/MCA matches remain candidates, not verified legal identity. Issuer annual reports and pre-transfer notices do not prove completed IEPF transfer or holder entitlement. Issuer indexes/notices are not original IEPF-2/IEPF-4 receipts. RTA contact records include institutional contact details; historical appointments and registrar transitions must remain explicit and be reconfirmed before use.

Targeted credential-pattern scans found no match in these eight files. No complete row-by-row privacy review, repository-wide secret scan or Git-history S1/C1 clearance was performed. Source reuse terms and complete consumer graph remain incomplete. No main edit, merge, deployment, migration, deletion, history rewrite or vendor selection.

Next: inspect remaining unreviewed assets (including IEPF access controls, provenance/structural audit files, official data access, OGD sync, quantity rules, regional exchange and SEBI registers, Finder synthetic fixtures); then complete source/consumer mapping, full repository/history scans and synthetic selective-access threat testing. Keep PR #158 draft and main unchanged.


## Run 10 — access-control, provenance, OGD and synthetic fixture review

**Run date:** 25 December 2026. **Source main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Inventory update:** `8cc0476c38a29cb571ed1f1cdb980a999913ebc9`.

Inspected 16 additional assets: IEPF filing-index template, IEPF public-access assessment and controls, 39-register provenance field profile and structural audit, issuer-document and public-disclosure templates, official data access register (54 entries), OGD candidate crosswalk (70 rows) and sync status, quantity reconstruction examples (2), regional exchange register (24), SEBI 1999 debarment event/name registers (49 each), SEBI delisting lifecycle controls, and Finder synthetic fixture (14 scenarios). Updated the 60-row asset inventory and exposure audit.

Critical privacy boundary: IEPF-4 investor-wise records and investor-wise IEPF-2 attachments are restricted; do not collect, ingest, mirror or publish personal identifiers. Public IEPF-2 nodal search is issuer-level discovery only and does not prove a specific filing until a result is captured. OGD sync status is a successful no-op with 70 checkpoints, 1 exact, 34 alias, 35 no-match; zero issuer rows were processed in the last run. Underlying data cutoff is 2023-11-03. The two quantity examples are illustrative only. SEBI lifecycle summaries must be applied with the event-date regulation and transitional provisions. All 14 Finder fixture scenarios are explicitly synthetic.

Targeted review found no real claimant identifiers in these selected files. This is not a full repository/history secret scan or complete privacy clearance. Source terms and dependencies remain incompletely mapped. No main edit, merge, deployment, migration, deletion, history rewrite or vendor selection.

Next: complete remaining unreviewed assets (including playlist index and any other inventory rows not yet reviewed), inspect exact Finder consumer graph and test harness behavior, then perform full repository/history S1/C1 scans and synthetic-only selective-response testing. Keep PR #158 draft and main unchanged.


## Run 11 — fresh reconciliation (26 December 2026, 00:14 IST)

### Live GitHub state
- Re-fetched repository metadata: public repository `ashubagri/Varta`, default branch `main`.
- Main commit: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; main tree: `1f75698cf0a629d1f157a349e695d537f001a12e`.
- Recursive main tree response was not truncated: 499 entries / 480 blobs.
- PR #158: open, Draft, unmerged, mergeable at inspection; base SHA equals current main; head at start of this run: `0c74fe141c2f35178823c8b10b56c7cfda8e4b0d`.
- Open PR collection returned 41 total (PR #158 plus 40 others); no other PR was changed.
- Exact-head PR workflow run for starting head: VARTA site checks, run `51830173671`, completed successfully.
- Main branch API response reports branch protection disabled and required status checks off. No settings were changed.
- The audit and dedicated handoff are present on the PR head, but not on current main at the same paths. Do not describe them as main-published documents.

### Inventory / dependency evidence
- Re-fetched `docs/RESEARCH-EXPOSURE-AUDIT.md` from PR head; blob `73045dc61134e13faa54c2f551f4da30d38eb8ed`, 70,630 bytes.
- Its latest appended finding reports 73 asset-to-consumer rows. This supersedes earlier 49-row reports; verify the companion inventory/graph paths and row counts before quoting a new total as complete.
- Main tree baseline remains 480 tracked blobs. Audit records 241 data-oriented candidates and 60 extension-based downloadable/structured candidates; neither count is a full classification.
- Finder source on main configures 39 register files and loads them through browser `fetch(src.file)`, `response.text()`, and `Promise.all(sources.map(load))` (around lines 155–157 and 281 in the inspected source).
- `company-history-tracker.html` fetches six CSVs in one `Promise.all` at line 60 and separately fetches `exchange-lifecycle-events.json` around line 92; it renders source/evidence fields and provides an export action.
- No production query gateway or selective server response is implemented by this documentation update.

### PR scope / security review flag
- Current PR comparison reports 19 changed files. The PR diff includes changes to `.github/workflows/ogd-company-master-sync.yml` and `.github/workflows/ogd-national-company-master-import.yml`: each adds a GitHub App token action pinned to a commit, grants contents/pull-requests write to that token, checks out using the token, and changes candidate publication from direct main pushes to a generated review PR.
- This is safer than direct workflow pushes to main in principle, but it is a material workflow/security-scope change unrelated to the narrow protection documentation batch. Before approval, verify the App's installation scope and secret custody, token lifetime, fork/PR trigger exposure, action pin provenance, checkout/setup action pinning, branch naming/collision behaviour, duplicate PR handling, and whether workflow execution can expose candidate data in logs/artifacts. No secrets were fetched or printed.
- PR body and exact diff must be reviewed file-by-file; passing site checks alone does not approve these workflow changes.

### Limitations / blockers
- Audit/handoff paths return 404 on main because they are PR additions; main remains unchanged.
- The current handoff's opening metadata is stale (it names an earlier PR head). This append records the live starting head; it does not rewrite earlier historical entries.
- No complete 480-blob scan, full binary scan, repository-history/fork/cache scan, or independent S1/C1 clearance is evidenced here.
- The earlier Run 03 potential-S1 alert still lacks a recoverable exact path in the current handoff. Run 04 clears only the specifically re-inspected Radico current blob; it does not close an unidentified alert.
- No legal review, independent privacy/security/accessibility review, or production migration/rollback test is evidenced.

### Changes and tests
- This run's only planned write is this handoff append on the existing PR branch; no application code, dataset, public main file, crawler policy, or access control is changed.
- Starting-head site check: run `51830173671` success. A new exact-head run is required after this handoff commit.
- Rollback: restore this handoff to its pre-run blob `0778ede7a8eb4abf4c8ba6059400d1d5cdb5c37a` on the PR branch; no main rollback is needed.
