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


---

## Investor Entitlement Reconstruction — end-to-end case engine specification

**User outcome:** An investor supplies a starting holding record and the available evidence. VARTA reconstructs each legally distinct successor-security branch from the original holding date through the latest verified event date, separately calculates evidenced unpaid dividends, identifies current holding-location checks, and generates a case-specific action checklist. The result must never imply that an arithmetic quantity is a registered holding or an approved claim.

### Required case inputs (private / local only)
- Historical issuer name exactly as shown on the old certificate or statement; share class and face value; starting quantity; acquisition/holding date or clearly labelled estimate; evidence type.
- Holder situation: living, deceased/legal-heir, joint, changed name/signature/address, or unknown.
- Holding-location hypothesis: physical, demat, issuer/RTA, suspense/escrow, IEPF, or unknown.
- No PAN, Aadhaar, bank details, OTP, passwords, full folio, DP/client IDs, signatures or certificate images in the public site. No personal investor lookup endpoint. Any future encrypted private document workflow requires a separate privacy/security/legal review and explicit consent.

### Calculation engine — separate ledgers
1. **Identity ledger:** map old issuer name → legal entity/CIN → security/ISIN/scrip → successor entity/security. Preserve effective dates, source, confidence, conflicts and unlinked entities. No name-only auto-merger.
2. **Corporate-action ledger:** each action has action ID, issuer/security before and after, event type, announcement/approval/record/ex/effective dates, eligibility condition, ratio numerator/denominator, consideration, fractional/cash-in-lieu terms, source URL/page, evidence status and reviewer.
3. **Branching entitlement graph:** demergers create independent successor branches; mergers redirect a branch to successor securities; subsequent splits/bonuses/consolidations apply only to the security/branch eligible at that event. Never multiply all later events indiscriminately across every successor. Handle multiple share classes and multiple record dates.
4. **Dividend ledger:** calculate per record date using the quantity eligible on that record date and the declared dividend per share. Track paid, unpaid with issuer/RTA, transferred to IEPF, disputed and unknown as separate states. Do not accrue hypothetical dividends or assume unpaid status from silence.
5. **Location / status ledger:** reconcile issuer/RTA register confirmation, depository ISIN/quantity statement, suspense/escrow, IEPF transfer evidence, prior transfer/transmission/sale/cancellation and unclaimed corporate benefits. Mark unverified records as unknown, not zero.
6. **Claim pathway:** route by actual state: issuer/RTA unpaid dividend or share register; physical certificate duplicate/exchange/transmission; demat/DP/depository discrepancy; unclaimed suspense/escrow; IEPF-5 only where IEPF transfer is evidenced; delisted/insolvent/struck-off issuer to the legally relevant exchange, liquidator, court or authority. Include source version/date and exact official contact.
7. **Output:** dated event-by-event calculation; every successor security and share quantity; fractional treatment; dividend line items and status; evidence citations; confidence/status per field; unresolved questions; document checklist; authority/contact; draft investor query letter; printable and exportable report; as-of date and data coverage warning.

### Non-negotiable result labels
- **Calculated from verified scheme terms** — arithmetic only.
- **Allotment confirmed by issuer/RTA** — allotment record exists.
- **Current holding confirmed** — issuer/RTA or depository confirms today's registered/demat balance.
- **Dividend unpaid with issuer/RTA confirmed** — unpaid amount specifically evidenced.
- **Transferred to IEPF confirmed** — transfer supported by issuer/IEPF evidence.
- **Claim submitted / approved / credited** — only from actual SRN/status or issuer/IEPF confirmation.
- **Unknown / conflict / not reviewed** — never silently converted to zero or “not entitled”.

### Present implementation and limitations (15-Dec-2026)
A first browser-local worksheet is published at `/investor-entitlement-checker.html`. It accepts a starting holding, holder situation and suspected location; lets the user add separately sourced successor-security corporate-action rows and dividend record-date rows; excludes pending/conflicting/unknown eligibility rows from verified arithmetic; and exports a CSV / print report. It stores no investor data on VARTA servers.

This is a manual case worksheet, not yet the requested automatic national engine. The current corporate-action CSV is a small curated sample, not a complete event master; identity/security coverage is incomplete; dividend data is not comprehensive; and there is no live connection to private issuer/RTA/depository/IEPF holder records. The platform must not claim “everything to date” until the full issuer universe and event history have been ingested and reconciled, and a case's current holding status is confirmed by the relevant authority.

### Completion gates before calling the feature fully operational
- National issuer/security identity master with dated former names, CIN/ISIN/scrip histories and unresolved conflicts.
- Source-backed complete corporate-action chain per covered security, including all branches, record dates, eligibility, fractional terms, cash consideration and cancelled/replaced securities.
- Dated dividend declarations and unpaid/paid/IEPF states, sourced per record date and security.
- Automated deterministic calculation tests for bonus, split, consolidation, demerger, merger, capital reduction, fractional entitlements, rights, buyback and multi-branch cases.
- Issuer/RTA/depository/IEPF confirmation workflow with explicit user consent, privacy/security controls, audit trail and no credential collection.
- Mobile, accessibility, export, security and deployment tests; clear as-of date and coverage status.

## Free-first claim support and optional professional assistance

Product principle: the investor's core self-service journey must remain free. VARTA should not charge a percentage of recovered shares, dividends or other assets, and must not present paid assistance as mandatory.

Free core capabilities:
- Source-linked entitlement reconstruction with clear calculated-versus-confirmed labels and explicit unknowns.
- Claim route identification, official form/portal links, current recipient verification instructions and dated source references.
- Editable issuer/RTA, IEPF, suspense/escrow, duplicate certificate, transmission, depository and grievance correspondence drafts.
- Case-specific document checklist, physical dispatch cover sheet, proof-of-posting guidance and follow-up tracker.
- Explanations of official filing steps and escalation routes, with clear limitations and no guarantee of recovery.

Optional professional assistance:
- Only surface specialist help when the case has a genuine complexity trigger (for example disputed succession/title, conflicting issuer identity, court/probate requirement, contested corporate-action entitlement or a formal legal proceeding).
- Any future professional directory must verify identity, relevant qualification/current registration and permission to be listed; retain verification date, evidence source, scope and expiry/recheck date. Do not imply endorsement or guarantee outcomes.
- Show written scope, fixed/stage-based fee where agreed, deliverables, exclusions, taxes, out-of-pocket expenses, payment milestones, cancellation/refund terms and responsibility for filings before engagement.
- No VARTA-promoted percentage-of-recovery fee, guaranteed recovery claim, special-access claim, hidden referral commission or handling of investor claim proceeds. Investor contracts and pays the professional directly.
- Do not imply all percentage-based arrangements are unlawful; VARTA's policy is to avoid promoting them and to encourage transparent, informed comparison. Professional fees may be appropriate for genuinely specialist work.
- Never ask investors to share OTPs, passwords, full account credentials or unnecessary sensitive identity/financial data with VARTA or an intermediary.

The claim-assistance page includes an illustrative comparison calculator for percentage-based versus fixed fees. It is an educational arithmetic tool only, not a market survey, legal conclusion or fee quotation. Taxes and expenses may apply. VARTA is not a law firm, CA firm, RTA, depository or government agent and does not certify title or guarantee claim approval.
