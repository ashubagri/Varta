# VARTA Eight-Source Technology Programme

**Status date:** 2026-12-23  
**Production baseline:** `main` remains the sole production source of truth.  
**Research base:** PR #131 branch `research/varta-open-source-foundations`.  
**Scope:** eight technology workstreams first; then resume the preserved Individual Wealth Finder acceptance backlog.  
**Release rule:** no production integration or PR merge without explicit approval and exact-SHA validation.

## Programme rules
- Implement original VARTA-specific code; do not bulk-copy upstream repositories.
- Record upstream URL, observed licence, maintenance/security observations, VARTA use, tests, limitations and next step before adoption.
- Recheck upstream licence and dependency/security state at implementation time. Model weights and datasets can have terms separate from source-code licences.
- Use synthetic fixtures and public issuer-level evidence only. Keep private investor data out of code, tests, logs and public datasets.
- Machine-generated candidates, OCR results and extracted text are never proof of issuer identity, ownership or entitlement.
- Financial data must be user-supplied or licensed. Moving averages use daily `VAvg`/WAP only, never daily close.

## Eight-workstream completion matrix

| # | Workstream / upstream starting points | VARTA use | Current evidence | Status | Remaining exit criteria |
|---|---|---|---|---|---|
| 1 | Python/Pandas: https://github.com/pandas-dev/pandas (BSD-3-Clause) | Ingestion, schema checks, normalisation, deduplication, provenance and register audits | Isolated prototype in `tools/varta_research/`: structural CSV audit and synthetic tests. PR #131. | **Partial** | Add source-manifest validation, byte hashing, freshness checks, deterministic normalisation/deduplication tests and audit report. |
| 2 | NumPy https://github.com/numpy/numpy (BSD-3-Clause); SciPy https://github.com/scipy/scipy (BSD-3-Clause); Matplotlib https://github.com/matplotlib/matplotlib (verify exact licence/dependency terms) | Financial Research Lab and Data Quality Observatory | Daily VAvg/WAP moving-average prototype; close-only and missing-WAP inputs rejected. No market-data fetcher. | **Partial** | Add tested corporate-action/dividend descriptive statistics and reproducible visualisation on synthetic or properly licensed data. |
| 3 | scikit-learn https://github.com/scikit-learn/scikit-learn (BSD-3-Clause); evaluate models only after model-card/licence review | AI Document Research Lab; OCR triage and candidate entity ranking | No classifier/model deployed. | **Not started** | Build synthetic labelled corpus, baseline, precision/recall and calibration report; candidate-only output and human verification. |
| 4 | pypdf https://github.com/py-pdf/pypdf (BSD-3-Clause) | Page-aware document extraction | Existing page-level PDF extractor stores SHA-256, page number and review status; scanned pages flagged for OCR. | **Partial** | Add source URL, retrieval timestamp, page-level confidence, extraction-vs-inference type, citation anchors and tamper-evident manifest; test scanned and malformed PDFs. |
| 5 | OpenAI Agents SDK https://github.com/openai/openai-agents-python (MIT); official guide https://developers.openai.com/api/docs/guides/agents/sdk | Bounded orchestration and Evaluation/Trust Layer | Official SDK selected for evaluation; no runtime/API integration. | **Assessed** | Local/offline contract prototype; tool allowlist, strict schemas, citation checks, abstention and deterministic Evals. No secrets in repo. |
| 6 | Tesseract https://github.com/tesseract-ocr/tesseract (Apache-2.0); Gemma https://github.com/google-deepmind/gemma (implementation repo Apache-2.0; check exact model/version terms); https://ai.google.dev/gemma/docs | Scanned PDF OCR and multilingual/local experiments | Tesseract and Gemma identified; OCR language data and model-weight terms need separate checks. | **Assessed** | Prototype Hindi/English/Marwari OCR on synthetic/public sample pages, measure error, preserve image/page references and require human review. |
| 7 | MarkItDown https://github.com/microsoft/markitdown (MIT); Presidio https://github.com/data-privacy-stack/presidio (MIT; community-owned after transition) | Document conversion and privacy/redaction | Both projects identified. MarkItDown warns conversion uses current-process privileges; Presidio transitioned to community governance. | **Assessed** | Restricted no-network conversion; test PDF/office conversion and PII detection/redaction with synthetic fixtures; document false negatives and dependency risks. |
| 8 | Donne Martin: https://github.com/donnemartin/data-science-ipython-notebooks; https://github.com/donnemartin/system-design-primer; https://github.com/donnemartin/interactive-coding-challenges | Analytics, architecture and algorithm learning/reference | Repositories inspected. System Design Primer states CC BY 4.0; data-science notebooks contain third-party material requiring item-level licence checks. | **Assessed** | Original VARTA architecture decision record and exercises; cite learning sources; no notebook/asset copying without item-level clearance. |

