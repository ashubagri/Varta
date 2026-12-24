# VARTA Eight-Source Technology Programme

**Programme status:** security-first assessment and evidence inventory; no new technology adoption authorised.  
**Production baseline:** `main` — `69cff183e8f3f744c57cd1fd329d9d521db09d03` (re-fetched 2026-12-24 16:08 IST).  
**Research branch:** run-3 handoff branch `research/eight-source-handoff-2026-12-24-run3`, created from the exact main SHA above.  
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

- Main SHA checked: `69cff183e8f3f744c57cd1fd329d9d521db09d03`; latest commit remains the programme-document write from 2026-12-24 08:35:11Z. The programme file is still present on main; PR #136 proposes its removal but has a failed exact-head site check.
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


## 9. Run 3 checkpoint — 2026-12-24 16:08 IST

### Exact repository and PR state

- Main: `69cff183e8f3f744c57cd1fd329d9d521db09d03`; the programme document blob on main is `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`.
- PR #131: head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`, base `28dd4cfd42024044f71437b6bbca292653bd181e`, Draft/open. Four exact-head workflows (advisory, static, PDF worker, site checks) succeeded. This does not close its documented security, provenance, privacy or independent-review gaps. No merge.
- PR #132: head `6d431efe95dfe0d6864aeed6a27df46587dec736`, Draft/open; exact-head site check failed. No merge.
- PR #136: head `e3020b7e47cc7c8a8822083a4549c1615ef76339`, Draft/open; exact-head site check failed. The accidental main write is not yet corrected.
- PR #141: head `0eefe17bedc7ea0808863e211ade6f1627f5ca0a`, open and non-draft; exact-head site check run `51553232689` succeeded. This validates its test-baseline repair only; it is not a Finder acceptance or approval to merge.
- PR #142: head `51b1eb3c510deb79bf0c1a1dcfcee70943951f81`, Draft/open; exact-head site check run `51552160314` failed.
- PR #135 head `2f33e25717e5e0cedfa6ecca9eb69ea2d754b248`; no exact-head PR workflow run was returned in this lookup.
- All listed PRs are based on older main where indicated; do not assume branch freshness. PR #131 and #132 remain explicitly protected from merge without user approval.

### Run 3 security and public-source observations

A public search surfaced a separate multilingual news headline-generation dataset also named “Varta”, associated with the rahular/varta project and a Varta-T5 model. It is unrelated by name to this shareholder-research repository. The dataset card describes 41.8 million articles in 14 Indic languages plus English and states CC-BY 4.0; the model card separately states Apache-2.0 for Varta-BERT. These are metadata claims, not a complete data-rights or model-safety assessment. Publisher/source permissions, dataset provenance, redistribution scope, model-weight terms, training-data rights, maintenance/advisories, PII exposure, bias, supply chain, inference retention and operational controls are not fully verified. **Decision: quarantine/defer; no download, clone, import, inference, training or integration.** The similarly named project must not be confused with VARTA.

### Measurable run outcome

- Exact-head PR #141 site checks are now green, resolving the earlier test-baseline blocker on that branch.
- Main site checks remain failed at the previously recorded run `51546818473`; no new successful main site-check run was returned for the exact main SHA in this lookup.
- PR #136 correction and PR #142 issuer-year reconciliation remain blocked by failed site checks.
- No dependency, model, API, dataset, service or deployment component was adopted or installed.
- No production write, merge, deployment, investor-data processing or external registrar contact occurred.
- No workstream exit criterion is certified complete. Investor Recovery Workspace remains blocked; Finder acceptance remains separate.

### Next steps

1. Inspect the exact failing job logs for PR #136 and #142 and the main site-check baseline before changing any assertions or evidence.
2. Reconcile PR #141's green exact-head checks with current main only through an isolated, reviewed PR; do not merge automatically.
3. Complete PR #131's item-specific supply-chain, licence, provenance, container and privacy assessment; keep it unmerged.
4. Resolve the accidental programme-document main write through a correction that itself passes exact-head CI.
5. Continue only dependency-free synthetic tests and documentation until each candidate's complete security assessment and mitigation verification pass.


## 10. Run 4 checkpoint — 2026-12-24 17:08 IST

### Fresh repository state

- Repository is public, owned by `ashubagri`, default branch `main`; no repository-level licence is declared.
- Main re-fetched: `69cff183e8f3f744c57cd1fd329d9d521db09d03`. Main reference still points to this SHA; no production write was made in this run.
- Programme document on main: blob `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`.
- PR #143 remains open/Draft, based on the exact main SHA above. Before this run its head was `0543eb3e42ba47aa3f687d1225b1aaf3da1ec870`; programme document blob at that head was `f7c6275c6d00caba46978faedb0b23c89b350749`.
- PR inventory was re-fetched: #131, #132, #135, #136, #141, #142 and #143 remain open; none is merged. PR #131 and #132 remain explicitly protected from merge without user approval.

