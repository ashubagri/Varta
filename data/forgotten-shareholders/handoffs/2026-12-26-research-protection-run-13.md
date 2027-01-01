# VARTA Research Protection — Run 13 handoff

**Date:** 26 December 2026
**Repository:** `ashubagri/Varta`
**Protection branch:** `research-protection-controlled-individual-2026-12-25`
**Main baseline:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`
**PR:** #158 — open, draft, unmerged.

## Work completed
- Inspected nine current-branch page/script consumers: Forgotten Shareholders landing, Company History Tracker, IEPF Filing Index, Recovery Pathway, Exchange Event Search, Certificate Decoder, fuzzy-company-search.js, CSE search module and MCA company-master module.
- Added 16 data-to-page edges to `docs/RESEARCH-DEPENDENCY-GRAPH.csv`; it now has 65 rows.
- Appended Run 13 to `docs/RESEARCH-EXPOSURE-AUDIT.md`.

## Confirmed full-file browser loads
- Forgotten Shareholders landing: 7 CSVs in parallel.
- Company History Tracker: 6 CSVs in parallel plus full normalized lifecycle JSON; CSE module fetches the CSE notice CSV.
- IEPF Filing Index: 2 CSVs in parallel.
- Exchange Event Search: full delisting register fetch plus direct CSV download link.
- Certificate Decoder and fuzzy company search: SEBI 1999 cohort / issuer-alias sources fetched in browser.
- Recovery Pathway: 7 issuer research CSVs fetched in parallel for selected issuer enrichment.

## Findings / limits
- These page paths expose complete public source files to browser clients. Tab-local handling of personal clues does not restrict retrieval of the issuer datasets themselves.
- Local filtered CSV export is an individual research function and must be preserved in any replacement design.
- Dependency graph is 65 rows and remains partial; systematic repo-wide reference search and workflow/build/test mapping are still open.
- No runtime behaviour changed; no data moved/deleted/hidden; no main edit, merge, deployment, migration, history rewrite or vendor selection.

## Next
1. Search every repository path for data-file references, direct links, browser fetches, workflow inputs/outputs, tests, build steps and generated artifacts.
2. Reconcile all consumers to the 60-row asset inventory and record untracked references.
3. Continue full repository/Git-history S1/C1 review and synthetic selective-response tests.
4. Re-run exact-head CI and keep PR #158 draft and main unchanged.
