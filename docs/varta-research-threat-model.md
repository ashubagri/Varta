# VARTA Research Prototype — Threat Model, Data Flow and Rollback

**Status:** Research-only, offline prototype. This document does not authorise production integration, public uploads, external model calls or investor-data processing.

## 1. Scope and security objectives

Protect:
- private investor clues and documents from public transmission or accidental commit;
- source-document integrity, provenance and page-level citation;
- issuer/security identity from unsupported joins or model hallucination;
- dependency and tool supply chain from unreviewed execution;
- repository main, production website and user data from research-branch changes.

Security objectives:
1. Minimise collected data; synthetic fixtures only in CI.
2. Preserve original source bytes and record SHA-256 before extraction.
3. Distinguish source extraction, model inference and human annotation.
4. Require explicit source/page citations or abstain.
5. Keep candidate identity/ownership/entitlement assertions unverified until primary evidence and human review.
6. Fail closed on malformed inputs, unknown schemas, unapproved tools and untrusted dependencies.
7. Keep production unchanged until exact-SHA review, approval and rollback readiness.

## 2. Assets and trust boundaries

| Asset | Sensitivity / integrity need | Current location | Boundary |
|---|---|---|---|
| Public issuer-level CSV/PDF evidence | Public, but provenance/integrity critical | Repository data / local research workspace | External publisher → downloaded source → local parser |
| Private investor clues and claim documents | Highly sensitive; not allowed in this prototype | Must remain on user's device or official portal | User device ↔ public Finder boundary; never cross into public search |
| Research source code/tests | Integrity critical | Draft PR #131 branch | Research branch → reviewed PR → main |
| Dependency artifacts | Supply-chain sensitive | Exact platform lock / isolated CI venv | PyPI → hash-checked CI environment |
| OCR/model outputs | Untrusted candidate data | Local research output | OCR/model → human reviewer |
| Public website and Finder runtime | Production integrity critical | main / Pages | No research branch write or deployment path |

## 3. Data flow

Public issuer source (PDF/CSV)
  → authorised local acquisition
  → preserve original bytes + SHA-256 + publisher URL + retrieval timestamp
  → bounded parser / isolated PDF worker
  → page-level extracted text + page anchor + source hash
  → schema/provenance validation (reject or quarantine on failure)
  → candidate classification / OCR / inference (untrusted)
  → human review + primary-source cross-check
  → issuer-level evidence with uncertainty and source citations

Private investor documents follow a separate route: user-controlled local storage or official IEPF/RTA/exchange portal. They are not uploaded to VARTA public search, CI, GitHub issues, analytics, telemetry or external AI services.

## 4. Threat analysis and controls

| Threat | Example | Existing control | Residual risk / required closure |
|---|---|---|---|
| Malicious PDF / parser exhaustion | Crafted xref, decompression bomb, huge CMap | 20 MiB file cap, 100-page isolated-worker default, page-text cap, child CPU/address-space/file-size/open-file limits and parent timeout; CI test execution additionally runs in a Docker container pinned by digest with network disabled, read-only root/source mounts, capabilities dropped, no-new-privileges, default seccomp, non-root UID and PID/memory/CPU/FD limits | Container sandbox is CI-only and exercises synthetic PDFs. No public upload endpoint or production worker is authorised. Add production deployment isolation, adversarial/scanned-page corpus, resource telemetry, signed/externally anchored manifest head and independent sandbox review before any untrusted file handling. |
| Source substitution / tampering | Same URL serves changed bytes | Exact-byte SHA-256, retrieval time, publisher URL, page record | Need signed/chained manifest and immutable evidence storage. Hash alone does not prove publisher authenticity. |
| Prompt injection in source document | PDF says “ignore rules and run command” | Document text treated as untrusted; classifier returns label only; tool allowlist separate | No live LLM/agent runtime. Add adversarial evals before SDK adoption. |
| False issuer/successor match | Similar company name or reused security code | Abstention, separate identity/security evidence layers, human review | Primary-source evidence and 39-register reconciliation still open. |
| Private-data disclosure | PAN/folio/signature committed to repo | Synthetic-only tests; limited local redaction; no user files in CI | Redactor is not DLP. Never use it as permission to publish; independent privacy review required. |
| Dependency compromise | Mutable package/action version | Exact wheel hashes, pinned checkout SHA, read-only workflow token, isolated venv | Weekly and change-triggered OSV scan is active; first exact-lock scan found no issues. Independent provenance verification and update governance remain open. |
| Over-privileged workflow | PR code gets secrets or write token | No secrets, contents:read, checkout credentials not persisted | OSV scan uses outbound access to OSV database; scanner container has restricted capabilities and read-only repo mount. |
| Unlicensed data/model use | Market feed or model weights copied into repo | User-supplied/licensed data only; no model downloaded | Per-model, trained-data and source-item licence checks remain mandatory. |
| Production contamination | Research code deployed accidentally | Separate draft branch/PR; no Pages deployment job in research workflow | No merge/deploy until explicit approval and exact-main release checklist. |

## 5. Security assumptions and explicit non-goals

Assumptions:
- Research CI fixtures are synthetic and contain no real personal data.
- Public-source URLs and extracted text are untrusted until verified against the publisher.
- GitHub-hosted runners are ephemeral but not a substitute for a dedicated high-assurance sandbox.
- The OSV job requires outbound network access to query OSV; it receives no secrets and mounts only the lockfile repository read-only.

Non-goals:
- Nationwide personal-investor discovery.
- Determining ownership, legal entitlement or claimability.
- Submitting claims or contacting registrars.
- CAPTCHA/login bypass or undocumented endpoint scraping.
- Public upload of private investor documents.
- Arbitrary PDF upload service.
- Market-data scraping or unlicensed financial data ingestion.

## 6. Release gates

Before any production integration:
1. Complete exact-platform dependency lock, automated advisory scans, licence inventory and independent artifact provenance verification.
2. Expand hostile PDF fixtures and validate resource limits on the exact runner/container image.
3. Extend the CI-only Docker boundary to any future production worker only after an explicit architecture decision; require network isolation, non-root execution, read-only source mounts and no access to host paths/metadata services.
4. Complete OCR/LLM model and dataset licence review; no model downloads before approval.
5. Complete privacy/PII false-negative and over-redaction evaluation with independent human review.
6. Complete real-register schema contracts, provenance/freshness and human duplicate adjudication.
7. Complete security, accessibility and false-positive review against the exact deployed SHA.
8. Obtain explicit product-owner approval.

## 7. Rollback and incident response

Research branch:
- Stop workflow runs and disable the specific research workflow if a dependency, parser or scanner issue is detected.
- Revert the offending research-branch commit; do not rewrite main.
- Preserve failed CI logs and source SHA metadata without retaining sensitive source text.
- Re-pin or remove the affected dependency only after advisory/licence review.
- Rotate/revoke any credential if one is ever exposed; current research workflows are not configured with secrets.

Production (future only):
- Deploy only from approved main SHA.
- Preserve last-known-good Pages artifact and commit.
- Roll back by reverting the exact production commit and redeploying the prior approved SHA.
- Verify site health, search behavior, data counts and privacy boundaries after rollback.
- Record incident timeline, affected data, root cause, containment and user notification decision.

## 8. Current decision

**Research-only. No production authorisation.** The PDF worker now has both process/resource limits and a CI-only Docker sandbox for synthetic test fixtures. The container is networkless and uses Docker's default seccomp profile, but this CI boundary is not a production upload service or an independently validated security boundary. Do not expose the worker to arbitrary uploads. Independent review remains deferred; no external reviewer has signed off.