### Exact-head CI result for PR #143

- Workflow: VARTA site checks, run `51567567113`, exact head `0543eb3e42ba47aa3f687d1225b1aaf3da1ec870`.
- Job `159377931153`, “Validate HTML, links and mobile rendering”, failed at “Compile Python maintenance tools”; later validation steps were skipped.
- The test log reports 9 failures among 179 tests. Key failures:
  - security-history expected 120 but actual 139;
  - successor-event expected 12 but actual 14;
  - audited aggregate expected 2,838 but actual 2,706;
  - a VFS-0038 historical parliamentary crosswalk assertion;
  - a security-history row SEC-0130 lacks a VARTA ID;
  - VFS-0009 notice-only provenance assertion;
  - additional crosswalk/evidence assertions.
- The job log also includes a Node.js 20 deprecation warning for actions/checkout@v4 and actions/setup-python@v5. This is a maintenance warning, not established as the cause of the test failures.
- Decision: do not alter expected counts or weaken provenance/identity assertions to make CI green. Reconcile each discrepancy to source evidence first. PR #143 remains Draft and unapproved.

### Safe-work decision

- This run was limited to read-only repository inspection, exact-SHA workflow/log retrieval and this documentation handoff on the isolated PR branch.
- No new dependency, model, dataset, API, service or workflow was installed, imported, executed locally or integrated.
- No investor data, credentials or private identifiers were processed.
- No PR merged; no production deployment; no main-branch edit.
- No new workstream is certified complete. No production implementation slice was safe while the candidate PR's base suite is failing and the proposed documentation branch itself is not green.

### Next steps

1. Triage the 9 failures individually using primary-source evidence; preserve conflicts and unknown identities rather than inventing mappings.
2. Re-run the full suite on an isolated branch only after evidence-backed corrections; retain exact-head workflow records.
3. Continue PR #131's separate security assessment; its previous green checks do not grant adoption approval.
4. Resolve the accidental programme-file main write only through a correction PR that passes the full exact-head suite.
5. Keep PR #131/#132 merge protection, no-production-deployment rule, eight-workstream gate and Finder acceptance gates unchanged.


## 11. Run 5 checkpoint — 2026-12-24 18:08 IST

### Fresh repository state and exact refs
- Repository metadata re-fetched: public repository `ashubagri/Varta`, default branch `main`, no repository licence declared, Pages enabled.
- Main re-fetched and unchanged: `69cff183e8f3f744c57cd1fd329d9d521db09d03`; parent `28dd4cfd42024044f71437b6bbca292653bd181e`; tree `0c3be1d9d4988899ce1dd69bd00253034dd2ae5e`. Main branch is not protected and has no required status checks according to the branch endpoint. Commit is unsigned.
- Main programme file blob remains `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`.
- PR #143 is open/Draft, base SHA `69cff183e8f3f744c57cd1fd329d9d521db09d03`, head SHA `dfc2089d2ba684a7416f68ad76affb15971a630a`, branch `research/eight-source-handoff-2026-12-24-run3`, document blob `612d1eab2bd08f51436c26585b06ad86821396e9`.
- Open PR inventory refreshed: #143, #142, #141, #140, #139, #138, #137, #136, #135, #134, #133, #132, #131, #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40. PR #131/#132 remain protected from merge without explicit user approval. No PR merged in this run.
- PR #143 exact-head checks for `dfc2089d2ba684a7416f68ad76affb15971a630a`: CodeQL success; JavaScript/TypeScript, Actions and Python analyses success; repository mirror job success; VARTA site validation failed. Workflow run `51577187993`, failing job `159410005801`.
- Exact failing job log confirms 9 failures among 179 tests: security-history count 139 vs old expected 120; successor-event count 14 vs old expected 12; aggregate row count 2,706 vs expected 2,838; VFS-0038 crosswalk assertion; SEC-0130 has no VARTA ID; VFS-0013 notice-only row absent; and additional evidence assertions. These are unresolved data/test-contract discrepancies, not permission to loosen assertions.
- Exact main check-run lookup shows site validation still failed at run `51546818473`. It also shows an existing successful `deploy` job in run `51546816060` on the same main SHA. That deployment predates this run; this automation did not trigger or perform a production deployment. Record this as an existing repository workflow behavior to disable/guard before any future production change, subject to a separate workflow security review.

