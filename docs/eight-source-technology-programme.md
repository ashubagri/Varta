# VARTA Eight-Source Technology Programme

**Status date:** 2026-12-23  
**Production baseline:** `main` remains the sole production source of truth.  
**Research base:** PR #131 branch `research/varta-open-source-foundations`.  
**Scope:** eight technology workstreams first; then resume the preserved Individual Wealth Finder acceptance backlog.  
**Release rule:** no production integration or PR merge without explicit approval and exact-SHA validation.

## Programme rules
- Implement original VARTA-specific code; do not bulk-copy upstream repositories.
- Record upstream URL, licence, maintenance/security observations, VARTA use, tests, limitations and next step before adoption.
- Recheck upstream licence and dependency/security state at implementation time. Model weights and datasets can have terms separate from source-code licences.
- Use synthetic fixtures and public issuer-level evidence only. Keep private investor data out of code, tests, logs and public datasets.
- Machine-generated candidates, OCR results and extracted text are never proof of issuer identity, ownership or entitlement.
- Financial data must be user-supplied or licensed. Moving averages use daily `VAvg`/WAP only, never daily close.

## Eight-workstream completion matrix

| # | Workstream / upstream starting points | VARTA use | Current evidence | Status | Remaining exit criteria |
|---|---|---|---|---|---|
| 1 | Python/Pandas: https://github.com/pandas-dev/pandas (BSD-3-Clause) | Ingestion, schema checks, normalisation, deduplication, provenance and register audits | `register_audit.py` normalises headers, flags collisions/missing required fields and counts duplicate business keys; `provenance.py` validates source metadata and binds SHA-256 to exact bytes. Synthetic tests in PR #131. | **Partial** | Add per-register schema contracts, deterministic record normalisation/deduplication, freshness evaluation and an auditable 39-register output. |
| 2 | NumPy https://github.com/numpy/numpy (BSD-3-Clause); SciPy https://github.com/scipy/scipy (BSD-3-Clause); Matplotlib https://github.com/matplotlib/matplotlib (verify exact licence/dependency terms) | Financial Research Lab and Data Quality Observatory | Daily VAvg/WAP moving-average prototype; close-only and missing-WAP inputs rejected. No market-data fetcher. | **Partial** | Add tested corporate-action/dividend descriptive statistics and reproducible visualisation on synthetic or properly licensed data. |
| 3 | scikit-learn https://github.com/scikit-learn/scikit-learn (BSD-3-Clause); evaluate models only after model-card/licence review | AI Document Research Lab; OCR triage and candidate entity ranking | No classifier/model deployed. | **Not started** | Build synthetic labelled corpus, baseline, precision/recall and calibration report; candidate-only output and human verification. |
| 4 | pypdf https://github.com/py-pdf/pypdf (BSD-3-Clause) | Page-aware document extraction | Existing page-level PDF extractor stores SHA-256, page number and review status; scanned pages flagged for OCR. | **Partial** | Add source URL, retrieval timestamp, page-level confidence, extraction-vs-inference type, citation anchors and tamper-evident manifest; test scanned and malformed PDFs. |
| 5 | OpenAI Agents SDK https://github.com/openai/openai-agents-python (MIT); official guide https://developers.openai.com/api/docs/guides/agents/sdk | Bounded orchestration and Evaluation/Trust Layer | Official SDK assessed; no runtime/API integration. Hosted OpenAI Evals API/dashboard retired 2026-11-30; official guidance points to repeatable SDK testing/guardrails and Promptfoo. | **Assessed** | Local/offline contract prototype; tool allowlist, strict schemas, citation checks, abstention and deterministic evaluation. No secrets in repo. |
| 6 | Tesseract https://github.com/tesseract-ocr/tesseract (Apache-2.0); Gemma https://github.com/google-deepmind/gemma (implementation repo Apache-2.0; check exact model/version terms); https://ai.google.dev/gemma/docs | Scanned PDF OCR and multilingual/local experiments | Tesseract and Gemma identified; OCR language data and model-weight terms need separate checks. | **Assessed** | Prototype Hindi/English/Marwari OCR on synthetic/public sample pages, measure error, preserve image/page references and require human review. |
| 7 | MarkItDown https://github.com/microsoft/markitdown (MIT); Presidio https://github.com/data-privacy-stack/presidio (MIT; community-owned after transition) | Document conversion and privacy/redaction | Both projects identified. MarkItDown warns conversion uses current-process privileges; Presidio transitioned to community governance. | **Assessed** | Restricted no-network conversion; test PDF/office conversion and PII detection/redaction with synthetic fixtures; document false negatives and dependency risks. |
| 8 | Donne Martin: https://github.com/donnemartin/data-science-ipython-notebooks; https://github.com/donnemartin/system-design-primer; https://github.com/donnemartin/interactive-coding-challenges | Analytics, architecture and algorithm learning/reference | System Design Primer licence text states CC BY 4.0; repo describes itself as continually updated. Data-science notebooks aggregate third-party material requiring item-level licence checks. | **Assessed** | Original VARTA architecture decision record and exercises; cite learning sources; no notebook/asset copying without item-level clearance. |

