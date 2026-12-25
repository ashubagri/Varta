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