### Public-source lookup and name-collision decision
- Current public search on 2026-12-24 returned unrelated uses of “VARTA”, including Gram Disha Trust's agricultural VARTA-IoT/AI material and other similarly named Indic-language datasets/apps. These are not the user's shareholder-research VARTA and must not be treated as endorsed upstream dependencies.
- The agriculture project descriptions disclose MQTT/Firebase data flows and a Gemma-based advisory model. They provide architecture context only; no repository, model, service, dataset, API or workflow was cloned, downloaded, executed, connected or adopted.
- The public material does not establish a complete item-specific licence, data rights, supply-chain, security, PII, telemetry, retention, model training, incident-response or rollback assessment. Decision: quarantine/defer all such same-name candidates. Do not infer licence from descriptive web pages.
- The connected GitHub read-only retrieval was used for this repository's current state. No write permissions were expanded.

### Security and operational observations
- The default branch endpoint reports `protected=false`, no required status checks, and the latest main commit is unsigned. This is a material governance weakness: branch protection, required CI, signed commits/tags and least-privilege workflow permissions should be designed and assessed before enabling production changes. No settings were changed.
- The repository has no declared top-level licence. Third-party code/model/data adoption remains blocked until exact component and transitive terms are documented.
- The existing main workflow history contains a successful deploy job. No new deployment was started by this run; future deployment workflow changes require explicit security review and user authorization.
- PR #143's new exact-head site check failed; no implementation slice could be truthfully certified tested. Documentation evidence was refreshed only. No packages, models, datasets or APIs were installed/imported/executed; no investor data or credentials processed.

### Next steps
1. Investigate and correct the 9 evidence/test discrepancies from primary source records, preserving unknown identity and conflicting evidence; do not simply update expected counts.
2. Review the existing deployment workflow and branch protection as security design items; do not alter or run deployment without authorization.
3. Continue PR #131's component-by-component supply-chain, licence, provenance, container, network, secrets and privacy assessment. Its prior green checks are not adoption approval.
4. Resolve the accidental programme-document write on main through a correction PR that passes the exact-head full suite.
5. Keep PR #131/#132 unmerged absent explicit approval; keep Investor Recovery Workspace blocked and Finder acceptance gates unchanged.


## 12. Run 6 checkpoint — 2026-12-24 19:01 IST

### Fresh repository and PR verification
- Re-fetched repository metadata: public `ashubagri/Varta`, default branch `main`; repository owner `ashubagri`; no top-level licence surfaced in repository metadata.
- Main remains `69cff183e8f3f744c57cd1fd329d9d521db09d03`. Main programme-document blob remains `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`; the accidental write is still present and not corrected.
- PR #143 remains open/Draft, base main SHA `69cff183e8f3f744c57cd1fd329d9d521db09d03`, head `1124fa25cb0c3d9d6aafc40462557785ebb5d23d`, branch `research/eight-source-handoff-2026-12-24-run3`; document blob at that head `75ab3ae27b7ff53a6946dbc309a2316011436ac9` before this checkpoint.
- PR #131 remains open/Draft, head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`; PR #132 remains open/Draft, head `6d431efe95dfe0d6864aeed6a27df46587dec736`. Neither is merged. Their exact-head site checks respectively passed (run `51537248130`) and failed (run `51381148435`). No merge approval is inferred.
- PR #136 remains open/Draft at `e3020b7e47cc7c8a8822083a4549c1615ef76339`; PR #141 remains open/non-draft at `0eefe17bedc7ea0808863e211ade6f1627f5ca0a`. No PR was merged in this run.

### Exact-SHA workflow evidence
- PR #143 exact head `1124fa25cb0c3d9d6aafc40462557785ebb5d23d`: VARTA site checks run `51586751715`, job `159441945617`, failed. The compile step ran the 179-test Python suite; 9 failures remain: event count 14 vs 12; security-history count 139 vs 120; aggregate rows 2,706 vs 2,838; VFS-0038 crosswalk assertion; SEC-0130 missing VARTA ID; VFS-0009 notice-only provenance; and further source/register assertions. OGD preflight succeeded. Do not edit expected values without source reconciliation.
- The same failure log confirms the site workflow checks out the PR merge ref `99bcb26fa3ec67af28d91d19c782f107569ab71f` (merge of PR head into main) and runs Python 3.12. The job's checkout uses `persist-credentials: true`; GITHUB_TOKEN permissions displayed in the log are Contents: read and Metadata: read. This is a workflow observation only, not a full workflow security approval.
- Exact main SHA `69cff183e8f3f744c57cd1fd329d9d521db09d03` has a successful Individual Wealth Finder live-browser acceptance workflow run `51546818550`, job `159308914987`. Its log confirms Pages deployment for that exact SHA (deploy job in run `51546816060`) and a pass for Forgotten Shareholders → Finder click-through, 390px mobile and 1366px desktop layouts, official links, Hindi/Marwari, synthetic clue privacy, no URL/storage/cookie/network leakage, and clear/reset.
- This successful live-browser job does **not** make the main site-check workflow green: main site checks remain failed at run `51546818473`. Treat the live-browser result as one acceptance component only; it does not close the 39-register source audits, all provenance/lineage gates or the complete 14-scenario matrix.
- A separate Node.js 20 deprecation warning remains in the site workflow actions; it is a maintenance issue, not shown as the cause of the nine Python test failures.

