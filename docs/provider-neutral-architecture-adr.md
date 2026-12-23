# VARTA Provider-Neutral Architecture Decision Record

**Status:** Proposed offline research architecture; not production approved.  
**Date:** 2026-12-23

## Decision

Use a provider-neutral pipeline with explicit evidence records and replaceable adapters. Keep ingestion, extraction, candidate classification, privacy review, orchestration, and presentation separate. All data entering this prototype is synthetic or public issuer-level material. Personal-investor evidence remains local-only and is not part of public registers.

## Pipeline boundaries

1. **Source intake:** accept an explicitly supplied public URL or local research file. Record publisher, URL, retrieval time, vintage, byte SHA-256, row/page count, and verification state. No undocumented endpoints or bulk scraping.
2. **Parsing adapters:** one adapter per format (PDF text, OCR, office conversion). Run in a restricted process with no secrets, no network unless explicitly approved, file-size/page/time limits, and a temporary working directory. A parser never writes to the public site.
3. **Evidence ledger:** preserve source ID, byte hash, page/section anchor, extraction-vs-inference type, confidence, and human-review state. Never overwrite raw source bytes; corrections create new versioned observations.
4. **Candidate services:** document type/entity suggestions may rank review work only. They cannot create issuer identity, successor lineage, ownership, entitlement, or claim status.
5. **Policy gateway:** allowlisted tools, strict argument schemas, read-only defaults, source/page citations, abstention when evidence is missing, and explicit human approval for any external action.
6. **Privacy gateway:** local-only synthetic test harness first; approved DLP adapter later. Redaction is defense-in-depth and is not a guarantee against all sensitive-data leakage.
7. **Evaluation:** deterministic synthetic cases, false-positive/false-negative metrics, citation validation, prompt-injection/tool-abuse cases, accessibility checks, and rollback evidence.
8. **Presentation:** expose source dates, uncertainty, limitations and official verification routes. Do not expose private investor clues or claim that no result means no holding.

## Adapter contract

Each adapter must declare: input formats, output schema/version, dependencies and licences, network access, filesystem access, secrets required (normally none), resource limits, telemetry/retention, error/abstention behavior, provenance fields, test fixtures, and rollback procedure. A provider is not enabled until its exact release, transitive dependencies, security advisories, data terms and operational permissions are reviewed.

## Security controls

- Least-privilege workflow token; no persisted checkout credentials.
- Immutable action references and reviewed lockfiles.
- No package installation from floating version ranges.
- No automatic model downloads, code execution, network calls, or hosted API integration during tests.
- Treat every PDF/HTML/office document as untrusted input; defend against parser exploits, decompression bombs, prompt injection and malicious links.
- No API keys, credentials, PAN, Aadhaar, OTP, bank details, signatures, folios, or DP/client IDs in public code, test fixtures, logs or prompts to unapproved services.
- Retain an auditable source manifest and exact commit SHA for every release.

## Consequences and limitations

This architecture adds explicit boundaries and makes provider replacement possible. It does not itself establish the security of any OCR, LLM, DLP, model, package, cloud host or deployment. No provider adapter is approved by this ADR. Pattern-based classification and redaction remain research-only and require independent evaluation before any real document use.