## Eight product outcomes
1. **Intelligence Search** — issuer/security evidence search with source filters, dates and transparent uncertainty.
2. **AI Document Research Lab** — page-linked extraction, OCR triage and reviewer queue.
3. **Company Identity/History Graph** — evidence-backed legal names, CINs, ISINs, corporate actions and successor links; unresolved edges remain unresolved.
4. **Data Quality Observatory** — register counts, duplicate/missingness checks, freshness and provenance.
5. **Investor Recovery Assistant** — private, local-first checklists and official-route guidance; no claim submission and no public personal clues.
6. **Financial Research Lab** — reproducible analysis on licensed/user-supplied data and daily VAvg/WAP moving averages.
7. **Evaluation/Trust Layer** — synthetic regression cases, source/citation checks, abstention, privacy tests and human-review controls.
8. **Provider-neutral deployment architecture** — replaceable OCR/LLM/model adapters, local processing options, least privilege, auditability and rollback.

## Upstream review notes — checked 2026-12-23
- **OpenAI:** Agents SDK source repository identifies MIT licensing. Official SDK docs describe agents, tools, guardrails, handoffs and tracing. The OpenAI update says the hosted Evals API/dashboard retired from 2026-11-30; do not build a new dependency on the retired service. Use SDK deterministic tests/guardrails and evaluate Promptfoo as the current repeatable evaluation runner. No live model calls are needed for contract tests.
- **Google:** Tesseract code is Apache-2.0; language trained-data and Leptonica/dependency terms require separate review. Gemma implementation code licence does not automatically settle the terms for every model-weight version; record exact model card and terms before download or use.
- **Microsoft/community:** MarkItDown is MIT-licensed and supports multiple formats, but conversion runs with the current process's privileges; isolate it and restrict file types/resources. Presidio is MIT-licensed and has transitioned from Microsoft to community Data Privacy Stack governance; recheck maintenance and advisories.
- **Donne Martin:** System Design Primer licence file states CC BY 4.0. Its repository is described as continually updated. The data-science notebook repository aggregates third-party content; each notebook/resource needs item-level licence review. Use only concepts and independently authored VARTA implementations unless a specific asset is cleared.
- **Pandas/pypdf:** use their upstream package licences and pinned, reviewed dependency versions; no upstream code is copied into the prototype.

## Release and acceptance boundary
This programme does not replace Finder acceptance. Finder acceptance remains withheld until all 39 public registers have source-level audits, provenance/freshness and primary issuer/security lineage are resolved or explicitly bounded, the 14-scenario synthetic matrix passes through the actual UI, privacy/security/accessibility/false-positive checks are complete, exact-main SHA CI and Pages deployment/live desktop/mobile tests pass, and the user accepts the result. Independent review remains deferred at the user's request; do not ask or arrange one. A passing prototype workflow is not Finder acceptance.

## First implementation slice
- `financial_indicators.py`: daily rolling averages use `VAvg` only; no close fallback.
- `register_audit.py`: deterministic snake_case header normalisation, duplicate-header collision detection, optional per-file required-column checks, exact duplicate-row counts and optional duplicate business-key counts.
- `provenance.py`: required manifest fields, HTTPS URL validation, timezone-aware retrieval timestamp, ISO vintage, status/count/hash validation, and optional exact-file SHA-256 binding.
- `document_extract.py`: page-level PDF text extraction with file SHA-256 and review status.
- `tests/test_research_utilities.py`: synthetic schema normalisation/collision/missing-column/duplicate-key tests plus provenance hash, timestamp, URL and count validation; WAP/register/PDF tests retained.
- `research-utilities.yml`: security-gated static compilation only. Dependency installation and unit execution are blocked until a complete, reviewed, hash-locked dependency set and dependency-advisory review are available.

## Change log
- **2026-12-23:** Initial eight-workstream matrix and upstream licence/security notes recorded.
- **2026-12-23 22:xx IST:** Workstream 1 provenance validation hardened and source manifest bound to exact file bytes; synthetic tests added for malformed metadata, credentials, timezone, mismatched hashes and missing files.
- **2026-12-23 22:xx IST:** Workstream 1 register audit extended with deterministic column normalisation, collision detection, optional required-column contracts and duplicate business-key reporting. Four synthetic tests added. The code-test run on `c2a7db4d966f92698d6ccb09d9eb9a46c0afdcb3` exposed three WAP-window failures; explicit validation was committed at `38795c07429f42054b98e0a152ea851af92e450c`, but the next run still reproduced the failures. A repository-local `tools` package marker and import-path regression assertion were added in `f94505cdb5079776363aedcf1885e0c67e825009` and `a7c501176c62557843d79ab48c0b095b88dc4fec`. The current 21-test research workflow run `51383909631` is pending on `a7c501176c62557843d79ab48c0b095b88dc4fec`; do not claim it passes until complete. The earlier site-check run `51383365638` passed on an older commit, not current head. PR #131 remains Draft; no production files changed.

- **2026-12-23 security gate:** Reviewed the research workflow and direct requirements statically. The prior workflow used mutable action tags, persisted checkout credentials by default, upgraded pip at run time and installed broad unpinned dependency ranges. The latest observed run was cancelled before dependency installation; it is not a test pass. Replaced the workflow with a minimal static-only check: checkout is pinned to the verified upstream `actions/checkout` commit `11bd71901bbe5b1630ceea73d27597364c9af683`, checkout credentials are not persisted, permissions remain `contents: read`, and no packages are installed or imported. `actions/checkout` and `actions/setup-python` upstream metadata and MIT licence files were inspected; setup-python is no longer required by this static-only workflow. Dependency installation, unit tests, OCR/model adoption and all runtime integrations remain fail-closed until transitive dependency versions, hashes, provenance, licences and advisories are reviewed. Workflow change committed as `435a91441f91027eb82b65c29727f432a0f99524`; its static-check result is pending. This is a security containment step, not completion of any workstream.