### Safe-work decision
- Read-only GitHub verification and workflow-log review completed. No repository source code, workflow, dependency, model, dataset or service was installed, cloned, executed locally, imported or connected.
- No production deployment was triggered. The Pages deployment referenced above predates this run and was only verified from the exact-SHA live acceptance log.
- No investor data or credentials processed; no claims, emails or registrar contact; no main write; no merge.
- No new implementation slice is certified: the exact-head programme PR suite remains failing. Documentation handoff only.
- All eight workstreams remain open; Investor Recovery Workspace remains blocked. Finder acceptance remains incomplete despite the one successful live-browser run.

### Next steps
1. Reconcile each of the nine failing evidence assertions against the actual source records and provenance; preserve unresolved identities and conflicts.
2. Review workflow token persistence and action pinning in a dedicated threat assessment before modifying workflows; do not change deployment behavior without authorization.
3. Complete the component-by-component PR #131 security review across dependency graph, licence, container, network, secrets, parser, prompt injection and privacy/retention.
4. Correct the accidental main documentation write only through a separately reviewed correction that passes exact-head site checks.
5. Keep PR #131/#132 unmerged without explicit user approval, and retain the eight-workstream and Finder acceptance gates.


## 13. Run 7 checkpoint — 2026-12-24 20:01 IST

### Fresh repository state and exact-head workflow recheck
- Re-fetched repository metadata, main branch, recent commits, open PR inventory, main programme file, PR #143, and the current main site-check workflow.
- Main remains `69cff183e8f3f744c57cd1fd329d9d521db09d03`; latest main commit is still unsigned. Main programme file blob remains `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`. The accidental programme-document write is still present on main; no correction merged.
- PR #143 remains open/Draft, based on main SHA `69cff183e8f3f744c57cd1fd329d9d521db09d03`, head `6b809fbc561f3ed8b6fdb6c449aeca55805394c8`, branch `research/eight-source-handoff-2026-12-24-run3`. The programme file blob at that head is `0707ef7a04f4917b034f0a186e76ba5abd100498` before this checkpoint.
- Refreshed open PR inventory: #143, #142, #141, #140, #139, #138, #137, #136, #135, #134, #133, #132, #131, #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40. None of #131 or #132 is merged. PR #131 head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`, PR #132 head `6d431efe95dfe0d6864aeed6a27df46587dec736`.
- Exact-head workflow recheck: PR #131 runs `51537247975` advisory scan success, `51537248009` static checks success, `51537248173` PDF sandbox success, and `51537248130` site checks success. These are evidence for that SHA only, not full adoption approval. PR #132 site checks run `51381148435` failed. PR #141 site checks run `51553232689` succeeded. PR #143 site checks run `51595562635` failed. Main exact-SHA push workflow history includes the successful live acceptance run `51546818550`, failed site checks `51546818473`, and mirror success `51567546105`; the successful live-browser result does not close overall Finder acceptance.
- Current main `.github/workflows/site-checks.yml` blob is `fc492886bbbe0f4950157436d2971a43e4d77f71`. It declares read-only contents permission, but uses floating major tags `actions/checkout@v4` and `actions/setup-python@v5`; it installs Playwright and Chromium during the job. This is a supply-chain and network/egress assessment item. No workflow change or deployment was made. The PR #131 research workflows use pinned action SHAs and a restricted PDF worker, but their exact third-party image/action provenance and all data/licence terms remain subject to review.

### Current public lookup and name-collision alert
- Public search on 2026-12-24 returned several unrelated projects using the names “VARTA”, “VAARTA” or “Varta”: an Android digital-arrest scam safety assistant, a Decky plugin whose listing says its backend runs as root, and the Indic-language Varta news dataset/model family. These are not the shareholder-research VARTA repository.
- The Android project describes optional remote Gemini processing, on-device scoring, microphone capture, encrypted local storage and government-portal guidance. Its public README states MIT; this is only a project-level claim and does not establish the licence or rights for every model, service, dataset or transitive component. The Decky listing's root execution is an immediate privilege concern. The Indic dataset card states CC-BY 4.0 and describes publisher-originated news content; this does not by itself settle publisher permissions or suitability for VARTA.
- Security disposition for all same-name candidates: **quarantined / not adopted**. No cloning, download, installation, import, model inference, dataset processing, API connection, permissions grant or integration occurred. The public lookup was for collision awareness, not a technology endorsement.

