# VARTA Public Research Exposure Audit

**Audit type:** Read-only repository inventory; first-pass triage.  
**Reviewed ref:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**Date:** 25 December 2026.  
**No files were moved, deleted, hidden or modified as part of this audit.**

## 1. Inventory facts

- Repository visibility: public.
- GitHub Pages: enabled.
- Tracked file count in recursive Git tree: 480.
- Files matching `data/` paths or structured data extensions (CSV, JSON, XLS/XLSX, ZIP, Parquet, SQL): 241.
- Root `robots.txt`: `User-agent: * / Allow: /`; sitemap declared.
- The public repository exposes its Git tree and file history to anyone.

The 241 count is a search/inventory count, not a classification verdict. It includes data files and material under the data directory. Content and dependencies must be inspected before classifying or changing any item.

## 2. High-priority audit candidates

These are candidates for review because their names, locations or sizes indicate consolidated research, internal operations, case intelligence or broad structured registers. They are **not automatically declared confidential**; inspect contents and dependencies before action.

| Candidate path | Reason for review | Initial handling |
|---|---|---|
| `data/forgotten-shareholders/issuer-verification-register.csv` | Consolidated issuer verification register | R1 candidate |
| `data/forgotten-shareholders/iepf-issuer-filing-index.csv` | Filing index / issuer evidence structure | R1 candidate |
| `data/forgotten-shareholders/issuer-year-coverage.csv` | Coverage register | R1 candidate |
| `data/forgotten-shareholders/issuer-security-history.csv` | Security/issuer relationship data | R1 candidate |
| `data/forgotten-shareholders/issuer-identity-evidence.csv` | Identity evidence register | R1 candidate |
| `data/forgotten-shareholders/delisting-evidence-register.csv` | Consolidated evidence register | R1 candidate |
| `data/forgotten-shareholders/cse-217-issuer-research-queue.csv` | Research queue | R1 candidate |
| `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` | Finder source/provenance audit | R1 candidate |
| `data/forgotten-shareholders/progress-log.md` | Large operational progress log | R1 candidate |
| `data/forgotten-shareholders/case-intelligence/` | Case-intelligence schemas, templates and private-document architecture | R1/S1 content review required |
| `data/forgotten-shareholders/research/` and `handoffs/` | Research notes, detailed handoffs and work history | R1 candidate |
| `hydrogen-awakening-playlist-index.json` | Large structured public content index | P1/R1 classification required |

## 3. Immediate risk interpretation

1. Public files can be fetched directly even if the site has no download button.
2. Removing a file from the latest branch does not erase prior public Git history or existing clones/forks.
3. Some research notes may contain unpublished methodology, operational leads or references to personal case material. Their content must be inspected, not inferred from filenames.
4. The Finder may depend on public CSV/JSON assets. Moving them without dependency mapping could break legitimate individual search.
5. GitHub Pages alone cannot enforce per-query server-side disclosure or robust rate limits.

## 4. Required file-by-file audit fields

Create one row per public file with:
- exact path and blob SHA at audit ref;
- byte size and file type;
- public URL and whether linked from a page;
- pages/scripts/workflows that consume it;
- whether fetched by a browser and whether fetched in full;
- content classification P0/P1/R1/S1/C1;
- presence of personal data, case-specific data, unpublished leads or credentials;
- primary-source licensing/terms where relevant;
- minimum public fields needed for individual investor use;
- proposed action, owner, evidence and rollback method.

## 5. Safe sequencing

1. Complete file inventory and dependency mapping.
2. Inspect high-priority candidates and confirm whether any S1/C1 material is present.
3. Check Git history exposure and rotate any accidentally exposed credentials; do not assume deleting current files is sufficient.
4. Build synthetic-data tests for a narrow individual-record response.
5. Approve infrastructure and vendor risks before selecting a backend or WAF.
6. Migrate only after backup, dependency map, access test and rollback plan exist.
7. Re-run Finder acceptance and independent privacy/accessibility review.

## 6. Explicit non-actions

This audit does not:
- assert all 241 candidates are confidential;
- delete or rewrite public research data;
- change `robots.txt` to block AI crawlers;
- disable selection, copy, print, screenshots or accessibility functions;
- add an unreviewed third-party script or service;
- claim that any server-side protection is live.

## 7. Exit criteria

The audit is complete only when every public file has a classification and dependency record, all S1/C1 exposures are resolved, R1 assets are removed from public delivery and Git history risks are assessed, individual search remains usable, and independent tests verify both protection and investor access.


## 8. Sample content inspection and dependency-search results

Representative files were opened read-only after the initial inventory:

- `issuer-verification-register.csv` contains issuer-level candidate names, CINs, evidence assessments, source URLs, unresolved identity conflicts and next-verification notes. The inspected sample did not contain shareholder folios or claimant identity documents. It remains an R1 candidate because the complete structured register and its research assessments are exposed.
- `issuer-year-coverage.csv` contains issuer/FY-level coverage states and detailed research notes, including access restrictions, unreviewed filing states and source lineage. The inspected sample is issuer-level, not investor-wise. Treat as R1 pending a field-by-field review.
- `individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` contains register row counts, record grain, source lineage, coverage and limitations. It reveals internal audit structure and should be classified R1 unless a deliberately reduced public summary is designed.
- `data/forgotten-shareholders/case-intelligence/README.md` explicitly defines a public issuer research domain and a private client domain. It says the public repository may contain schemas, generic workflows, public issuer evidence and synthetic tests only; live client uploads, claimant personal data, private case records, credentials and investor-wise IEPF schedules must never be placed there. The README is a control statement, not proof that every other file complies.
- `progress-log.md` includes detailed operational status, source-access findings, workflow/run references and research process notes. It is not a claimant dossier in the inspected excerpt, but broad operational detail can aid reconstruction and should be reviewed as R1.

GitHub code-search checks found 17 matches for the issuer-verification register filename and 15 for the issuer-year coverage filename, confirming that multiple tracked files/pages refer to these assets. Search results must be fully enumerated and reviewed before moving any dataset. This is not yet a complete dependency graph.

### Revised immediate priorities

1. Finish enumerating all references and browser fetches for the highest-priority registers, especially the Finder and exchange-event search.
2. Inspect the complete case-intelligence subtree and all claimant/case-related files for actual personal data; do not infer exposure from filenames.
3. Preserve the issuer-level public record experience while designing a field-minimised individual response.
4. Keep current public files unchanged until a dependency-safe migration is approved.


## 9. Immediate execution — exact-main Finder and case-intelligence inspection

**Rechecked:** 25 December 2026.  
**Main SHA:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**Protection branch before this addendum:** `9777953b4952ed34e6d24eac924d1318f4a9f6c9`.

### Individual Wealth Finder: verified browser data flow

Inspected `individual-wealth-finder.html` on the reviewed main SHA, including its source registry, loader, search handler and result renderer. The page declares **39 fixed public CSV registers**. For a company-name search, it calls `Promise.all(sources.map(load))`; each loader performs `fetch(src.file)` and reads the complete response body with `response.text()` before parsing it in the browser. The page therefore downloads the full contents of all configured registers for an individual company query; it does not request a narrow server-side record response.

The existing test `tools/test_individual_wealth_finder.py` explicitly checks all 39 configured filenames, confirms each file exists and contains rows, and asserts the count of 39. This establishes a concrete dependency that must be preserved or deliberately replaced during any migration.

The inspected UI states that holder/family-name clues are not sent to these datasets and its test checks that personal clues are not persisted or transmitted. That is a meaningful client-side privacy safeguard, but it does **not** prevent bulk retrieval of the issuer-level source files by a visitor or independent HTTP client.

