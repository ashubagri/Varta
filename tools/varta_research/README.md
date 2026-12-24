# VARTA research utilities — isolated prototype

This package is an offline research layer, not a production service and not part of the public Finder runtime. It is intentionally isolated on a research branch while the Individual Wealth Finder's release gates remain open.

## 1. Individual Wealth Finder data engineering

- `register_audit.audit_registers()` reports rows, columns, blank cells and exact duplicate rows. Optional per-file schema contracts use normalised column names; duplicate normalisation collisions, missing required fields and duplicate business-key rows are surfaced separately.
- `provenance.validate_source_manifest()` validates publisher, source URL, retrieval timestamp, data vintage, record count, evidence status, review note and SHA-256 metadata. It rejects credential-bearing URLs and timezone-naive timestamps. When given a local source path, it verifies the manifest digest against exact file bytes.
- These checks report structural/provenance metadata only. They do **not** prove publisher authority, source completeness, legal issuer identity, security continuity, investor ownership, entitlement or nationwide coverage. Source evidence and human review remain separate gates.

## 2. Financial research

Use `financial_indicators.daily_wap_moving_averages()` with licensed or user-supplied daily data containing `Date` and `VAvg` (daily weighted average price/WAP). Moving averages are calculated from VAvg only; daily close is never used as a fallback. This prototype does not fetch or scrape NSE/BSE data. Before any market-data integration or public display, obtain provider permissions and record source, timestamp, delay, licence and adjustment basis under `data/forgotten-shareholders/market-data-integration-contract.md`.

## 3. AI/document research foundation

Use `document_extract.extract_pdf_pages()` to extract text page-by-page from annual reports, IEPF PDFs and issuer disclosures. Each page carries the source filename, SHA-256 digest, page number, extraction status and an explicit unverified review status. Image-only pages are flagged for OCR; this package does not silently invent OCR text or use an LLM to assert facts. Any future LLM stage must return page-level quotations/locations, preserve the source file hash, distinguish extracted text from inference, and require human verification before issuer identity, corporate-action or entitlement data are published.

## Open-source project references

- Pandas: https://github.com/pandas-dev/pandas — tabular data engineering and analysis.
- pypdf: https://github.com/py-pdf/pypdf — PDF text extraction.
- Hugging Face: https://github.com/huggingface — possible future model tooling, subject to model/data licences and privacy review.
- The Algorithms: https://github.com/TheAlgorithms/Python — educational algorithm reference, not a production dependency.

Use each upstream project's licence and attribution requirements. No upstream source is copied into this prototype.

## Run

```bash
python -m pip install -r tools/varta_research/requirements.txt
python -m unittest discover -s tools/varta_research/tests -v
```

All test fixtures are synthetic. Do not place PAN, Aadhaar, folio, DP/client IDs, signatures, bank details or private shareholder documents in this package or commit them to GitHub.


### Candidate-classifier evaluation (synthetic only)

`evaluate_candidate_classifier()` requires an explicit expected label (or `None`) for every case, rejects malformed/unknown labels, and reports per-class precision/recall together with abstention count/rate, candidate coverage and selective accuracy. This prevents an abstaining classifier from appearing effective merely because accepted candidates are measured without showing how many cases were declined. The output contains metrics only, not fixture text. It remains a rule-based synthetic baseline, not a trained or validated model.
