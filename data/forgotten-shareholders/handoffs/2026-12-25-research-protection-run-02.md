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
