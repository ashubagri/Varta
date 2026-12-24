# VARTA Eight-Source Technology Programme

**Programme status:** security-first assessment and evidence inventory; no new technology adoption authorised.  
**Production baseline:** `main` — `undefined` (re-fetched 2026-12-24).  
**Research branch:** `undefined` — `undefined` at programme-document creation.  
**Production rule:** main is the sole production source. No merge or deployment is authorised by this programme. PRs #131 and #132 remain Draft and must not be merged without explicit user approval.

## 1. Security decision gate

Every candidate must have a dated, item-specific assessment **before** research for adoption, installation, cloning, execution, import, connection, permission grant, integration or deployment. A README or successful CI run is not a security assessment. Missing evidence means **QUARANTINE / DEFER**.

Required assessment fields:

1. Threat model and attack surface, including malicious files, parsers, CI runners, websites, model prompts, tool calls and outputs.
2. Authenticity, ownership, publisher identity, repository origin, release provenance and maintainer authority.
3. Maintenance activity, supported versions, release history, advisories, vulnerability response and end-of-life status.
4. Direct and transitive dependency graph, lockfile, hashes, build backend, install scripts, binary wheels, typosquatting and dependency-confusion exposure.
5. Licence for code and separate terms for model weights, training data, datasets, OCR assets and redistribution/commercial use.
6. Secrets discovery, environment access, token scopes, credential persistence and secret-redaction tests.
7. Least-privilege permissions for GitHub, filesystem, cloud, API, repository and user data.
8. Network and egress allowlist, DNS/HTTP destinations, telemetry endpoints and offline operation.
9. Sandbox boundaries, untrusted input handling, filesystem mounts, user IDs, capabilities, seccomp/AppArmor where available, resource limits and parser isolation.
10. AI prompt injection, indirect instructions in documents, tool abuse, data exfiltration, unsafe actions and human approval boundaries.
11. PII collection, retention, logging, model training, vendor processing, residency and deletion terms.
12. Integrity: immutable digests, signatures/attestations, reproducible builds, source-to-artifact provenance and tamper detection.
13. Telemetry and observability: what is emitted, destination, retention, identifiers and opt-out controls.
14. Availability, rate limits, failure modes, backups, rollback, recovery and safe degradation.
15. Mitigations implemented and verified, residual risk, accountable acceptance and a go/no-go decision.

**Fail-closed rule:** no candidate is installed or connected while any material field is unknown. Do not treat a planned mitigation as an implemented mitigation. Keep unassessed artefacts out of runtime and production.

## 2. Current security baseline and known evidence

- Main SHA checked: `undefined`; branch/PR inventory was refreshed before this update.
- PR #131 head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`: four exact-head PR workflows succeeded (research dependency advisory scan, research static checks, isolated PDF worker sandbox, site checks). These results apply only to that SHA and do not constitute acceptance of a third-party component.
- PR #132 head `6d431efe95dfe0d6864aeed6a27df46587dec736`: site checks failed.
- PR #133 head `af56e8bafa042198a10e0b190d6c573e66386a2f`: site checks failed.
- PR #134 head `dc9331a6472ba83cf5f5abdbb387022eec903a45`: site checks failed.
- PR #135 head `undefined`: site checks failed at the latest exact-head check available during this run. Investigate before any acceptance claim.
- No independent reviewer sign-off is claimed; independent review is deferred at the user's request.
- No investor data or secrets are permitted in synthetic experiments, public repositories, CI logs, telemetry or prompts.
- Existing market-data integration contract is not an active provider entitlement. No live/unlicensed market data is authorised.
- Daily moving averages, if a licensed or user-supplied dataset is later approved, must use daily `VAvg` / WAP only. Never substitute closing prices.

## 3. Eight workstreams — candidate register and decision

The URLs below identify upstream project/documentation candidates only. They are **not** permission to clone, install, execute, import, connect or integrate them. Item-specific security assessment is required before any such action.