### Safe-work decision and blockers
- No new implementation slice was safe to certify: the exact-head PR #143 site suite remains failed and no independent, passing baseline for a new code slice was established. This run made a documentation-only handoff update on the isolated PR #143 branch.
- No investor data, credentials or private identifiers processed; no claims, emails, registrar contact, CAPTCHA/login bypass or undocumented scraping; no main write, PR merge or production deployment.
- All eight workstreams remain open. Investor Recovery Workspace remains blocked. Finder acceptance remains incomplete: 39-register audits, provenance/freshness, primary lineage, complete 14-scenario actual-UI synthetic matrix, privacy/security/accessibility/false-positive review, exact-main green CI, Pages/live desktop/mobile validation and explicit user acceptance remain required. No nationwide completeness claim.

### Next steps
1. Reconcile the PR #143/main Python evidence failures against primary source records; preserve unknown identities and provenance conflicts.
2. Complete PR #131's full component-level threat model, upstream authenticity, transitive dependency/licence, image/action provenance, network, secrets, sandbox, AI abuse, PII retention, telemetry and rollback assessment. Prior green CI does not authorize adoption.
3. Assess and harden the current main workflow's floating action references and runtime dependency installation only in an isolated reviewed change; do not alter deployment or production settings in this run.
4. Resolve the accidental main documentation write through a correction PR that passes exact-head full CI.
5. Keep PR #131/#132 unmerged without explicit user approval and preserve all eight-workstream/Finder gates.


## Run 8 — 2026-12-24 21:01 IST: refreshed GitHub and public-source checkpoint

### Exact repository state
- Repository: `ashubagri/Varta`; default branch `main`; public repository.
- Main ref re-fetched from Git data: `69cff183e8f3f744c57cd1fd329d9d521db09d03`.
- Main programme-document blob: `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`.
- PR #143 head re-fetched: `10518a9536c02f3b983528611833cb696ccf637e`; its programme-document blob is `30ccebd1aabf4a06e912db24b943cbfda5f6c8f2`.
- The accidental document write remains on main; correction PR #136 is open and unmerged at `e3020b7e47cc7c8a8822083a4549c1615ef76339`.
- No main write, merge, permission change, package installation, model execution, service connection or deployment was made in this run.

### Current exact-head PR/workflow evidence
- PR #143: `10518a9536c02f3b983528611833cb696ccf637e`; site-check run `51605317392` failed. Job `159503866577` reports nine test failures. Explicit failures in the retrieved log include the stale expectations for company-name-successor-events.csv (14 actual vs 12 expected), issuer-security-history.csv (139 vs 120), aggregate rows (2,706 vs 2,838), and the VFS-0009 notice-only provenance assertion. The job reports 179 tests run. Node.js 20 deprecation warnings remain for checkout@v4 and setup-python@v5.
- PR #136: exact head `e3020b7e47cc7c8a8822083a4549c1615ef76339`; site-check run `51547000438` failed.
- PR #141: exact head `0eefe17bedc7ea0808863e211ade6f1627f5ca0a`; site-check run `51553232689` succeeded. This is an isolated PR result, not a merge or overall Finder acceptance.
- PR #142: exact head `51b1eb3c510deb79bf0c1a1dcfcee70943951f81`; site-check run `51552160314` failed.
- PR #131: exact head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`; its four recorded runs succeeded: advisory scan `51537247975`, static checks `51537248009`, PDF worker `51537248173`, site checks `51537248130`. Its base SHA is stale (`28dd4cfd42024044f71437b6bbca292653bd181e`), and the PR remains draft/unmerged. Passing checks do not close its remaining licence, provenance, external sandbox, model, privacy, telemetry and rollback assessments.
- PR #132: exact head `6d431efe95dfe0d6864aeed6a27df46587dec736`; site-check run `51381148435` failed. Its base SHA is also stale (`28dd4cfd42024044f71437b6bbca292653bd181e`).
- Main push workflow history was re-fetched. The latest mirror run `51567546105` succeeded. The main site-check run `51546818473` failed; the separate Individual Wealth Finder live-acceptance run `51546818550` succeeded. A single successful browser run does not satisfy the complete acceptance matrix.

### Public lookup — name collision, not adoption
- Search performed on 2026-12-24 for VARTA GitHub/repository identity.
- Gram Disha's VARTA is an agricultural IoT/AI programme (Vital Agroecological Resource Tracking Analytics), unrelated to this shareholder-research repository: https://gramdisha.org/iot-agritech-smallholders/ and https://gramdisha.org/slm-iot-integration-for-natural-farming/.
- The separate `rahular/varta` project is the Vārta Indic-language headline-generation dataset/research repository; its upstream repository states Apache-2.0 for the code, while its Hugging Face dataset card states `cc` and describes 41.8 million DailyHunt-derived news articles. These statements do not establish publisher permissions or a complete rights chain for all content: https://github.com/rahular/varta and https://huggingface.co/datasets/rahular/varta.
- The separate Varta-T5 model page describes a model trained on that corpus: https://huggingface.co/rahular/varta-t5.
- The unrelated Android offline voice-mesh project is https://github.com/s4sahiko/Varta.
- Disposition: all unrelated same-name projects/datasets/models remain quarantined and not adopted. No cloning, downloading, importing, inference, API connection, permission grant or integration occurred.

