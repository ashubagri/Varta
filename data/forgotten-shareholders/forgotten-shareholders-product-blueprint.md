# VARTA — India’s Forgotten Shareholders
## Product blueprint and national research roadmap

**Purpose:** Build a free-first, independent Indian research and education platform that helps families discover possible forgotten shareholdings, understand the issuer/IEPF pathway, and act on authoritative evidence.

**Positioning:** VARTA is an independent research and education platform. It is not a government portal, registrar, depository, legal adviser, claim agent or guarantee of recovery. Users must verify every possible match with the issuer, RTA, depository or IEPF Authority.

## Product promise

VARTA should make fragmented public issuer-level evidence easier to search, connect and understand. It should go beyond static guides by linking company identity, historical events, corporate actions, delisting records, issuer disclosures and claim guidance. It must not claim that a name match proves ownership or entitlement.

## Six product pillars

### 1. Research discovery database — highest priority
Build a searchable, source-linked issuer and event database covering:
- Issuer names, aliases, CINs, exchange symbols/scrip codes and ISINs with effective dates.
- Public unpaid-dividend and IEPF issuer disclosures.
- Shares that may still be with an issuer/RTA before the seven-year IEPF transfer point, where public evidence exists.
- Physical-share and dormant-folio research leads from public issuer notices and disclosures.
- IEPF transfer evidence and official search links.
- Delisting, suspension, revocation, liquidation, merger, demerger, rename and successor-security events.
- Bonus, split, consolidation and other corporate actions needed for quantity-history reconstruction.
- Official RTA, investor-grievance and IEPF nodal-officer contacts with source and last-checked date.

Search should support issuer, former issuer name, alias, CIN, ISIN, exchange code, event type, date range and state/registered-office location where a reliable source exists. Fuzzy and phonetic matching may be used for issuer names and aliases, but must show why a result matched and must never silently merge legal entities.

**Boundary:** Do not build a public people-search engine for PAN, Aadhaar, folio numbers, DP/client IDs, addresses, bank details, signatures or family/ancestor names. Do not scrape, store or republish personal shareholder datasets. Personal ownership searches should link users to official, authenticated channels. No public upload of certificates or identity documents.

### 2. Claim guidance and document tools
Create guided pathways for:
- Dividend still with company/RTA versus shares/dividend transferred to IEPF.
- Living holder, joint holder, deceased holder/legal heir, name change, lost certificate, physical-to-demat, NRI and delisted issuer scenarios.
- IEPF-5 and pre-IEPF issuer/RTA claims, with the official source and version date for every procedural instruction.
- Situation-specific checklists, request-letter templates, transmission guidance, indemnity/advance-receipt examples and rejection-resolution guides.
- Company-wise IEPF nodal officer and RTA contacts, including effective dates and stale-contact warnings.

Templates must be clearly marked as samples, not legal forms or legal advice. Where succession, probate, indemnity, affidavit or waiver requirements vary by issuer, jurisdiction or case facts, state that the user must obtain written confirmation from the issuer/RTA or qualified professional. Never invent a universal waiver or self-attestation rule.

### 3. Historical company and security intelligence
Link legal entities and securities through evidence-backed timelines:
- Name changes and CIN continuity.
- Mergers, demergers, amalgamations, schemes and successor issuers.
- Old/new ISINs, exchange identifiers and RTA transitions.
- Delisting, suspension, revocation, liquidation and strike-off as distinct legal/listing events.
- Corporate-action ratios and dates used in quantity reconstruction.

A scheme-document index entry is only a research lead. A completed successor chain requires operative scheme/NCLT evidence, effective date, allotment/consideration terms and issuer/depository ISIN confirmation. Conflicting evidence remains unresolved rather than guessed.

### 4. Education and research hub
Publish clear, dated explainers on the seven-year dividend rule, what moves to IEPF, what remains with the company/RTA, physical shares, dematerialisation, deceased-holder claims, ancestral records, NRIs, delisted issuers and related unclaimed assets.

Research reports may include company-wise and year-wise public disclosure coverage, delisting cohorts, corporate-action history and source freshness. Do not publish state-wise or recovery-rate statistics unless the dataset supports the denominator and methodology. Case studies must be anonymised and used only with permission.

### 5. Accessible user experience
- Mobile-first, low-bandwidth pages with readable typography and plain-language steps.
- Hindi first among additional languages, then other major Indian languages as translations can be reviewed.
- Search results with clear status labels, source links, event dates, confidence/evidence class and last-checked date.
- Printable checklists and visual process maps.
- Video explainers with captions and transcripts.
- Saved searches, alerts and progress notes only after a privacy-safe design and explicit user consent.

### 6. Trust, privacy and ecosystem
- Prominent independence/non-affiliation statement.
- Public source register, methodology, correction channel and update log.
- Data minimisation, no unnecessary personal identifiers, no public document vault by default.
- No sale of personal data and no lead resale to recovery agents.
- Separate free research/education from any future optional professional service; no paid service is in scope until governance, disclosures and support capacity are established.
- Link to official IEPF/MCA, BSE/NSE, SEBI, NSDL/CDSL, RBI UDGAM, mutual-fund and insurance channels where relevant. Clearly identify each destination as an external official service.
- Community Q&A only after moderation, privacy and anti-scam safeguards are ready.

## Build order