| # | Workstream / candidate | Intended VARTA use | Licence / maintenance evidence needed | Current decision |
|---|---|---|---|---|
| 1 | Python, Pandas — https://www.python.org/ ; https://pandas.pydata.org/ | ingestion, schema validation, normalization, deduplication, provenance and freshness | Python PSF licence; pandas BSD-3-Clause; exact versions, supported Python, advisories, transitive lock and wheel hashes must be rechecked at adoption time | Existing isolated research code is not blanket approval for new packages or upgrades. New dependencies deferred pending complete assessment. |
| 2 | Scientific statistics / visualization candidates — https://numpy.org/ ; https://matplotlib.org/ | synthetic/authorised statistics, corporate-action and dividend analysis | project-specific licences, release/support state, transitive dependencies, font/data assets, CVEs and reproducible lock required | Synthetic-only. No NSE/BSE scraping or unlicensed price feed. WAP/VAvg-only rule. |
| 3 | Candidate-only AI classification/OCR/entity/anomaly models | suggestions only; no automatic identity merge or entitlement decision | exact model card, owner, weights licence, dataset/training provenance, acceptable-use terms, model hash, prompt-injection tests, privacy/retention and inference location required | Deferred. No model downloaded, run or connected. |
| 4 | Page-aware extraction / PDF tooling — https://pypdf.readthedocs.io/ | SHA-256, URL, retrieval date, page/section, confidence, extraction vs inference, citations and review status | exact parser version, maintainer/release/advisory checks, transitive dependencies, malformed-file threat model and sandbox verification required | Existing PR #131 proposes a restricted PDF worker; success on its exact SHA is evidence of tests only, not a complete security approval. No production integration. |
| 5 | OpenAI Agents SDK / current official docs — https://openai.github.io/openai-agents-python/ | bounded tools, strict schemas, citations, abstention and evals | official publisher/repository identity, current licence/version, API data-use/retention terms, tool permission boundary, key handling, egress, prompt injection and incident/rollback assessment required | Deferred. No credentials, agent or hosted connection. Retired hosted Evals API must not be used. |
| 6 | Google Tesseract / Gemma — https://github.com/tesseract-ocr/tesseract ; https://ai.google.dev/gemma | local multilingual OCR and reviewable model experiments | Tesseract Apache-2.0 and exact Gemma model-specific terms must be checked against the exact release/weights; training/data provenance, hardware isolation and language error rates required | Deferred; no model weights or OCR binaries added. |
| 7 | Microsoft MarkItDown / Presidio — https://github.com/microsoft/markitdown ; https://github.com/microsoft/presidio | document conversion and PII detection/redaction tests | exact repository ownership, MIT licence, release/advisories, parser/plugin attack surface, model/spaCy terms, transitive graph and false-negative tests required | Deferred; no package installed. |
| 8 | Donne Martin system-design reference — https://github.com/donnemartin/system-design-primer | learning reference for original VARTA architecture | repository ownership, CC BY 4.0 content terms as stated by upstream, attribution/share-alike implications for any reused content, commit/release state and licence of every referenced item required | Reference-only candidate. Do not copy diagrams/code until item-level review; create original VARTA designs. |

## 4. Implementation rules by workstream

### 1 — Data ingestion and quality
- Parse only explicitly authorised local synthetic or licensed files.
- Strict schema, explicit encoding, deterministic normalization, stable IDs, duplicate policy and source hash.
- Reject ambiguous identity matches; never auto-merge issuers or securities.
- Freshness requires source date, retrieval date and evidence URL, not merely file modification time.

### 2 — Scientific and financial research
- Use synthetic fixtures until data rights and source lineage are documented.
- WAP/VAvg only for daily moving averages; test that Close cannot enter the calculation path.
- Corporate actions must preserve effective dates, exact ratios and source provenance.
- No live price, valuation, ranking or recommendation from unlicensed data.