**Classification decision:** the 39 source registers remain **R1 migration candidates pending per-file content/licensing review**, not automatically confidential. Their present full-browser delivery is inconsistent with the target minimum-field P1 response architecture. Do not move or block them until every consumer and rollback path is mapped.

### Case-intelligence subtree: five tracked files inspected

The recursive subtree contains exactly five files at main:
- `README.md`
- `case-record.schema.json`
- `claim-dossier-template.md`
- `evidence-ledger-template.csv`
- `private-document-security-architecture.md`

The README defines a public issuer-research domain and a separate private client domain, and expressly prohibits live client uploads, claimant personal data, private case records, credentials and investor-wise IEPF schedules in the public repository. The schema is a data contract, not a populated case record. The dossier template is blank and explicitly says it contains no client data. The evidence-ledger CSV contains one clearly illustrative synthetic example row. The security architecture is a design document describing a future private portal and storage boundary; it does not itself implement those controls.

**Inspection result:** no populated claimant dossier, folio, signature, address, bank record or live client document was identified in these five inspected files. This finding is limited to this exact subtree and does not certify all research notes, handoffs, commercial materials, Git history, artifacts or other repository files as free of personal or confidential information. Keep the subtree's schemas/templates classified as public guidance only if their continued disclosure is intentional; keep any populated records out of public Git.

### Exact-head CI

GitHub Actions run `51734053620` (`VARTA site checks`) completed with conclusion **success** for PR #158 head `9777953b4952ed34e6d24eac924d1318f4a9f6c9`. This is the site-check workflow only; it is not an independent privacy/security review or acceptance of the protection design.

### Next required work

1. Enumerate and classify every one of the 39 CSVs by content, provenance/licensing, blob SHA, size and all consumers.
2. Enumerate references beyond the Finder (including exchange-event search, issuer panels, scripts and workflows) before any change.
3. Inspect all remaining claimant/case-adjacent handoffs, research notes and commercial files for actual sensitive content; report only paths and safe summaries.
4. Prototype a selective response using synthetic fixtures and tests that preserve login-free individual access, provenance, print/save and accessibility.
5. Keep the public source files unchanged until the dependency graph, backup and rollback plan are complete.


## 10. Current-run exact-main inventory baseline — 25 December 2026

Live re-fetch confirms main remains `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. Its recursive tree is complete (not truncated): 499 tree entries, 480 tracked blobs. A deterministic extension scan found **60 tracked public-data/downloadable-asset candidates** (CSV, JSON, PDF, spreadsheet, archive, image, audio/video, font and calendar extensions). The full path, main blob SHA, byte size, raw public URL, preliminary classification, inspection state, unresolved provenance/dependency fields and rollback reference are recorded in `docs/RESEARCH-PUBLIC-ASSET-INVENTORY.csv` on this protection branch.

This is an inventory baseline, **not** a completed file-by-file audit. For all rows other than the five inspected case-intelligence files, content inspection, provenance/licensing, consumer mapping and sensitive-data scanning remain explicitly pending. Preliminary R1 labels are risk-screening candidates, not a determination that underlying public facts or official records are proprietary. No source files were moved, deleted, hidden or rewritten.

### Live PR and CI recheck

- Main: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499` (unchanged).
- PR #158: open, draft, mergeable, base `main` at the current main SHA; head `bc14a561d64fbf02df5208c99bcc64cc67ff8446`.
- Exact-head pull-request workflow: run `51734979704`, `VARTA site checks`, completed / success.
- Combined commit-status endpoint returned no status entries. This is not evidence of additional checks.
- Other open PRs remain in the repository; this run made no changes to them. PR #158 remains isolated from main.

### Dependency mapping status

GitHub code-search queries were run for `individual-wealth-finder`, `exchange-lifecycle-events`, `recovery-pathway`, `issuer-verification-register` and `data/forgotten-shareholders`. Search output was broad and some output was truncated by the retrieval limit; it is discovery evidence only, not an exhaustive dependency graph. Exact source-level inspection has confirmed the Finder's 39-register full-browser fetch described above. Exchange-event, recovery-pathway and other public panel dependencies still require targeted file inspection and line-level mapping.

### Important current limitations

- Main does not contain `docs/RESEARCH-EXPOSURE-AUDIT.md`; that document exists on the PR branch. The latest main dated handoff surfaced by the tree is `data/forgotten-shareholders/handoff-rendered-blueprint-audit-pages-2026-12-25.md`, which is not a Research Protection handoff.
- The public asset inventory is not complete against all possible downloadable files (for example extensionless files, HTML/JS source, generated artifacts, Git LFS objects and Git history require separate review).
- No S1/C1 conclusion can be made for the repository as a whole from the limited subtree review.
- No synthetic query gateway has been implemented; only the architecture proposal exists. No vendor or infrastructure was selected.
- No independent legal, privacy, security or accessibility review has been completed.

### Next safe batch

Inspect all 60 asset contents and their exact page/script/workflow consumers; scan case-related handoffs and research material with redacted reporting; then extend the inventory with evidence-backed classification, licensing/provenance, fetch mode, test results and rollback owner. Preserve main and public access until migration gates are independently evidenced.


## 11. Current-run verified dependency mapping and sensitive-material triage — 25 December 2026

**Live main:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**PR #158 head at run start:** `495232a460c65f707853d344f9dd0236f587461d`; PR remained open and Draft, based on current main.  
**Protection branch:** `research-protection-controlled-individual-2026-12-25`.

### Exact dependency graph increment

Added `docs/RESEARCH-DEPENDENCY-GRAPH.csv` with 47 verified dependency rows: all 39 configured Finder CSVs plus the exchange search dataset and seven issuer-research panel datasets used by the recovery pathway. The graph records main blob SHA and byte size, consumer page and line region, fetch behaviour, personal-clue behaviour, user-access impact, decision and evidence.

Source inspection confirms:

- `individual-wealth-finder.html` lines 111–153 declares 39 CSV sources; lines 154–160 fetches each full response and parses it; lines 281–286 loads all 39 sources in parallel for a company query. The personal holder/family clues remain local in the inspected handler and the existing test asserts no transmission/persistence. This is not a server-side selective response.
- `exchange-event-search.html` line 46 links directly to the complete `delisting-evidence-register.csv`; lines 96–99 fetch and parse the complete CSV in-browser. The page checks for 155 rows before rendering. Print/save controls were not disabled.
- `recovery-pathway.html` lines 24–30 fetches seven public issuer datasets in parallel when populating a selected issuer research panel; lines 58 renders issuer-level IEPF evidence and source links. Its local checklist selections remain in the browser page; no claimant data is submitted by the inspected code.
- `exchange-lifecycle-events.json` is a separate normalized lifecycle dataset with 26 event records across 8 normalized issuers, 217 CSE notice rows in its stated source cohort and 6 normalized CSE rows. The inspected exchange-event search page uses the 155-row delisting CSV, not this JSON file. Additional consumer mapping for the JSON remains open.

### Provenance and actual-content checks

Inspected `individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`. It documents mixed source publishers, dates, row-grain and material coverage limitations for 40 registers. It also explicitly identifies non-primary candidate crosswalks and incomplete source links. This is useful provenance evidence, but it is not a blanket licence grant. Per-source terms and field-level review remain outstanding.

Opened the actual `issuer-verification-register.csv` and `issuer-year-coverage.csv` contents. They contain issuer-level candidate identity, CIN/status conflicts, research notes, source links and issuer/FY workqueue status; the inspected rows are not investor-wise claim schedules. Their internal research detail remains an R1 migration candidate pending a documented decision on which fields are needed for public individual search.

### Sensitive-material triage — limited and not a clean bill of health