### Security and implementation decision
- No dependency/model/service passed the full 15-part assessment in this run. No new technology was adopted.
- No code implementation slice was certified safe: the current PR #143 site suite is failing and the test baseline/source assertions require reconciliation before a new code change can be reliably validated. This run therefore made a documentation-only evidence checkpoint; it does not claim that the eight workstreams are complete or that a code implementation was tested.
- The PR #131 code/lock/container work remains isolated. Its green workflows are bounded test evidence only; the PR's stale base and unresolved adoption gates prevent approval.
- PR #131 and #132 remain unmerged without explicit user approval. No production deployment.
- Investor Recovery Workspace remains blocked. Finder acceptance remains incomplete; retain all 39-register source audits, provenance/freshness, primary lineage, 14-scenario actual-UI synthetic matrix, privacy/security/accessibility/false-positive review, exact-main green CI, Pages/live desktop/mobile testing and explicit user acceptance gates. No nationwide completeness claim.

### Next steps
1. Reconcile the PR #143 test assertions with source-backed register rows; do not alter expected counts without row-level primary evidence.
2. Reconcile PR #136's correction and obtain exact-head green CI before any merge consideration.
3. Rebase/reconcile PR #131 and #132 only through isolated review; never merge either without explicit user approval.
4. Complete the full item-specific security, licence and provenance assessment before any adoption; keep candidate same-name projects quarantined.
5. Only then create a small dependency-free synthetic implementation slice with reproducible tests, and record its exact base/head/blob/workflow identifiers.


## 13. Run 9 checkpoint — 2026-12-24 22:07 IST

### Fresh GitHub state
- Repository metadata re-fetched: public `ashubagri/Varta`, default branch `main`; connected GitHub access is administrative, so no repository settings were changed.
- Main re-fetched: `69cff183e8f3f744c57cd1fd329d9d521db09d03`. The latest commit search still returns this SHA (2026-12-24 08:35:11Z). Combined commit status returned no status entries; push-triggered runs include a successful repository mirror and the earlier successful live Finder acceptance run, but the latest recorded main site-check run `51546818473` failed. No new main write was made.
- Programme file on main remains blob `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`.
- PR #143 branch `research/eight-source-handoff-2026-12-24-run3` re-fetched; document blob before this checkpoint: `906ff7a5e5b41bc281870eb7da6b518cae31d9e5`.
- PR #143 head `34a8bb525b2ff40febd6cf2ad9c9c7eed5b25e57`, base main `69cff183e8f3f744c57cd1fd329d9d521db09d03`, open/Draft/not merged.
- PR #131 head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`, base `28dd4cfd42024044f71437b6bbca292653bd181e`, open/Draft; four exact-head workflows passed, but its base is stale and complete security/licence approval remains outstanding.
- PR #132 head `6d431efe95dfe0d6864aeed6a27df46587dec736`, base `28dd4cfd42024044f71437b6bbca292653bd181e`, open/Draft; exact-head site checks failed.
- PR #136 head `e3020b7e47cc7c8a8822083a4549c1615ef76339`, exact-head site check failed; accidental programme-file write remains on main.
- PR #141 head `0eefe17bedc7ea0808863e211ade6f1627f5ca0a`, base current main, open/non-Draft; exact-head site checks passed (run `51553232689`). This validates that branch's test repair, not Finder acceptance or merge permission.
- PR #142 head `51b1eb3c510deb79bf0c1a1dcfcee70943951f81`, base current main, open/Draft; exact-head site check failed (run `51552160314`).
- PR #135 head `2f33e25717e5e0cedfa6ecca9eb69ea2d754b248`; no exact-head PR workflow run returned.
- All seven PRs remain unmerged. PR #131/#132 merge prohibition remains in force.

### Exact-head workflow and failure evidence
- PR #143 exact head `34a8bb525b2ff40febd6cf2ad9c9c7eed5b25e57`: site-check run `51615506661`, job `159538083888`, failed at “Compile Python maintenance tools”; 179 tests ran, 9 failed. Logs independently reproduce stale assertions: 14 successor events vs expected 12; 139 security-history records vs 120; aggregate 2,706 vs 2,838; VFS-0038 historical-liquidation wording; SEC-0130 external corporate-action identity unassigned; VFS-0009 has additional SEBI ISIN evidence and no longer fits the notice-only test. The log also records Node.js 20 deprecation warnings for checkout@v4 and setup-python@v5. These warnings are maintenance findings, not the cause of the Python assertions.
- PR #136 exact-head run `51547000438`, job `159309500271`: same stale test baseline and provenance assertions.
- PR #142 exact-head run `51552160314`, job `159326593792`: same stale baseline plus VFS-0013 source classification mismatch. No assertion was weakened in this run.
- PR #141's green result is a separate branch result; it must not be represented as green CI for main or PR #143.