## Eight product outcomes
1. **Intelligence Search** — issuer/security evidence search with source filters, dates and transparent uncertainty.
2. **AI Document Research Lab** — page-linked extraction, OCR triage and reviewer queue.
3. **Company Identity/History Graph** — evidence-backed legal names, CINs, ISINs, corporate actions and successor links; unresolved edges remain unresolved.
4. **Data Quality Observatory** — register counts, duplicate/missingness checks, freshness and provenance.
5. **Investor Recovery Assistant** — private, local-first checklists and official-route guidance; no claim submission and no public personal clues.
6. **Financial Research Lab** — reproducible analysis on licensed/user-supplied data and daily VAvg/WAP moving averages.
7. **Evaluation/Trust Layer** — synthetic regression cases, source/citation checks, abstention, privacy tests and human-review controls.
8. **Provider-neutral deployment architecture** — replaceable OCR/LLM/model adapters, local processing options, least privilege, auditability and rollback.

## Research notes — reviewed 2026-12-23
- OpenAI Agents SDK repository identifies MIT licensing and documents agents, tools, guardrails and handoffs. Official API docs are the implementation reference.
- Tesseract code is Apache-2.0; dependency and trained-language-data licences must be checked separately.
- Gemma implementation repository identifies Apache-2.0; model weights have version-specific terms. Google announced Gemma 4 under Apache-2.0; do not generalise this to earlier model generations.
- MarkItDown is MIT-licensed, supports multiple formats and warns conversion runs with current-process privileges. Use restricted local processing and narrow conversion functions.
- Presidio is MIT-licensed and has transitioned from Microsoft to community Data Privacy Stack governance; recheck maintenance and advisories.
- Donne Martin's System Design Primer states CC BY 4.0. The data-science notebook repository aggregates third-party content; each notebook/resource needs its own licence check.

## Release and acceptance boundary
This programme does not replace Finder acceptance. Finder acceptance remains withheld until all 39 public registers have source-level audits, provenance/freshness and primary issuer/security lineage are resolved or explicitly bounded, the 14-scenario synthetic matrix passes through the actual UI, privacy/security/accessibility/false-positive checks are complete, exact-main SHA CI and Pages deployment/live desktop/mobile tests pass, and the user accepts the result. Independent review remains deferred at the user's request; do not ask or arrange one. A passing prototype workflow is not Finder acceptance.

## First implementation slice
- `financial_indicators.py`: daily rolling averages use `VAvg` only; no close fallback.
- `register_audit.py`: structural CSV audit; does not claim legal identity, source freshness or ownership.
- `document_extract.py`: page-level PDF text extraction with file SHA-256 and review status.
- `tests/`: synthetic unit tests; dedicated workflow `.github/workflows/research-utilities.yml`.
- New provenance manifest validator and tests are being added in this branch.

## Change log
- **2026-12-23:** Initial programme matrix and upstream licence/security notes recorded. Workstreams 1, 2 and 4 have prototype foundations; 5–8 have source/licence/security assessment notes; 3 awaits a synthetic evaluation dataset and baseline. Tracking baseline only, not completion.