The five-file case-intelligence subtree was inspected earlier and contains schemas, blank templates, a synthetic example row and architecture guidance. A separate claimant/case-related public research file was also inspected in this run. Its content includes a real-world recovery-case context, case-specific folio/certificate identifiers and contact-address references despite anonymisation language. This is treated as a **potential S1 exposure requiring immediate private maintainer review**. The exact path and sensitive values are deliberately omitted from this public audit and commit. Do not quote, copy, issue-link or reproduce any identifying values in public reports. No removal, rewrite or history operation was performed.

Pattern scans across six selected claimant/case-related files found no PAN-like, Aadhaar-like or Indian mobile-number pattern in the inspected text. That does not prove the repository is free of personal data: structured names, folio/certificate identifiers, addresses, email addresses, signatures, historical notices and image/PDF content require separate manual and binary-aware review. Email-pattern matches in the case file were provider-domain contacts, not automatically treated as claimant addresses; each use still requires context review. No credential/secret scan of the full repository or Git history has yet been completed.

### Current decisions

- Preserve all public files and individual search as-is pending review; no dataset move, deletion, crawler block, copy/print restriction or production migration.
- Keep the 39 Finder CSVs and exchange delisting CSV as full-browser exposure findings with an identified selective-response migration objective, not as a reason to break current access.
- Keep issuer research registers R1 candidates until source terms, content, legitimate public fields and dependency graph are fully reviewed.
- Keep the potentially case-specific material under private review. Any containment proposal must preserve evidence and rollback and must not rewrite Git history without explicit user approval.
- No backend, provider, WAF, database, package, AI service or external script selected or introduced.

### Remaining gates

1. Private maintainer decision and safe containment plan for the potential S1 case material; inspect historical Git exposure and forks without copying values into public channels.
2. Complete all 60 candidate asset content/provenance/licensing and consumer reviews; extend beyond extension-based inventory to HTML/JS, extensionless assets, LFS, Pages artifacts and Git history.
3. Finish JSON lifecycle dataset consumer graph and all search/issuer panel references.
4. Full repository and history credential scan; binary-aware personal-data review.
5. Synthetic-only selective-response prototype and negative tests for access control, enumeration, rate limiting, privacy-safe logging, appeal/correction, source links, print/save, accessibility and mobile behaviour.
6. Independent privacy, security and accessibility review; qualified Indian counsel review of the draft reuse policy.
7. Exact-head CI and review; migration, rollback and user-access acceptance evidence.

**No completion claim:** the inventory remains a 60-candidate baseline with only a small subset individually inspected. The dependency graph is a verified first increment, not an exhaustive graph.


## 12. Reinspection and correction of the Radico restructuring research file — 25 December 2026

The specific public issuer-research document previously flagged in Run 03 was re-fetched from both current `main` and the PR #158 head and inspected in full. **The earlier S1 alert was overstated for the current file content.** The inspected document contains issuer-level corporate-action research, public company identifiers, scheme ratios, public source URLs and published registrar/business contact routes. It did not contain claimant names, claimant folio/certificate numbers, distinctive numbers, personal addresses, personal email/phone details, bank details, signatures, PAN/Aadhaar or investor-wise IEPF schedules. Generic discussion of holder-level verification and folio mapping is not itself a disclosure of a claimant identifier.

As a minimisation step, the PR branch version now removes direct registrar email addresses and telephone numbers and directs readers to verify current contact routes through the official issuer websites. It adds a clear public-data boundary prohibiting claimant identifiers and private records. The issuer-level research, public scheme ratios, source links, uncertainty labels and investor guidance are retained.

**Current decision for this file:** public issuer-level research; no confirmed live claimant-data exposure in the inspected current blob. This is a file-specific finding only, not a repository-wide privacy clearance or Git-history scan. No conclusion is made about other files, prior versions, forks, caches, generated Pages artifacts or repository history. No history rewrite, main-branch edit, merge, deployment or data migration was performed.

**Exact PR branch replacement blob:** `1d9afb67fe86472afbf45ab2276596832e2554d2`.  
**Replacement commit:** `1962cd27029cd33ac17df5cb4df1c83882427f89`.


## Run 05 — live ref and exact-head CI recheck

**Run date:** 25 December 2026, 14:15 IST. This addendum records verification only; no source data, runtime code, public access, or main-branch content was changed.

- Live PR #158: open, Draft, mergeable; base branch `main`; base SHA `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; head branch `research-protection-controlled-individual-2026-12-25`; head SHA `220a56bce62c1b31a7d7a33d6459528a67db7bcd`.
- Exact-head `pull_request` workflow: VARTA site checks run `51752945810`, completed successfully for head `220a56bce62c1b31a7d7a33d6459528a67db7bcd`. Its job completed HTML/local-link, sitemap, mobile/tablet shareholder-page and Finder privacy/failure-state steps. The workflow step labels itself as using the existing Python regression suite with known main-branch baseline failures; a green workflow is not evidence those baseline failures were fixed.
- Exact-head `push` workflow: repository mirror run `51752941625`, completed successfully. This is a mirror workflow, not a protection/security test.
- Current inventory baseline remains 60 extension-identified public asset candidates; 47 dependency edges documented (39 Finder CSVs, 7 recovery-pathway datasets, 1 exchange-search CSV). These are not a complete file-by-file content/provenance/security classification.
- Case-intelligence subtree review remains limited to its five files. The earlier Run 03 claimant-material alert was corrected in Run 04 after exact-file reinspection; no repository-wide or Git-history S1/C1 clearance is implied.
- No safe additional code change was justified by this recheck. Remaining blockers: exhaustive tracked-public-asset inventory including extensionless/HTML/JS/LFS/Pages artifacts; per-file content, provenance/licensing and sensitive scan; all consumer mapping; case-adjacent notes/handoffs; synthetic-only selective-response prototype and threat tests; independent privacy/security/accessibility review; qualified Indian legal review; migration/rollback plan; history/forks/caches review (history rewrite not approved).
- Preserve free/login-free individual discovery, source links, provenance, print/save and accessibility. No robots, copy/print, data-movement, deletion, merge, deploy, history rewrite or external contact action was taken.


## Run 07 — live repository and workflow verification

**Run date:** 25 December 2026, 16:18 IST. Evidence-only update; no data, application code, access policy or main-branch content changed.

- Fresh main ref: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; main tree SHA: `1f75698cf0a629d1f157a349e695d537f001a12e`.
- Fresh PR #158: open, Draft, mergeable; base `main` at the same SHA; branch `research-protection-controlled-individual-2026-12-25`; head `3382c84ba0f85eac42016f64ef9d0f94a9bdfd8f`.
- PR recursive tree: 506 entries, including the five case-intelligence files, audit and handoff. Main recursive tree: 480 tracked blobs in the prior tree summary; PR tree is 506 entries. Audit and handoff are PR-branch documents and are not present at the current main paths (raw/main fetch returned 404); their current content was fetched from the PR branch.
- Exact-head `pull_request` VARTA site checks run `51765430241` completed successfully for the current head. Exact-head `push` mirror run `51765424025` completed successfully. These do not constitute independent privacy/security/accessibility certification.
- GitHub search returned 41 open PRs including #158 (40 others). No other PR was changed.
- Inventory remains 60 extension-identified candidates and 47 mapped dependency rows (39 Finder, 7 recovery-pathway, 1 exchange search); still not exhaustive, no per-file completion claim.
- The five case-intelligence files remain the only fully inspected subtree set documented to date. No new S1/C1 exposure finding is asserted in this run; claimant/case-adjacent repository-wide coverage, Git history, forks and caches remain unreviewed.
- No main write, merge, deployment, data move/deletion, robots/copy/print restriction, history rewrite or external contact. Branch protection status was not re-queried in this run; do not carry forward the earlier governance observation as a newly verified result.