### Phase 1 — Trustworthy search foundation
1. Define the issuer universe and historical scope, including BSE/NSE mainboard, SME and delisted entities; record exclusions.
2. Standardise issuer, security, event, source and contact schemas.
3. Import and reconcile official issuer-level IEPF/unpaid-dividend disclosures.
4. Complete high-value historical identity, delisting and corporate-action cohorts.
5. Build filters, alias-aware issuer search, evidence labels, citations and CSV export.
6. Publish coverage metrics that distinguish issuer rows, event rows, source-index leads and fully reviewed evidence.

### Phase 2 — Actionable recovery guidance
1. Build the claim-pathway decision tree.
2. Add situation-specific checklists and carefully qualified templates.
3. Build a dated RTA/nodal-officer directory.
4. Add rejection-reason explanations and official escalation routes.
5. Validate all procedural content against current official rules before publication.

### Phase 3 — Education and organic discovery
1. Publish topic clusters for IEPF, pre-IEPF, physical shares, heirs, demat and delisted companies.
2. Create issuer-specific pages only when there is enough verified evidence to be useful.
3. Add Hindi and reviewed regional-language translations.
4. Add accessible diagrams, transcripts and videos.
5. Measure search usefulness, not just page views.

### Phase 4 — Privacy-safe personal tools
1. Saved searches and alerts without collecting sensitive identifiers.
2. Local-only progress notes or optional encrypted storage after threat modelling.
3. No personal-data matching service unless a lawful, secure, consent-based architecture is independently reviewed.

### Phase 5 — Ecosystem and research distribution
1. Official-portal directory for related unclaimed assets.
2. Downloadable research datasets and methodology notes.
3. API only after stable schemas, licensing review, provenance and abuse controls.
4. Expert/community features only with moderation capacity.

## Evidence and data-quality standard

Every record should carry, where applicable:
- Stable record ID and entity/security ID.
- Original source name and source URL/document reference.
- Source publication date, retrieval/check date and effective date (separate fields).
- Evidence class: **Verified primary**, **Primary index/lead**, **Provisional**, **Secondary lead**, or **Unresolved conflict**.
- Extracted field(s), source page/section/clause and reviewer note.
- Current/historical status and superseding/correction link.
- Last-checked date and next review date for contacts/process guidance.

Never promote an index entry, proposed scheme, secondary article or company-name similarity into a verified completed event. Never infer shareholder entitlement from issuer-level data. Keep proposal, approval, effective date and implementation as separate states.

## Core data model

| Dataset | One row represents |
|---|---|
| Issuer master and aliases | One legal issuer or one dated name/alias relationship |
| Security/ISIN history | One security identifier valid for a date range |
| Dividend/IEPF evidence | One issuer disclosure for a dividend period or IEPF event |
| Listing/delisting events | One exchange-specific event with operative status |
| Scheme/successor chain | One legally evidenced relationship between predecessor and successor |
| Corporate actions | One security-level action with dates and ratio/terms |
| RTA/nodal contacts | One dated issuer contact snapshot |
| Claim guidance | One scenario-specific instruction with official source/version |
| Source register | One source endpoint/document family and its ingestion status |

## Public status vocabulary

- **Verified:** operative primary evidence reviewed for the specific claim made.
- **Primary index/lead:** official index or notice points to a document not yet fully reviewed.
- **Provisional:** partial or conflicting evidence; further verification required.
- **Historical:** accurate for a stated past period, not necessarily current.
- **Unresolved:** sources conflict or the evidence does not support a conclusion.
- **Not covered:** no reliable record has yet been ingested; this does not mean no asset exists.

## Success measures

Do not use “number one” as a substitute for measurable quality. Track:
- Percentage of defined issuer universe represented, by exchange and segment.
- Percentage of records with primary source, effective date and review status.
- Percentage of corporate actions and successor chains fully reconciled.
- Contact freshness and broken-link rate.
- Search precision on a human-reviewed test set of issuer aliases.
- Claim-guide accuracy review date and correction turnaround.
- Mobile performance, accessibility and task completion.
- User-reported usefulness and verified corrections.

## Current baseline — 10 December 2026

The repository already contains partial issuer-level dividend/IEPF evidence, delisting cohorts, historical identity and successor leads, a small corporate-action sample, quantity-reconstruction examples, and a small RTA contact sample. The latest research pass includes 128 BSE issuer rows across the 2017 and 2023 compulsory-delisting notices, 8 BSE status/event corrections, 131 NSE committee-order issuer/date index entries and 20 NSE scheme-document leads. These counts describe imported research records, not unique national issuer coverage or completed legal reviews.

Important gaps remain: BSE 2018 annexures are indexed but not extracted; many NSE individual order/final-notice PDFs remain unreviewed; corporate-action history is not nationally complete; merger/successor ISIN chains are mostly leads; and RTA/nodal contacts are not nationwide. No investor-level search, PAN/folio/DP matching, personal document vault or ownership confirmation is available.

## Immediate next engineering priorities

1. Keep the current five VARTA features operational while strengthening their shared evidence model.
2. Make issuer search the front door, connecting the existing IEPF index, company-history tracker, corporate-action calculator, certificate scanner and recovery roadmap.
3. Add a source/evidence panel to every result and make coverage gaps visible.
4. Expand the national issuer/event datasets in auditable cohorts, not unsupported bulk claims.
5. Build the claim-guidance decision tree and dated contact directory after the underlying source register is stable.