### Current public-source check and quarantine
- Fresh public search found Gram Disha Trust's separate agricultural project explicitly named “Vital Agroecological Resource Tracking Analytics (VARTA)”, with public documentation describing sensor/IoT, MQTT/Firebase and an AI component: https://gramdisha.org/iot-agritech-smallholders/ and https://gramdisha.org/slm-iot-integration-for-natural-farming/.
- Its public architecture descriptions imply sensor identifiers, location/farm context and cloud/AI data flows; these are threat-model considerations only, not verified security properties. The project's public description does not establish VARTA shareholder-platform suitability, component licences, exact dependencies, data-processing terms, retention, access controls, incident response or operational security.
- The unrelated rahular/varta project describes a DailyHunt-derived multilingual headline-generation corpus and links code/model resources: https://github.com/rahular/varta ; https://huggingface.co/datasets/rahular/varta ; https://huggingface.co/rahular/varta-t5. Dataset card metadata says “cc”; this is insufficient to establish a complete publisher-rights chain. No adoption.
- Disposition: all unrelated same-name VARTA projects and datasets remain quarantined. No clone, download, install, execution, import, inference, API connection, permission grant or integration occurred.

### Run 9 outcome and decision
- Read-only GitHub refresh and workflow-log inspection completed; one documentation-only checkpoint is being added to isolated PR #143.
- No package/model/dataset/service adopted; no investor data or secrets processed; no main write, merge, claim, registrar contact or production deployment.
- No safe tested code slice was certified: the current branch test suite fails before later validation. Do not claim an implementation test passed.
- Eight workstreams remain incomplete. Investor Recovery Workspace remains blocked. Finder acceptance remains separate and incomplete; preserve 39-register source audits, provenance/freshness, primary lineage, 14-scenario actual-UI synthetic matrix, privacy/security/accessibility/false-positive review, exact-main green CI, Pages/live desktop/mobile tests and explicit user acceptance. No nationwide completeness claim.

### Next steps
1. Reconcile each failing assertion against the actual register rows and primary sources; do not blindly replace expected counts.
2. Inspect the PR #141 passing diff and compare it with #143/main; integrate only through a separate reviewed, tested branch, without merging protected PRs.
3. Resolve PR #136 correction only after its exact-head full suite passes.
4. Complete PR #131's item-specific 15-part supply-chain/licence/security review and stale-base reconciliation; do not merge #131 or #132 without explicit user approval.
5. Assess GitHub Actions runtime deprecation and action pinning as a separate workflow security change before editing.
6. Continue dependency-free synthetic validation only when a reproducible passing test can be demonstrated.


## 10. Run 10 checkpoint — 2026-12-24 23:01 IST

### Fresh repository state
- Re-fetched repository metadata: public repository `ashubagri/Varta`, default branch `main`, no repository-level licence declared, Pages enabled.
- Current main SHA remains `69cff183e8f3f744c57cd1fd329d9d521db09d03`; latest commit is unsigned and has parent `28dd4cfd42024044f71437b6bbca292653bd181e`.
- Main programme document blob remains `5d0cdd44500044c61bd850c8e0c9930ccc5cdb26`. The accidental main-branch document write remains present; no main write was made in this run.
- PR #143 current head re-fetched as `4344565ee3a49e630bfda02531b411d8845caacd`, base main `69cff183e8f3f744c57cd1fd329d9d521db09d03`, open/Draft/not merged. Current branch document blob before this update: `a6feda2384ed78475c96e5980ce0f7f7154266de`.
- PR #131: head `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`, base `28dd4cfd42024044f71437b6bbca292653bd181e`, open/Draft/not merged; four exact-head workflows passed. Its stale base and outstanding 15-part security/licence assessment prevent approval.
- PR #132: head `6d431efe95dfe0d6864aeed6a27df46587dec736`, base `28dd4cfd42024044f71437b6bbca292653bd181e`, open/Draft/not merged; exact-head site check failed.
- PR #136: head `e3020b7e47cc7c8a8822083a4549c1615ef76339`, open/Draft/not merged; exact-head site check failed.
- PR #141: head `0eefe17bedc7ea0808863e211ade6f1627f5ca0a`, open/non-Draft/not merged; exact-head site checks passed. Its diff changes two test files and adds a handoff; it is test-baseline repair only, not production data or Finder acceptance.
- PR #142: head `51b1eb3c510deb79bf0c1a1dcfcee70943951f81`, open/Draft/not merged; exact-head site check failed.
- PR #143: no merge; branch remains isolated. All PRs #131, #132, #136, #141, #142 and #143 are unmerged.