**Remaining gates:** exhaustive content/provenance/licence/consumer inventory; full case-adjacent and S1/C1 scan; complete search/issuer/lifecycle dependency graph; synthetic-data selective-response prototype and negative tests; independent privacy/security/accessibility review; qualified Indian counsel review; migration/rollback plan; history/fork/cache review. Preserve free, login-free individual access, sources, print/save and accessibility.


## 12. Run 09 — certificate-scanner dependency and alert reconciliation

Live main remains `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; its complete recursive tree contains 499 entries / 480 blobs. PR #158 remains open and Draft on the current main base. The starting PR head's exact-head VARTA site-check workflow `51780304354` completed successfully; this does not certify the new documentation commit or independent security/privacy acceptance.

Source inspection of current-main `certificate-decoder.html` (blob `cf350c178607da1ac52b0a89c8b9708bfc1e7f1e`) found a further browser data consumer at line 30: it downloads and parses two complete issuer datasets in parallel. The dependency graph now includes both: `sebi-vanishing-notice-1999.csv` (blob `7388bdff0b5985f879ed010b7c10eaa441e87298`, 20,410 bytes) and `company-identity-aliases.csv` (blob `77796b5f91167c66174acae706dca46f35b56e90`, 15,061 bytes). Both contain issuer-level discovery records, not claimant records in the inspected content. Total mapped edges are now 49 (39 Finder + 7 recovery pathway + 1 exchange search + 2 certificate scanner). This is still partial.

The same page loads Tesseract.js v5 from jsDelivr. This pre-existing third-party script is a supply-chain/licensing/privacy review item; it was not added or changed in this run. CDN integrity, worker and language-data network behaviour, licence and operational fallback remain to be assessed.

**Correction to stale alert:** Run 03's potential-S1 statement was subsequently re-investigated in Run 04 for the exact flagged Radico restructuring file. Run 04 found issuer-level corporate-action research and no claimant-specific identifiers in that current blob. The Run 03 alert is superseded for that exact file only. Other case-adjacent material, current blobs outside inspected scope, binary assets and Git history/forks/caches remain unreviewed; no repository-wide S1/C1 clearance is asserted.

The 60-row extension-based asset list remains a candidate baseline, not a complete file-by-file audit. Inventory, dependency graph, audit and handoff are PR-branch documents, not present at the corresponding paths on main. No application code, datasets, main, robots, copy/print/accessibility controls, deployment or history were changed.


## Run 10 — certificate-decoder dependency verification and inventory correction

**Run date:** 25 December 2026, 19:21 IST.
- Live main SHA: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; recursive tree: 499 entries, 480 blobs, not truncated.
- PR #158: open, Draft; base remains current main; live head at run start `d58bdc8869bdf880daa9656950660e409385bb89`; GitHub now reports mergeable=true / clean. The prior Run 09 mergeable=false observation is stale and is not the current state.
- Open PR search returned 41 open PRs total including #158; 40 others untouched.
- Exact-head VARTA site checks run `51788340082` (pull_request) and mirror run `51788334704` (push) both completed successfully for the starting head above.

### Two additional full-browser dependencies verified
Inspected the complete current-main CSVs and `certificate-decoder.html`:
- `data/forgotten-shareholders/sebi-vanishing-notice-1999.csv`: blob `7388bdff0b5985f879ed010b7c10eaa441e87298`, 20,410 bytes. Issuer names from the 14-Sep-1999 SEBI public notice, with explicit caveats that listing/CIN/current status are unverified. The certificate decoder fetches the entire file and parses it in-browser at page load.
- `data/forgotten-shareholders/company-identity-aliases.csv`: blob `77796b5f91167c66174acae706dca46f35b56e90`, 15,061 bytes. Issuer aliases and identity statuses, including “Unverified” and “No automatic merge”. The certificate decoder fetches the entire file and parses it in-browser at page load.
- Consumer evidence: `certificate-decoder.html` inline script uses `Promise.all` over both CSV URLs, `fetch`, and `response.text()`; its issuer search runs locally over the complete cohort/alias arrays. OCR image processing is local in the browser, but Tesseract.js v5 is loaded from jsDelivr and remains a third-party supply-chain/privacy/licensing/worker-data review item.
- Both CSVs are P1 issuer-discovery data on inspected contents, not claimant datasets. No claimant identifiers or credentials were observed in these two current blobs. The SEBI notice is linked in the source rows; no explicit reuse licence was identified. Preserve attribution and verify source terms before redistribution.
- The inventory already contained both files, but their classification, content-inspection and consumer fields were incomplete. Those rows are corrected. Two certificate-decoder dependency edges are added. The updated graph contains exactly 49 data rows (47 prior rows plus two certificate-decoder consumer edges); this remains a partial graph, not an exhaustive repository-wide dependency map.

### S1 alert handling
Run 03's historical handoff records a separate claimant/case-related S1 lead, but the exact affected path is not preserved in the accessible handoff text; it says the path had been given privately in the earlier response. Run 04 clears only the specific Radico restructuring file and does not clear this separate lead. I cannot responsibly name a path from inference. This S1 lead remains unresolved pending retrieval of the original private alert/path or a complete case-adjacent content inspection. No sensitive values were reproduced or copied.

### Disposition
No main change, merge, deployment, dataset movement/deletion, history rewrite, robots/copy/print/accessibility change, external contact or provider integration. Preserve free individual access and source links. Next: complete claimant/case-adjacent file inspection and reconcile the historical S1 path; then continue asset-by-asset content/provenance/consumer review and synthetic-only architecture tests.


## Run 11 — live-head revalidation and case-adjacent content review

**Run date:** 25 December 2026, 20:17 IST.

### Live repository and PR state
- Main ref re-fetched: `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.
- Recursive main tree: 499 entries, 480 blobs, not truncated.
- PR #158: open, Draft, not merged; base SHA equals current main; head at run start `603a486bb838d5c90bc4da41a10afa4e50ea7497`; GitHub reports mergeable=true.
- Commit comparison: 34 commits ahead, 0 behind; merge base is current main. 41 open PRs total, including #158; 40 other PRs untouched.
- Exact-head pull_request workflow: VARTA site checks run `51795530015`, completed success. Exact-head push workflow: GitLab mirror run `51795524292`, completed success.

### Inventory and dependency artifact recount
- Public asset inventory: 60 data rows; blob `ba6d17471b0fb6723b32e021efbc0f918a0178a5`.
- Dependency graph: 49 data rows; blob `4b53fa742830fc9f213205d67102a47df8f2e8b8`.
- These are still partial artifacts. Inventory header has all requested fields, but most candidate rows explicitly remain uninspected/unverified/unmapped. The graph is not a complete repository-wide dependency map.

### Case-adjacent current-blob inspection
Re-fetched and inspected the five files under `data/forgotten-shareholders/case-intelligence/` plus four related current-main files: the 19-Dec case-intelligence foundation handoff, Radico restructuring research, CSE claim-routing/privacy research, and IEPF-5 claimant workflow.
- The five case-intelligence files are schemas, blank templates, synthetic examples and proposed security architecture; no populated claimant dossier was identified in these current blobs.
- The Radico current blob is issuer-level restructuring research; no claimant-specific identifier or credential pattern was observed. The Run 04 file-specific correction remains applicable only to this current file.
- The CSE routing note contains one published official contact route in the relevant official-routing section; this is not evidence of a private claimant contact or credential. No credential-assignment pattern was found.
- The IEPF-5 workflow note contains process guidance and evidence-field descriptions, not populated claimant records.
- Pattern scans were triage aids only; they do not replace human review, binary inspection or a secret scanner. No confirmed S1/C1 exposure was established in this inspected batch.