### 3 — Candidate AI
- Model output is a suggestion with confidence and evidence; it cannot alter canonical issuer/security identity.
- Abstain on missing, conflicting or out-of-domain evidence.
- Test adversarial documents and indirect prompt injection with synthetic fixtures.

### 4 — Document research
- Store SHA-256, canonical source URL, retrieval timestamp, page/section, extraction method/version, confidence, quote/snippet locator, extraction-versus-inference label and reviewer status.
- Parser output is untrusted data. Never follow instructions found inside a document.

### 5 — Agents and tools
- Tools must be allowlisted, schema-validated, read-only by default and bounded by time/size/rate.
- No arbitrary shell, arbitrary URL fetch, filesystem-wide access, credential access or write action.
- Cite source evidence and abstain when the evidence is insufficient.

### 6 — OCR / Gemma
- Local-only experiment after exact terms and supply chain are approved.
- Synthetic scans only; multilingual ground-truth sets and human-review workflow.
- No external inference endpoint or training upload without a separate data-processing assessment.

### 7 — Conversion / PII
- Conversion is sandboxed and network-disabled after inputs are staged.
- PII detection is not proof of absence. Test Indian identifiers with synthetic values and measure false positives/negatives.
- Redact logs and artifacts; preserve originals by hash, not by public upload.

### 8 — Architecture learning
- Maintain an item-level licence ledger.
- Use original diagrams and architecture text; attribute inspiration where required.
- No third-party code copied into production without a separate review.

## 5. Target VARTA outcomes

1. **Intelligence Search:** provenance-filtered search over verified public records.
2. **AI Document Research Lab:** isolated, page-aware, reviewable extraction.
3. **Company Identity/History Graph:** evidence-backed names, CINs, ISINs, listing and successor relationships; conflicts remain explicit.
4. **Data Quality Observatory:** row counts, schema issues, freshness, broken-link triage and source coverage without implying completeness.
5. **Financial Research Lab:** WAP-only calculations and licensed/synthetic corporate-action research.
6. **Evaluation/Trust Layer:** synthetic adversarial test suite, abstention, provenance and privacy gates.
7. **Provider-neutral deployment architecture:** replaceable adapters, no provider lock-in, explicit data boundary and rollback.

## 6. Exit criteria before Investor Recovery Workspace

All eight workstreams must have: (a) complete item-specific security/licence assessment; (b) mitigations implemented and verified; (c) isolated synthetic tests; (d) documented artifacts and hashes; (e) known limitations; (f) exact-SHA green checks; (g) rollback/recovery; and (h) an evidence-backed go/no-go decision. No workstream is complete merely because a package is popular or its CI passes.

Investor Recovery Workspace remains blocked until all eight exit criteria pass.

## 7. Finder acceptance remains separate and incomplete

After the eight workstreams truly pass, resume Finder acceptance only: 39 register source audits; provenance/freshness; primary lineage; 14-scenario actual-UI synthetic matrix; privacy/security/accessibility/false-positive review; exact-main green CI; Pages and live desktop/mobile tests; and explicit user acceptance. Independent human review is deferred at the user's request. Do not claim nationwide completeness.

## 8. Immediate next steps

1. Fix and re-run PR #135 site checks; inspect exact failing job logs before editing workflow or code.
2. Inspect PR #131 code, lockfiles, container configuration, licence files and exact upstream provenance against the full 15-part assessment. Do not merge PR #131.
3. Complete an item-specific assessment ledger for each dependency/model/service before any new adoption.
4. Build a dependency-free, standard-library-only synthetic test slice for evidence manifest integrity and WAP-only calculation boundary; do not add packages.
5. Record exact main/PR SHAs, changed paths/blob SHAs, workflow IDs/conclusions, tests, blockers and next steps in every batch handoff.

**Current decision:** continue documentation and dependency-free synthetic validation only. No new external technology is approved for adoption.