### Exact-SHA workflow refresh
- Main SHA `69cff183e8f3f744c57cd1fd329d9d521db09d03`: latest push-triggered site-check run `51546818473` failed; Pages build/deployment run `51546816060` succeeded; live Finder acceptance run `51546818550` succeeded. These are separate workflows; the green live-browser run does not override failing site CI or constitute final Finder acceptance.
- PR #131 exact head: runs `51537247975`, `51537248009`, `51537248173`, `51537248130` all succeeded.
- PR #132 exact head: run `51381148435` failed.
- PR #136 exact head: run `51547000438` failed.
- PR #141 exact head: run `51553232689` succeeded.
- PR #142 exact head: run `51552160314` failed.
- PR #143 exact head `4344565ee3a49e630bfda02531b411d8845caacd`: latest returned run `51626546127` failed. Job `159575117096`, “Validate HTML, links and mobile rendering”; step “Compile Python maintenance tools” failed, and downstream HTML/link/browser steps were skipped. Do not claim the current PR head is green. No logs URL was exposed by the jobs endpoint in this lookup; exact underlying traceback is not available from the returned job summary.
- Workflow directory on main was re-fetched. Existing workflow files include `.github/workflows/individual-wealth-finder-live.yml` (blob `8f801b2c5cb1cf4327ebb9bd2256f4aeb747087c`), `mca-cse-ogd-issuer-research.yml` (blob `8f3d223f51269a75f9d72b73434c053dc23e7fba`), and others. No workflow was edited or triggered manually.
- The latest main push results remain mixed: Pages and live-browser acceptance passed, while site checks failed. No new deployment was initiated.

### Current public-source check — same-name candidates remain quarantined
- Fresh search on 2026-12-24 reconfirmed Gram Disha Trust's separate agricultural VARTA project. Its public account describes IoT sensors, MQTT/Firebase data flow, an AI component and field deployment: https://gramdisha.org/iot-agritech-smallholders/. This reveals potential attack-surface categories (device identity, location/farm context, cloud transfer and AI inputs) only; it does not establish controls, security certification, exact component licences or suitability for shareholder records.
- Fresh search reconfirmed the unrelated `rahular/varta` multilingual headline-generation corpus. Its Hugging Face dataset card declares CC-BY 4.0 in its “Misc” section and identifies Dailyhunt as the original source; the card metadata itself uses the shorthand `cc`. The separate Varta-T5 model card lists Apache-2.0. These declarations do not independently resolve all publisher rights, article-level restrictions, training-data provenance, maintenance, weight integrity, downstream terms or privacy obligations. Links: https://huggingface.co/datasets/rahular/varta ; https://huggingface.co/rahular/varta-t5 ; https://github.com/rahular/varta.
- Disposition unchanged: these unrelated projects/data/models are quarantined. No clone, download, install, import, execution, inference, connection, permission grant or integration occurred.

### Run 10 security and implementation decision
- The only write in this run is a documentation-only update to the existing isolated PR #143 branch, using the fetched current blob SHA as an optimistic concurrency guard. No external dependency, model, dataset, API or hosted service was adopted.
- Threat surface for this write is limited to repository Markdown content and the GitHub Contents API. The repository and branch identity were re-fetched; exact path and blob SHA were checked; no code is executed by this documentation change; no secrets or investor data are included; no workflow permissions or deployment settings are changed. The connected GitHub integration has broad repository access, so the write is restricted to the named PR branch and exact file SHA. GitHub telemetry and availability remain external dependencies; branch rollback is available through the PR history.
- Residual risk: the connected app's broader permissions cannot be narrowed by this action, and the PR branch's failing workflow remains a blocker. Documentation change only; do not treat this as a tested software implementation.
- No safe code slice was certified this run because the latest exact-head PR #143 workflow fails at Python compilation and its traceback was not exposed by the jobs summary. Do not invent a cause or bypass tests. Obtain the exact job log/traceback before modifying code.
- No investor data, secrets, PAN/Aadhaar, OTP, bank, signature, folio/DP/client identifiers or private clues were processed or exposed. No claims, emails, registrar contact, CAPTCHA/login bypass, undocumented scraping or unlicensed market data activity occurred.
- PR #131 and #132 remain unmerged without explicit user approval. No production deployment.

### Next steps
1. Obtain the full traceback for PR #143 run `51626546127` / job `159575117096`; fix only the demonstrated Python compilation/test issue in the isolated branch.
2. Compare PR #141's two test-file changes against the failing #143/main baseline and source evidence; do not merge #141 or transplant changes without a reviewed diff and exact-SHA tests.
3. Resolve PR #136 only after the correction passes the complete exact-head suite; keep main unchanged.
4. Complete PR #131's item-specific 15-part assessment and stale-base review; keep #131/#132 protected.
5. Do not start Investor Recovery Workspace. Keep all eight exit criteria and all Finder acceptance gates unchanged.