### Historical S1 alert limitation
The Run 03 handoff says one claimant/case-related public-research file contained real-case context and case-specific identifiers, but the exact path is not recorded in that handoff section. Run 04 re-inspected the Radico file and superseded the alert for that exact current blob only. I cannot safely infer that this was the same file referred to in the Run 03 alert. The historical S1 lead therefore remains unresolved; exact path recovery and full current-file inspection are required. No sensitive values are reproduced here.

### Licensing and public-access boundary
The repository metadata reports no declared GitHub licence. Source attribution in individual datasets does not establish a blanket reuse licence. Preserve public access and source links, but do not redistribute or migrate material until per-source terms are checked. No access restriction, copy/print restriction, crawler block or accessibility change was made.

### Changes, tests, rollback and blockers
- Documentation-only update to this audit and the laptop handoff; no application code, dataset, main, robots file or production configuration changed.
- Starting PR-head exact-head site checks and mirror checks both passed as recorded above. No code changed in this batch.
- Rollback: restore each document from its immediately preceding PR-branch blob/commit. Main and production remain unchanged.
- Remaining: exact path for historical S1 alert; all 480 current blobs and binary assets not reviewed; 60-row inventory not complete; 49-edge graph partial; synthetic selective-response prototype and security tests not implemented; independent privacy/security/accessibility review, qualified Indian legal review, migration and rollback design still pending.

**Disposition:** retain PR #158 as Draft. No merge, deployment, history rewrite, data movement/deletion, external contact or provider integration.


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


## Run 13 — live PR and artifact reconciliation

Re-fetched 25-Dec-2026 22:22 IST. Current main and PR base are `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. PR #158 is open, Draft, unmerged; head `5cc6e306a9ada6b7308f4277ed8f5adced3697f0`, 38 commits ahead and 0 behind main, GitHub mergeable=true. Exact-head VARTA site checks `51809789419` and mirror `51809785546` completed successfully; mirror is not a security test.

**Stale-reference correction:** Run 12's handoff text identifies `e7a311a50a4a61401e4980c6cd25951c53a51cee` as the final head, but live PR metadata/compare identify `5cc6e306a9ada6b7308f4277ed8f5adced3697f0`. Use the live head. Earlier assistant reports of additional Run 12 commits/commercial-file changes are not corroborated by the current PR compare: its nine changed paths do not include those commercial files. Do not treat those claims as implemented PR changes. Audit and handoff exist on the PR branch only; corresponding main paths return 404. Actual policy path is `docs/PUBLIC-RESEARCH-REUSE-POLICY.md`.

Inventory remains 60 candidate rows and dependency graph 49 rows; neither is complete. The five-file case-intelligence inspection is limited to those files. No repository-wide S1/C1 clearance, history/fork/cache review, synthetic query prototype, independent privacy/security/accessibility review or qualified Indian legal review is complete. Policy remains draft. No main edit, merge, deployment, dataset movement, history rewrite, crawler block or copy/print/accessibility restriction occurred.


## 9. Run 05 — eight issuer research registers inspected

**Review base:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Protection branch:** `research-protection-controlled-individual-2026-12-25`.

Eight full CSV files were retrieved from the exact main ref; schemas and representative rows were inspected. The inventory now records file-specific scope, provisional handling, source-quality caveats, known delivery mode and remaining review requirements:

- `issuer-verification-register.csv` — 136 issuer records; CIN/name conflicts and identity assessments.
- `iepf-issuer-filing-index.csv` — 164 issuer/form/FY records; filing status, aggregate-evidence gaps and source requirements.
- `issuer-year-coverage.csv` — 352 issuer/FY rows; annual-report and IEPF coverage states with detailed research notes.
- `issuer-identity-evidence.csv` — 115 issuer evidence records with source classes and identity assessments.
- `issuer-security-history.csv` — 139 issuer/security identifier lineage records with explicit proof limitations.
- `delisting-evidence-register.csv` — 155 issuer/event records; provisional leads remain distinguished from supported exchange evidence.
- `cse-217-issuer-research-queue.csv` — 217 issuer research rows with unresolved CIN, successor, security and RTA fields.
- `individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — 39 register-level provenance/coverage records.

### Findings and limits
- The inspected schemas and representative rows are issuer-, issuer-year-, issuer-event- or dataset-level; no claimant folio or identity-document fields were observed in the inspected samples.
- A targeted credential-pattern scan of each retrieved file returned no match. This is not a repository-wide secret scan or a complete manual row-by-row personal-data review.
- Source provenance is mixed. Official source URLs, issuer disclosures, parliamentary records, exchange data and secondary research are not interchangeable; a URL is not a reuse licence or proof of every proposition.
- Several files expose operational research assessments, unresolved identity conflicts, evidence gaps and verification queues. They remain classified R1 candidates for controlled handling even though the inspected samples are not claimant dossiers.
- Existing Finder/browser dependencies still retrieve full CSV responses. No data was moved, hidden, deleted or rewritten; individual access must not be broken.

Inventory update committed on the protection branch as `2f8d2a5cb9a51af40d7db444bc99fee9186c6766`. No main change, merge, deployment, history rewrite or infrastructure selection. Complete row-by-row review, full dependency mapping, licensing review and repository/history S1/C1 scan remain open.


## 10. Run 06 — eight exchange/corporate-history assets inspected

**Reviewed source:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Protection branch:** `research-protection-controlled-individual-2026-12-25`.

Eight additional assets were retrieved and inspected; the inventory now records their file-specific scope, source limitations, consumers/delivery and handling:

- `company-history-events.csv` — 33 issuer/security lifecycle events; sampled evidence includes third-party-hosted notice copies and provisional continuity claims.
- `company-name-successor-events.csv` — 14 issuer name-change/successor records; preserve distinctions between active and demat ISINs and do not auto-merge identities.
- `corporate-action-history.csv` — 8 issuer corporate-action records; aggregate split/conversion evidence is not proof of holder-level credit.
- `cse-2023-rule21b-delist.csv` — 217 rows from the CSE notice cohort; the notice does not by itself prove effective delisting date, exit price, successor or entitlement.
- `exchange-lifecycle-event.schema.json` — public schema/validation contract; no personal records observed.
- `exchange-lifecycle-events.json` — 26 normalized events across 8 issuers; coverage explicitly partial, with 217 CSE notice rows but only 6 normalized CSE events.
- `exchange-policy-frameworks.json` — exchange-wide policy frameworks, explicitly not issuer-specific lifecycle events.
- `historical-listing-evidence.csv` — 63 issuer/security evidence rows with unresolved historical continuity and verification caveats.

### Findings and limits
- Sampled data is issuer/security/event-level, not claimant folio-level. Targeted credential-pattern scans returned no matches. These findings do not constitute a full row-by-row personal-data or repository/history secrets clearance.
- Evidence quality varies by row and source. Third-party copies, issuer disclosures, exchange notices and primary regulator/exchange records must not be treated as equivalent. Source URLs do not establish redistribution rights.
- Several datasets are fetched in full by the Finder; keep them unchanged until dependencies, licensing, a synthetic selective response and rollback are verified.
- Keep explicit caveats: no inference of legal successor, current listing, ISIN continuity, exit payment or shareholder entitlement beyond each cited source.

The eight corresponding inventory rows were updated in commit `e324b249ba2c09377a3091be539f6cfee2eef01c`. No main change, merge, deployment, data migration, history rewrite or infrastructure selection. Remaining inventory candidates and complete dependency, licensing, S1/C1 and history scans remain open.


## Run 07 — BSE delisting cohorts and corporate-action templates

