# VARTA Research Protection Architecture

**Policy decision:** Controlled reuse; individual public access.  
**Status:** Architecture baseline and audit plan — not a claim that technical controls are deployed.  
**Repository baseline reviewed:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499` (25 December 2026).

## 1. Governing principles

1. Preserve free, practical individual investor and heir access to search, inspect, understand, cite and pursue a potential claim.
2. Require prior written permission for systematic extraction, bulk republication, creation of AI training/evaluation datasets from VARTA's protected compilation, or commercial replication of VARTA's original research compilation.
3. Do not claim ownership of public facts or official source documents. Protect original expression, software, annotations and qualifying original selection/arrangement to the extent permitted by applicable law.
4. Never expose a complete internal research corpus merely because a browser page needs to answer an individual query.
5. Do not claim that screenshots, OCR, manual transcription, browser inspection or copying of visible information can be made impossible.
6. No security control may silently suppress a legitimate investor's reasonable individual searches.

## 2. Data classification

| Class | Examples | Publication rule |
|---|---|---|
| P0 — Public guidance | Help pages, methodology summaries, official source links, terms, public corrections | Publish openly |
| P1 — Individual discovery | A limited record view, source provenance, evidence status, next-step guidance | Publish only the minimum fields needed for an individual query |
| R1 — Restricted research | Complete consolidated registers, bulk issuer/security graphs, internal research notes, unresolved leads, matching heuristics, validation history, working queues | Keep outside the public web root and public repository |
| S1 — Sensitive personal/case material | Folios, certificates, signatures, identity/address/contact details, claim dossiers, private correspondence or uploaded evidence | Do not publish; use controlled private storage with least-privilege access and retention limits |
| C1 — Credentials and operational secrets | API keys, service-role keys, passwords, tokens, signing keys | Never commit; use secret stores and rotate immediately if exposed |

A file's current location or filename does not determine its classification. Inspect its contents and dependencies before changing access.

## 3. Target architecture

### Public presentation
- Static pages may host P0 material.
- Individual P1 record views should be rendered from a narrowly scoped response, not from a full public register downloaded by the browser.
- Provide official-source links, evidence provenance, verification date/status, limitations, and accessible print/save for the individual record.
- No mandatory login or payment for basic individual discovery.

### Controlled query gateway
- A server-side service receives a narrowly scoped query and returns only the minimum necessary record fields.
- Enforce authorization and rate limits server-side; never rely on hidden buttons, client-side checks, CORS, or an obscured URL as access control.
- Avoid predictable bulk enumeration. Use stable public record identifiers where useful, but do not treat unguessable identifiers as authorization.
- Apply privacy-safe logging: do not log raw folios, names, identity numbers, search strings containing personal data, or uploaded document contents unless a documented need and lawful basis exist.
- Provide clear error and appeal paths. Rate limits must be calibrated to avoid blocking a person checking several family holdings.

### Private research environment
- Keep R1 and S1 data outside the GitHub Pages public root and outside public Git history.
- Use separate private storage, least privilege, encryption in transit and at rest, access logging, backups and tested recovery.
- Separate synthetic test data from real investor data.
- Do not introduce a hosting provider, database, WAF, analytics service or AI service until security, privacy, supply-chain, licensing, maintenance, cost and operational risks are reviewed.

### Abuse detection
- Layer crawler guidance, explicit terms, edge/WAF controls (when a suitable edge service is approved), request-rate monitoring and incident review.
- Treat robots directives and AI crawler metadata as policy signals only; they do not enforce access restrictions.
- Prefer graduated friction and temporary throttling over blanket blocking.
- Keep logs proportionate, access-controlled and subject to retention limits.

## 4. Permitted individual access

A person should be able to:
- search a company or individual public record without creating an account;
- inspect an individual result and its evidence status;
- open original official source documents;
- print/save the individual result for claim preparation;
- copy a limited excerpt for personal research or citation;
- share a stable record URL with an heir, adviser or institution;
- request a correction or report a privacy concern.

The policy is aimed at systematic extraction and reuse, not personal claim work, accessibility tools, ordinary search indexing, journalism, criticism, research exceptions or other lawful uses.

## 5. Controlled reuse rule

Prior written permission is required for uses such as:
- automated or repeated harvesting of records at scale;
- downloading or reconstructing the complete or a substantial part of VARTA's original compilation;
- republishing VARTA's annotations, research structure or substantial original selection/arrangement as a competing database;
- using protected VARTA compilation or original content to assemble an AI training, fine-tuning, evaluation or retrieval dataset;
- commercial replication or resale of VARTA's original research product.

Requests should identify the material, intended purpose, volume, duration, audience, commercial status, attribution, security controls and onward-sharing arrangements. Permission may be granted, conditioned, limited or declined in writing.

This policy does not claim exclusive rights over underlying official facts or source documents, and does not override applicable statutory exceptions or lawful access rights. Obtain Indian legal review before treating the public policy as a contract or asserting infringement.

## 6. Static GitHub Pages limitation

GitHub Pages serves public static files. If a dataset is committed to a public repository or downloaded in full by a browser, it can be fetched independently of the visible interface. Disabling right-click, text selection, keyboard shortcuts, printing or screenshots is not a reliable security boundary.

Therefore:
- do not add cosmetic anti-copy scripts as a substitute for access control;
- do not expose R1/S1 files to the public site;
- do not move, delete, redact or rename current data until all page, workflow, build, Finder and research dependencies have been mapped;
- do not assume that a public repository's current files are protected merely because no download button is shown.

## 7. Threat model

| Threat | Likely exposure | Control | Residual limitation |
|---|---|---|---|
| Bulk HTTP download | Public CSV/JSON/Markdown files | Private storage; selective server responses | Public Git history cannot be made private by deleting a current file |
| Browser/API enumeration | Predictable record endpoints | Server-side rate limits, query shaping, monitoring | Determined clients can distribute requests |
| AI crawler collection | Public HTML and files | Published policy, crawler signals, edge controls | Signals can be ignored; visible pages can be captured |
| Screenshots/OCR/manual copying | Visible individual results | Attribution, provenance, monitoring where lawful | Cannot reliably prevent |
| Competing republication | Reuse of original compilation | Terms, provenance, rights evidence, legal review | Facts and official records remain independently available |
| Insider or accidental disclosure | Private notes and case data | Least privilege, review, logs, retention, training | Operational risk remains |
| False-positive bot blocking | Genuine investor searches | Graduated limits, appeal, accessibility tests | Thresholds require real-world tuning |

## 8. Implementation gates

### Gate A — Read-only exposure inventory
- Enumerate all public files, data files, generated indexes, source maps, downloadable archives and browser-fetched data.
- Map each file to pages, scripts, workflows, Finder features and GitHub Actions.
- Inspect representative contents for personal/case information and internal research notes.
- Record public Git history exposure separately.
- Assign P0/P1/R1/S1/C1 classification with evidence and reviewer.

### Gate B — Safe separation design
- Identify exact public fields required for individual search.
- Design response schemas and server-side query patterns using synthetic fixtures.
- Threat-model authorization, enumeration, injection, privacy, logging, backup and denial-of-service.
- Complete vendor and supply-chain review before choosing infrastructure.

### Gate C — Controlled implementation
- Move R1/S1 material only after dependency mapping, backup and rollback plan.
- Replace full-register browser downloads with narrow query responses.
- Test the Finder's individual search, source links, accessibility and mobile experience.
- Do not deploy a control that blocks ordinary individual access.

### Gate D — Independent acceptance
- Test direct file URLs, bulk downloads, API enumeration and rate limits.
- Test legitimate repeated searches, family/estate scenarios, keyboard and screen-reader use, print/save and mobile.
- Verify that no private case material or credentials are exposed.
- Publish a limitations statement and test report.

## 9. Acceptance criteria

- [ ] Public P0/P1 material is classified and documented.
- [ ] Every public data file has a recorded purpose, owner, dependency map and classification.
- [ ] R1/S1 files are not served from the public web root or public repository in the target architecture.
- [ ] No full research register is sent to a visitor's browser for an individual query.
- [ ] Individual search works without login and exposes only minimum necessary fields.
- [ ] Official-source links and provenance remain available.
- [ ] Personal claim print/save remains available.
- [ ] Rate limits distinguish ordinary use from bulk extraction and include an appeal path.
- [ ] Automated abuse tests and genuine-investor access tests pass.
- [ ] No credentials or personal case data appear in public code, logs or fixtures.
- [ ] Independent review and rollback plan are documented.
- [ ] No claim of perfect anti-copy protection is made.

## 10. Current baseline finding

The read-only tree inventory at the reviewed main SHA contains **480 tracked files**, including **241 files matching data-oriented paths or structured data extensions**. Examples include CSV registers, JSON datasets, research queues, progress logs, company/security lineage files and case-intelligence material. This count is an inventory signal, not a claim that all 241 files are confidential or unsafe.

The repository is public and GitHub Pages is enabled. The root `robots.txt` currently allows all crawlers. A file-by-file content and dependency audit is required before any data is moved or blocked. Some research material may intentionally be public; classification must be based on content, purpose and investor-access requirements.

## 11. Operating ownership

- Product owner: VARTA maintainer.
- Data classification: research maintainer plus privacy/security reviewer.
- Security architecture: maintainer with independent review before production infrastructure changes.
- Legal terms: Indian IP/privacy counsel review before enforcement claims.
- Release authority: no production migration until Gates A–D are evidenced and rollback is tested.

---
*This is an engineering and governance baseline, not legal advice or a guarantee against copying.*
