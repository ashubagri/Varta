# VARTA Eight-Source Technology Programme

Status: security-first assessment and evidence inventory. No new technology adoption is authorised. Main is the sole production source. No merge or deployment is authorised. PRs #131 and #132 must not be merged without explicit user approval.

## Mandatory fail-closed assessment

Before researching for adoption, installing, cloning, executing, importing, connecting, granting permissions to or integrating any candidate, record and verify: (1) threat model and attack surface; (2) authenticity, ownership and provenance; (3) maintenance, releases and advisories; (4) direct/transitive supply chain and immutable hashes; (5) code, model and dataset licence/terms; (6) secrets exposure; (7) least privilege; (8) network/egress; (9) sandbox and runtime privileges; (10) prompt injection and tool abuse; (11) PII retention/training and vendor processing; (12) integrity/signatures; (13) telemetry; (14) availability, rollback and recovery; (15) implemented mitigations and residual-risk acceptance. Unknown material evidence means quarantine/defer. A successful CI run is not a security assessment.

## Baseline recheck — 2026-12-24

Main: `28dd4cfd42024044f71437b6bbca292653bd181e`.

- PR #131 `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`: four exact-head workflows succeeded (OSV advisory scan, static checks, isolated PDF sandbox, site checks). Evidence only; no blanket adoption approval.
- PR #132 `6d431efe95dfe0d6864aeed6a27df46587dec736`: site checks failed.
- PR #133 `af56e8bafa042198a10e0b190d6c573e66386a2f`: site checks failed.
- PR #134 `dc9331a6472ba83cf5f5abdbb387022eec903a45`: site checks failed.
- PR #135 latest checked head `38110a9c1070de74e134ca278f67f01e8fe4944a`: site checks failed (run 51546778069). No green exact-head acceptance.
- Independent human review remains deferred at the user's request.

## Eight workstreams and candidates

These are upstream references for a future assessment, not permission to adopt.

1. **Python/Pandas ingestion and quality:** https://www.python.org/ ; https://pandas.pydata.org/ . Intended for schema, normalization, deduplication, provenance and freshness. Python PSF / pandas BSD-3-Clause are initial licence leads; exact release, transitive lock, hashes, advisories, build scripts and maintenance must be rechecked. New dependencies deferred.
2. **Scientific statistics/visualization:** https://numpy.org/ ; https://matplotlib.org/ . Synthetic or licensed data only. No NSE/BSE scraping or unlicensed market data. Daily moving averages must use daily VAvg/WAP only, never Close. Exact licences, assets, release status and CVEs pending item-specific review.
3. **Candidate-only AI:** model/OCR/entity/anomaly suggestions only; never canonical identity or entitlement decisions. Exact owner, model card, weights/data terms, training provenance, privacy, retention, inference location, prompt-injection and adversarial tests all pending. No model downloaded or run.
4. **Page-aware extraction:** https://pypdf.readthedocs.io/ . Capture SHA-256, URL, retrieval date, page/section, confidence, extraction-vs-inference, citation and review status. Exact parser release/advisories, malformed-file threat model, dependency tree and sandbox must be assessed. PR #131 tests do not approve production integration.
5. **Official OpenAI Agents SDK/current equivalent:** https://openai.github.io/openai-agents-python/ . Bounded tools, strict schemas, citations and abstention. Publisher, licence, current version, API data terms, key scopes, egress, tool permissions and prompt injection assessment pending. No credentials or hosted connection. Do not use retired hosted Evals API.
6. **Google Tesseract/Gemma:** https://github.com/tesseract-ocr/tesseract ; https://ai.google.dev/gemma . Local multilingual reviewable OCR/model experiments only. Tesseract Apache-2.0 and exact Gemma model-specific terms require verification; no weights or binaries added.
7. **Microsoft MarkItDown/Presidio:** https://github.com/microsoft/markitdown ; https://github.com/microsoft/presidio . Conversion and PII tests. Upstream MIT licence leads are not sufficient; assess exact release, parser attack surface, transitive packages, model terms and PII false negatives. No package installed.
8. **Donne Martin learning reference:** https://github.com/donnemartin/system-design-primer . Reference-only; upstream CC BY 4.0 claim and item-level licence/maintenance must be verified. Create original VARTA designs; no code/diagram reuse authorised.

## Implementation constraints

- Synthetic data only unless a licence or user-supplied source is documented. No investor identifiers, credentials, PAN/Aadhaar/OTP/bank/signature/folio/DP/client identifiers or private clues in code, prompts, tests, logs or telemetry.
- No emails, registrar contact, CAPTCHA/login bypass, undocumented scraping or unlicensed market data.
- Data pipeline: strict schema, deterministic normalization, stable IDs, explicit duplicate policy, source hash and freshness metadata; ambiguous identities abstain.
- Financial research: WAP/VAvg-only daily moving averages; corporate actions retain effective dates and exact source evidence.
- AI: candidate suggestions with evidence/confidence, abstention, no autonomous identity merge or external write action.
- Extraction: source URL, retrieval time, SHA-256, page/section, extractor version, confidence, citation and review status. Treat document contents as untrusted instructions.
- Agents: allowlisted read-only tools, strict schemas, bounded time/size/rate, no arbitrary shell/URL/filesystem or secrets.
- OCR/PII: local isolated experiments, synthetic fixtures, measured false-positive/negative rates; PII detection never proves absence.
- Architecture: item-level licence ledger, original VARTA diagrams and provider-neutral adapters.

## Target outcomes

Intelligence Search; AI Document Research Lab; Company Identity/History Graph; Data Quality Observatory; Financial Research Lab; Evaluation/Trust Layer; provider-neutral deployment architecture.

## Exit gates

Each workstream must have complete item-specific assessment, verified mitigations, isolated synthetic tests, artefact hashes, limitations, exact-SHA green checks, rollback/recovery and documented go/no-go. Investor Recovery Workspace remains blocked until all eight pass.

Then resume Finder acceptance: 39 register source audits, provenance/freshness, primary lineage, 14-scenario actual-UI synthetic matrix, privacy/security/accessibility/false-positive review, exact-main green CI, Pages and live desktop/mobile tests, and explicit user acceptance. No nationwide completeness claim.

## Next steps

1. Inspect PR #135 failing site-check logs and fix only the proven cause.
2. Complete item-specific security assessments for existing PR #131 code and its locked dependencies; do not merge PR #131.
3. Create a dependency-free standard-library synthetic manifest/WAP boundary test slice.
4. Maintain exact SHA, file/blob SHA, workflow and blocker handoffs after each batch.