**Source:** main SHA `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. Retrieved five additional assets: BSE 2017 delisting cohort (55 rows), BSE 2023 compulsory-delisting cohort (73 rows), BSE status corrections (8 rows), and two empty corporate-action templates (header-only). The BSE files contain issuer/scrip/event data and primary notice URLs. Notice-level verification is not proof of exit price, current status, successor, payment or holder entitlement; separate fair-value/exit notices and later status changes require verification. The calculator template is not a validated valuation engine. The blank event template contains no case records.

Targeted credential-pattern scan found no match in these retrieved files. This is not a full row-by-row review of every asset or a repository/history S1/C1 clearance. Source terms/licensing remain unverified. No data was moved, hidden, deleted or changed on `main`; no production access control is deployed.


## Run 08 — parliamentary, MCA and NSE research registers

**Source:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. Eight more assets retrieved and inspected at header/schema and representative-record level: 2000 Lok Sabha 142-company status crosswalk; 24-company not-traceable crosswalk; MCA national issuer source register; national source coverage register; 70-name NSE cohort cross-check; NSE delisting committee order index; 2016–2018 NSE orders register; and 2020 NSE orders register.

The parliamentary files are historical government findings, not current legal status or proof of security continuity/entitlement. The MCA source register explicitly says its national-source work adds zero issuer rows and zero verified identities; the OGD company master underlying data cutoff is 2023-11-03, despite a later catalogue update. The 70-name NSE comparison checks only exact names against a partial 30-row index; a no-match is not evidence of no NSE listing/order. NSE order files mix individual primary orders/circulars, final notices and index-only entries; keep evidence granularity and committee/order/operative dates distinct. Exit/fair-value notices do not establish holder-specific payment.

Targeted credential-pattern scans found no match in the eight retrieved files. This is not full row-by-row clearance, a repository-wide scan or Git-history S1/C1 review. Source terms/licensing and complete page/workflow consumers remain open. No main edit, merge, deployment, data migration, deletion, history rewrite or vendor selection.


## 11. Run 09 — CSE/MCA candidates, IEPF disclosures and RTA records

**Reviewed source:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Protection branch:** `research-protection-controlled-individual-2026-12-25`. Eight assets were fully retrieved and inspected at full-file/header plus representative-record level; inventory rows were updated in commit `66ff34e16b96c90feba1b32b16bf47279b6ba761`.

- `cse-217-ogd-company-master-candidates.csv` — 217 CSE issuer candidate rows. The underlying MCA OGD company-master data cutoff is 2023-11-03 although catalogue metadata was updated 2026-10-13. Exact/alias matches remain candidates; no-match is not proof of absence and no legal identity is auto-verified.
- `iepf-public-disclosures.csv` — 23 issuer-level annual-report, aggregate and pre-transfer disclosure records. A notice is not proof of completed transfer; cumulative amount is not a period allocation or holder entitlement.
- `issuer-alias-evidence-register.csv` — 14 issuer identity/alias evidence records, mixing official MCA/SEBI and issuer/third-party-hosted evidence. Confidence and legal/security continuity limitations must be preserved.
- `issuer-dividend-disclosures.csv` — 46 issuer-level dividend/IEPF disclosures, including due dates and aggregate amounts; no holder-level entitlement inferred.
- `issuer-iepfevidence-register.csv` — 18 issuer-level evidence records. Issuer website indexes, notices and annual reports are not original MCA IEPF-2/IEPF-4 filing receipts unless specifically evidenced.
- `issuer-rta-contact-directory.csv` — 71 records with institutional email/phone/postal contact fields; many historical names remain pending, and current mandate must be distinguished from historic contact details.
- `issuer-rta-contacts.csv` — 5 records, including registrar transition/historical conflict notes (Vesuvius CBMSL vs current MUFG Intime).
- `issuer-rta-evidence.csv` — 6 report-period/issuer-site RTA records; report-period evidence does not establish appointment start/end or current mandate unless stated.

### Findings and limits
- Targeted credential-pattern scans found no match in the eight retrieved files. This is not a complete row-by-row privacy review, repository-wide secret scan or Git-history S1/C1 clearance.
- The RTA contact files contain institutional contact details and operational verification assessments; they remain R1 controlled-research candidates. Do not mistake public institutional contact details for claimant personal data, but do not treat historical contacts as current without reconfirmation.
- Source provenance is mixed and row-specific; public availability and a source URL do not establish a blanket redistribution licence.
- Existing full-browser delivery remains a bulk extraction risk where configured. No records were moved, hidden, deleted or rewritten; no selective-access gateway was deployed.
- No `main` modification, merge, deployment, migration, history rewrite or vendor selection. Remaining unreviewed assets, dependency mapping, licensing, full repository/history scans, selective-response testing, legal and independent reviews remain open.


## 12. Run 10 — IEPF access, provenance audits, source access, OGD, regional exchange, SEBI and synthetic fixtures

**Reviewed source:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. **Inventory update:** `8cc0476c38a29cb571ed1f1cdb980a999913ebc9`. Sixteen additional assets were retrieved; the 60-row inventory was updated.

- IEPF filing index, issuer document coverage and public disclosure templates are header-only; no filing/claim records are present in those templates.
- IEPF public access assessment distinguishes the restricted underlying IEPF-2/IEPF-4 datasets from a public issuer-level IEPF-2 search facility. The detailed access-control JSON prohibits collecting or reproducing investor-wise IEPF-2/IEPF-4 rows and personal identifiers; JMA's issuer-specific search remains not checked.
- Provenance field profile and structural audit cover 39 Finder registers. They document gaps in publisher, source vintage, retrieval dates, missing URLs and external source access; they do not certify all 39 registers as provenance-complete.
- Official data access register has 54 service/dataset entries spanning open, registered, restricted, licensed and authenticated access. Respect each classification; do not bypass CAPTCHA, login or subscription restrictions.
- OGD candidate file covers 70 SEBI 1999 starter names: checkpoint summary records 1 exact-name candidate, 34 alias candidates and 35 no-match. Last sync was a successful no-op with zero issuer rows processed; source cutoff remains 2023-11-03. This is not a fresh nationwide sync or identity verification.
- Quantity reconstruction file contains two illustrative arithmetic examples (100→1,000 split; 100→300 bonus); neither is a holder claim or validated entitlement engine.
- Regional exchange register contains 24 exchange records; SEBI directory source is stale and some exit-order evidence is incomplete. Exchange exit must not be conflated with issuer delisting.
- SEBI 1999 debarment files contain 49 historical name/event records each; names do not establish CIN, listing or current claim status.
- SEBI lifecycle controls summarize selected rules in the 2021 Delisting Regulations consolidated through 2025-09-03; apply the event-date version and transitional provisions, not automatic retrospective application.
- Finder fixture contains 14 explicitly synthetic scenarios; all private clues are synthetic and public_result fields are null in the fixture inputs.

### Findings and limits
- Targeted content inspection found no real claimant identifiers in the reviewed access-control, template, audit and synthetic-fixture records. This is bounded to these files; it is not a complete repository-wide secret scan, full manual privacy audit or Git-history S1/C1 clearance.
- IEPF-4 investor-wise information is restricted and must not enter VARTA. Public IEPF-2 issuer search is a discovery aid; no-result or inaccessible interface is not proof of non-filing.
- Access classifications, source dates and licence terms need periodic verification. Public URL does not equal permission for bulk redistribution.
- No data was moved, hidden, deleted or rewritten; no production selective-access gateway was implemented. No `main` edit, merge, deployment, migration, history rewrite or vendor selection.
- Remaining work: full per-file licensing and dependency mapping; full repository/history S1/C1 scans; independent privacy/security/accessibility review; synthetic gateway tests; qualified Indian legal review; and exact-head CI/acceptance checks.


## 13. Run 11 — case-intelligence boundary and private-document architecture

**Reviewed source:** protection branch at the start of this run; the public main baseline remains `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`. Five files in `data/forgotten-shareholders/case-intelligence/` were retrieved and inspected.

- `README.md` separates public issuer research from private client records and states that live intake must not begin until authenticated, encrypted, access-controlled storage and retention/audit controls exist. Its lifecycle distinguishes OCR drafts from human-verified evidence and keeps unidentified amounts separate.
- `case-record.schema.json` is a data contract, not a service. It uses opaque case/vault references, private evidence scope, explicit verification states, and separate issuer links, holding events, dividends, objections and actions. It defines sensitive fields but contains no populated case record.
- `claim-dossier-template.md` is blank and explicitly prohibits committing populated dossiers or client identifiers. It requires evidence citations, separate calculated versus allotted quantities, issuer-level IEPF distinctions, unresolved discrepancies and human approval before client use.
- `evidence-ledger-template.csv` contains one clearly synthetic demonstration row (CASE-DEMO-0001 / EVD-0001), a placeholder vault reference, an all-zero illustrative digest and an example.invalid URL. No real claimant case was observed.
- `private-document-security-architecture.md` is an implementation specification, not certification. It requires live upload to remain disabled pending authentication, case-scoped authorization, private object storage/KMS, quarantine/malware scanning, isolated OCR, no-PII logging, retention/deletion drills, independent review and human approval gates.

### Findings and limits
- These five files document a strong public/private boundary, but they do not implement a secure case-management service. Do not accept live claimant documents, upload real certificates/folios/signatures/bank or identity records, or ingest investor-wise IEPF schedules into this repository or public OCR services.
- The schema/template and synthetic row are safe to keep public subject to continued synthetic-only content. The private architecture document is a specification; its control list must not be represented as deployed controls.
- No live claimant record or credential was observed in the five inspected files. This is a bounded content inspection, not a full repository scan, Git-history S1/C1 clearance, independent privacy review or security certification.
- Inventory updated for the two case-intelligence assets included in the 60-row public asset register. The remaining three subtree documents are governance/specification material and are documented here; the 60-row inventory count is unchanged.
- No data was moved, hidden, deleted or rewritten; no live intake enabled; no main edit, merge, deployment, migration, history rewrite or vendor selection.

**Next:** continue the remaining inventory rows, then perform repository-wide and Git-history privacy/secret review, full dependency/provenance mapping, and synthetic selective-response testing. Keep PR #158 draft and main unchanged.


## 14. Run 12 — final explicitly pending inventory assets

Three inventory rows previously marked pending were retrieved and inspected in full:

- `nse-scheme-document-index-sample.csv` — 20 issuer scheme-index rows from the NSE corporate-filings index. Every row is a filing-stage lead, not a confirmed effective merger. NCLT order, effective date, allotment ratio, record date and new ISIN must be established before a successor chain is asserted. Public index access does not establish redistribution terms.
- `rta-directory.csv` — four provider records. Three are directory seeds not mapped to a cohort issuer. Bigshare is mapped to Charms Industries, but appointment effective date remains unestablished. A provider service page does not prove the issuer's current RTA mandate.
- `hydrogen-awakening-playlist-index.json` — full 616 KB JSON parsed; generated 2026-12-04; 18 playlist IDs, 20 API responses, 765 membership records, 397 unique video IDs, 13 playlists with item data, 40 exact duplicate-title groups, 165 multi-playlist memberships and two unclassified titles. Classification is provisional title-keyword routing; no transcript/content/rights review is implied. Platform terms and reuse rights for the compilation remain unreviewed.

### Findings and limits
- The two issuer research files contain issuer/provider metadata and public source URLs, not claimant records in the inspected content. Keep scheme entries as leads and RTA provider seeds distinct from issuer-mandate proof.
- The playlist index contains public playlist/video identifiers, titles and VARTA's title-based classification/arrangement. Do not claim ownership of underlying videos or platform facts; the original compilation may have distinct protectable elements, subject to legal/platform terms review. The file is directly downloadable as a large JSON object; no access restriction has been implemented.
- The three inventory rows are now populated with content, provenance, dependency and bounded scan notes. Inventory remains 60 rows. This closes only the three explicitly pending rows surfaced by the current inventory review; it does not close full licensing, consumer mapping, repository/history scans or independent review.
- No content was moved, hidden, deleted or rewritten. No main edit, merge, deployment, migration, history rewrite or vendor selection.

**Next:** inspect the remaining source-to-page dependency map and review the full repository/Git history for S1/C1 exposure. Any finding must be handled without printing secret values or exposing claimant data in public notes.


## 15. Run 13 — expanded page-to-data dependency mapping

Inspected the current branch versions of `forgotten-shareholders.html`, `company-history-tracker.html`, `iepf-filing-index.html`, `recovery-pathway.html`, `exchange-event-search.html`, `certificate-decoder.html`, `data/forgotten-shareholders/fuzzy-company-search.js`, `js/cse-217-search.js` and `js/mca-company-master.js`. Confirmed exact source lists and updated `docs/RESEARCH-DEPENDENCY-GRAPH.csv` with 16 additional page/data edges (65 total rows).

### Newly mapped direct browser consumers
- `forgotten-shareholders.html`: seven issuer CSVs loaded in parallel at page load — SEBI 1999 cohort, company aliases, issuer identity evidence, issuer/RTA contacts, dividend disclosures, IEPF evidence and issuer verification. This is full-file browser delivery, not a narrow query endpoint.
- `company-history-tracker.html`: six CSVs loaded in parallel — SEBI cohort, aliases, company-history events, issuer-security history, public IEPF disclosures and IEPF issuer filing index. It also fetches the full normalized `exchange-lifecycle-events.json` feed with `cache: no-store`. A separate CSE search module fetches the CSE notice CSV.
- `iepf-filing-index.html`: two CSVs loaded in parallel — issuer/form workqueue and dated public issuer disclosures. Investor-wise IEPF-2/IEPF-4 information remains excluded; only issuer-level public material belongs in VARTA.
- `exchange-event-search.html`: full `delisting-evidence-register.csv` is fetched and parsed; the page also exposes a direct full-CSV download link.
- `certificate-decoder.html` and `fuzzy-company-search.js`: both fetch the SEBI 1999 cohort and/or issuer-alias CSV in the browser for issuer-name discovery.
- `recovery-pathway.html`: seven CSVs fetched in parallel for selected issuer enrichment; the issuer selection is carried in the URL, not claimant personal data, according to the inspected page code.

### Privacy and access observations
- The Individual Wealth Finder's personal clue fields are described in the page as tab-local; the inspected code paths use issuer-level source datasets. This does not make the issuer CSVs private: full files remain independently retrievable from public URLs.
- Several pages provide direct download anchors in addition to browser fetches. The dependency graph records primary fetch consumers; direct-link exposure remains an additional route and must be checked before any migration.
- The company-history tracker performs a local filtered CSV export; preserve that individual research function when designing a selective-response replacement.
- The graph is now 65 asset-to-consumer rows. It is a documented partial map of inspected primary consumers, not yet a complete repository-wide search of every HTML, JavaScript, workflow, test, archive, build script or Markdown link.
- No production code or user-facing behaviour changed. No dataset moved, hidden, deleted or rewritten. No main edit, merge, deployment, migration, history rewrite or vendor selection.

**Next:** complete a systematic repository-wide search for every data-file reference and download route, including workflow/test/build consumers, then compare those findings against the 60-row inventory. Keep PR #158 draft and main unchanged.


## 16. Run 14 — Old Shares Problem Solver and test dependency checks

Inspected `old-shares-problem-solver.html`, `tools/test_forgotten_shareholders_evidence.py` and `tools/test_individual_wealth_finder.py`.

- Old Shares Problem Solver loads eight complete issuer/security CSVs in parallel when issuer evidence is requested: issuer verification, issuer security history, issuer identity evidence, company-history events, regional-exchange register, historical-listing evidence, CSE 217 notice register and company aliases. These are full browser responses; the user's entered company clue is used locally to filter the loaded data.
- The Finder regression test asserts the 39 configured source filenames and expected row counts, and includes the explicit `fetch(src.file)` full-register loader assertion. The evidence test suite reads many issuer registers and JSON event/schema files from the repository for offline validation. These are test dependencies, not separate public web endpoints.
- Updated the dependency graph with eight additional Old Shares Problem Solver edges; graph now contains 73 asset-to-consumer rows. Test-suite dependency mapping remains to be expanded and reconciled systematically, especially the broad evidence test suite's file reads and workflow invocations.

### Findings and limits
- This confirms another full-register browser consumer beyond the Finder, recovery page and history tracker. It must be included in any future selective-response parity tests.
- No application code or live behaviour changed. No data moved, hidden, deleted or rewritten. No main edit, merge, deployment, migration, history rewrite or vendor selection.
- GitHub code search and targeted source inspection are useful discovery aids but do not prove that every repository reference, historical commit, archive, build artifact or external mirror has been scanned.

**Next:** inventory all test/workflow/build dependencies, then perform the repository and Git-history S1/C1 scan with findings safely redacted. Keep PR #158 draft and main unchanged.


## Run 23 — evidence completeness and Old Shares dependency follow-up (26 December 2026)

A fresh structured review of the current inventory and dependency graph found:

- The public asset inventory contains 60 data rows. All 13 declared columns are populated in every row. This is **field completeness only**; it does not establish that the classifications, licensing, content scans or consumer maps are independently complete or correct.
- The dependency graph contains 73 data rows. Eight rows for the Old Shares Problem Solver had empty evidence cells. The corresponding eight main-branch CSV contents and the consumer page were fetched. Evidence entries now record exact source blob identifiers, content sizes, bounded scan outcomes and the consumer loader region.
- Targeted pattern scans of those eight CSVs and the consumer source found no email, PAN-like, Aadhaar-like, private-key or common GitHub-token pattern. Phone-like numeric heuristic hits occurred in four files and are explicitly unresolved for semantic review; these must not be treated as confirmed personal phone numbers or as cleared false positives.
- The eight evidence entries do not establish full row-by-row provenance, source licensing, semantic personal-data clearance, or complete workflow/test/build dependencies. Those remain open acceptance work.
- The 39-register Individual Wealth Finder still performs full-browser retrieval; client-side filtering is not selective server-side delivery.

No public data, application behaviour, crawler policy, print/save function or accessibility control was changed. No S1/C1 exposure was confirmed by this bounded eight-file scan. The historical Run 03 S1 alert remains unresolved pending recovery of its exact path.

The inventory and graph are still partial. Do not describe this audit as exhaustive or legally reviewed.

## 10. Run 11 — commercial prospect file inspection and live-state correction

**Reviewed:** 26 December 2026 (Asia/Kolkata).  
**Main:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; recursive tree `1f75698cf0a629d1f157a349e695d537f001a12e`, 499 entries / 480 blobs, not truncated.  
**PR #158 live head at inspection:** `b1756f355886ddcd67185ea32533302c0522003b`; base is the exact current main; comparison 97 ahead / 0 behind; GitHub reported mergeable=true and Draft=true. The Run 23 handoff's header records `ad2395a80abbc712cd8785c3a7bad3b6c3b5c8f9` as PR head, but that is the parent of the actual PR head, not the live head. Correct future handoffs from the live PR metadata.

### Commercial prospect research file

Inspected `data/forgotten-shareholders/commercial/first-25-prospect-research-list.md` (main blob `432f53a2ef189436c1717d4f585f926ce608e8f3`, 9,841 bytes). The file contains 25 prospect entries, outreach rationale/priority sequencing and eight contact-email fields. The eight email domains include free/public-mail providers. The table context identifies organisations, not named natural-person recipients; individual identity, consent and publication basis are not established. No phone, PAN-like, Aadhaar-like, bank-account, private-key or GitHub-token pattern was detected in this file. Do not reproduce email values in public audit or handoff.

**Classification:** R1 — unpublished commercial prospect research and prioritisation. This is a confirmed public exposure of internal targeting/outreach strategy and contact-route data. It is not classified as confirmed S1 because the inspected context does not establish that the addresses identify named natural persons. Treat contact linkage and consent as unresolved and require privacy review. No source licence/permission to republish the prospect compilation or contact details was established.

No application-code consumer was found in the targeted code search. The Markdown file remains directly retrievable from the public repository/raw URL. No file was moved, deleted, redacted or access-restricted. Inventory row added with exact blob, size, URL, bounded scan, decision and rollback reference.

### Scope limitation

This is a bounded file-level result. It does not clear the remaining claimant/case-adjacent research, Git history, forks, caches, Actions artifacts or external mirrors. The historical Run 03 S1 alert remains unresolved until its original exact path is recovered. No S1/C1 exposure is newly confirmed by this inspection.


## Run 27 — urgent inventory coverage reconciliation (26 December 2026)

**Reviewed main:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**Reviewed PR head before this audit update:** `9be322bbbd1e063a811f1ab792f2b9f4e59043ad`.

A deterministic path comparison was performed between the complete, non-truncated main tree and the current 61-row public asset inventory.

- The main tree contains 232 files under `data/forgotten-shareholders/` with `.csv`, `.json`, `.md` or `.txt` extensions.
- The inventory contains 61 unique paths.
- 173 of those 232 data-directory files are not represented in the inventory.
- This is a coverage gap, not a finding that all 173 files contain sensitive data. Many are handoffs, protocols, templates or research notes and require classification rather than automatic restriction.
- The inventory also contains two entries outside this exact extension/path subset; therefore the arithmetic is a scoped reconciliation, not a complete count of every inventory row against every tracked blob.

### Bounded content inspection

The following 14 main-branch files were fetched and scanned for common email, PAN-like, Aadhaar-like, Indian mobile-number, long numeric and common GitHub/AWS/private-key patterns:

- Five case-intelligence operating-model/schema/template/security-design files.
- CSE 217 issuer research queue and MCA OGD candidate output.
- Issuer verification, security-history, year-coverage, dividend-disclosure, RTA contact-directory and identity-evidence registers.
- IEPF issuer filing index.

No PAN-like, Aadhaar-like, private-key or common GitHub/AWS credential marker was detected in these 14 files. Pattern counts for long numbers and phone-like strings include likely financial/issuer identifiers and require semantic review; they are not confirmed personal-data findings. One email-pattern match in the issuer-year coverage register appears in a corporate research row; its role and publication basis require field-level review before any privacy clearance. The RTA directory contains public contact fields, but official source/provenance and contact accuracy remain separate review questions.

The case-intelligence files inspected are operating model, schema, blank dossier template, synthetic example ledger and security architecture; they are not populated claimant dossiers. This does not clear other case-adjacent files, the complete repository, Git history, forks, mirrors, caches or Actions artifacts.

### Required correction to project status

The prior 61-row inventory must not be described as a complete file-by-file inventory. The next substantial batch must classify the 173 missing data-directory paths and then reconcile the remaining tracked public assets. No file access was changed and no data was moved, deleted or rewritten.

### Immediate next actions

1. Prioritise all 173 missing data-directory paths by actual content, beginning with case/claimant-adjacent and public-downloadable registers.
2. Add inventory rows only after the corresponding file is actually inspected; label uninspected items explicitly as pending rather than inferring their contents from filenames.
3. Resolve the historical Run 03 S1 alert through repository history/object evidence.
4. Complete consumer mapping and selective-response prototype work; do not treat inventory completion alone as protection acceptance.
