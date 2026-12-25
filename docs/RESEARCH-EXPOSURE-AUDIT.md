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
