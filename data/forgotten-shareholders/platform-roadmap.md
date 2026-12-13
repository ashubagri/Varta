# VARTA Forgotten Shareholders — Top Five Feature Plan

Last updated: 10 December 2026

## Product focus — only these five features

Development priority is restricted to the following features. Do not start unrelated modules until these five are stable, evidence-backed, mobile-tested and documented.

1. **Searchable IEPF Database** — searchable public issuer-disclosure evidence register related to IEPF-2 / IEPF-4; not a copy of restricted MCA filing datasets; includes public aggregate annual-report disclosures. Show issuer, CIN/ISIN where verified, form, FY, source, filing date, aggregate shares/amount where lawfully public and evidence status. The current 70-company cohort has 140 issuer/form workqueue rows and zero issuer-specific filing rows verified. A separate dated-disclosure history captures two annual-report statements for one issuer (FY2021-22 and FY2024-25); neither is an IEPF-2/IEPF-4 filing. Both MCA IEPF-2 and IEPF-4 datasets are CAT-3 restricted access; personal name/folio searches stay on official MCA services.
2. **Company History Tracker** — source-backed legal name, CIN, ISIN, exchange, merger, demerger, delisting and successor history. Never merge entities on name similarity alone. Preserve conflicting and provisional evidence.
3. **Corporate Action Calculator** — chronological split, bonus, consolidation, merger and demerger share-quantity chain. Only primary-source verified events are applied; pending/conflicting events are excluded. Fractional entitlements, multiple successor securities, eligibility and cash-in-lieu require explicit source terms.
4. **AI Share Certificate Scanner** — build on local OCR, issuer-name matching and human review. The current release uses browser-side Tesseract OCR, issuer-name matching and local rule-based hints for likely issuer/share count/face value; no AI extraction model is connected. Never infer ownership, legal entitlement or successor status from OCR alone. Do not upload/store certificate images or sensitive identifiers on the public site.
5. **Personalized Claim Roadmap** — browser-local checklist based on holding location, holder situation, holding format and issue type. It provides general next steps only; current issuer/RTA/IEPF requirements must be confirmed from official instructions.

## Current feature status

| Feature | Current implementation | Remaining work |
|---|---|---|
| Searchable IEPF Database | Searchable 70-issuer / 140-form workqueue | Verify and ingest issuer-level public filings and annual-report aggregate disclosures; national expansion |
| Company History Tracker | Searchable 70-company cohort, alias file and 25 dated events (15 verified, 9 provisional, 1 supported with date unresolved). Thirteen additional entries record the 27-Jul-2000 Lok Sabha answer identifying overlapping cohort companies as not traceable; spelling-variant cohort mappings remain provisional.; the latest adds the official 28-Feb-2000 Lok Sabha answer for Advance Bio-Coal, recording the exact issuer name and ROC prosecution action. CIN, BSE scrip and ISIN continuity remain separately unverified.; the latest adds an official 2003 Lok Sabha answer naming ADITYA ALKALOIDS in the prosecution list, without resolving its CIN or identity continuity with a similarly named private-company candidate.; the newest is a 2003 parliamentary/DCA historical-list entry for ACME Spinners (incorporation date stated as 04-Jun-1992), not proof of CIN or exchange listing. | Expand authoritative CIN/ISIN/name-history coverage and resolve conflicts |
| Corporate Action Calculator | Manual source-gated calculation worksheet and CSV ledger; reviewer attestation is explicit, and verified events require a source URL plus page/clause note | Automated verified action ingestion, multi-successor and fractional treatment, QA |
| AI Share Certificate Scanner | Browser-local OCR and candidate issuer-name search | better rule-based field coverage, explicit confidence/review cues and safer guided redaction; optional local AI only if a free model can run without sending certificate data to a server |
| Personalized Claim Roadmap | Browser-local personalized checklist | Better route rules and dated issuer/RTA/IEPF guidance |

## Evidence and privacy rules

- Every published fact must have source URL, retrieval date, evidence class, effective/publication date and review status.
- Separate legal issuer identity, security identity, exchange listing, RTA appointment, IEPF status, corporate actions and court proceedings.
- Unknown is not no. A missing document is not zero or proof of no entitlement.
- Public data may contain corporate identity and aggregate issuer-level figures only.
- Never publish holder names, joint holders, family relationships, exact addresses, PIN-linked identities, PAN/Aadhaar, folios, DP/client IDs, bank data, signatures, OTPs, logins or certificate images.
- Personal investor lookups must stay on official MCA/IEPFA services. Private family research is not a public feature and is not activated.
- Do not bypass CAPTCHA, login, licence, rate limits or access controls.
- Do not claim a live quote, national coverage, filing ingestion, OCR accuracy or legal entitlement without evidence.

## Release gates

1. Search and filters return correct issuer/form/status records and disclose denominator and verification counts.
2. Company history events have dated sources and clear confidence/verification states.
3. Calculator test cases cover ratios, chronology, excluded events, cash consideration and invalid inputs.
4. OCR runs locally, reports limitations and requires human confirmation; no AI model is claimed until connected and evaluated.
5. Claim roadmap branches correctly across the supported combinations and links current official sources.
6. Mobile layout, accessibility, link checks and browser tests pass on the latest commit before release is marked complete.

## Not in scope until the five features are stable

Pre-IEPF alerts, unrelated bank/insurance/PF/mutual-fund modules, paid market-data integrations, public family search, broad AI modules and unrelated product work. Keep existing experimental pages archived if needed, but do not allocate new development effort to them.

## Commercialisation roadmap — owner benefit and sustainable revenue

This commercial layer is a planning track, not a claim that the platform is complete or that revenue is guaranteed. It must not displace the five core feature release gates or weaken evidence and privacy standards.

### Intended owner benefits

- Build a durable, differentiated research asset under the VARTA project, with documented methods, reusable issuer-level evidence and maintainable software.
- Create a credible specialist position in historical Indian issuer/security research and shareholder education.
- Test recurring revenue through research products and institutional services, rather than relying only on advertising or one-off website traffic.
- Develop a remote-operable business model that can be managed from Jaipur, subject to customer demand and applicable law.
- Create reusable intellectual property in the form of research workflows, data schemas, source registers, calculators and educational material, while respecting third-party data and software licences.

### Initial products to validate

1. **Issuer history report** — a paid, source-cited report covering legal-name history, CIN/ISIN status where verified, exchange/security history, corporate actions, delisting/suspension evidence and unresolved questions. Clearly distinguish verified facts from leads and unknowns.
2. **Corporate-action research note** — a dated, source-backed calculation of share-quantity changes across verified bonus, split, consolidation, merger or demerger events. Exclude unresolved events and state assumptions.
3. **Shareholder self-help guide** — free basic education plus an optional paid, clearly scoped document checklist or research pack. Do not promise recovery, entitlement, timelines or outcomes.
4. **Institutional research service** — scoped issuer-history and archival research for qualified professional clients such as law firms, chartered accountants, investor associations and authorised intermediaries. Client-specific work requires separate engagement terms and privacy controls.
5. **Data/API subscription** — consider only after coverage, provenance, update cadence, licensing rights, security and support obligations are demonstrably reliable.

### Pricing validation — hypotheses, not published commitments

Test willingness to pay before fixing prices. Interview prospective users and professional organisations; offer a small, clearly bounded pilot; record conversion, delivery time, refund requests and support burden. Test one-off report pricing and institutional retainers separately. Do not publish illustrative prices as established market rates or forecast revenue before validation.

### Customer acquisition

- Publish useful free Hindi and English explainers on old share certificates, company name changes, delisting evidence, IEPF processes and corporate actions.
- Make every factual article link to its underlying official source and show its last-reviewed date.
- Build search landing pages around specific issuer histories only when the identity and evidence are sufficiently verified.
- Invite feedback from investor associations, practising CAs, company-secretarial professionals and legal practitioners; do not imply endorsement without permission.
- Use a transparent enquiry process with scope, fee, turnaround estimate, exclusions and privacy notice before accepting paid work.

### Compliance, trust and customer protection

- VARTA is an information and research platform, not a law firm, RTA, broker, investment adviser, registrar, transfer agent or government portal.
- Do not provide legal opinions, investment recommendations, transaction execution, representation before authorities or guaranteed recovery unless the service is lawfully provided by an appropriately qualified/registered professional.
- Route regulated or case-specific legal work to appropriately qualified professionals; clearly disclose any referral or commercial relationship.
- Never collect or publish PAN, Aadhaar, folio, DP/client ID, bank details, signatures, OTPs, passwords or personal certificate images in the public database. Any future private case workflow requires a separate security, consent, retention and legal review before launch.
- Use only lawfully accessible sources. Respect MCA/IEPFA access controls, CAPTCHA, terms, licences, copyright, rate limits and third-party database rights.
- Label every record as verified, provisional, conflicting, not found in searched sources, or not yet reviewed. “Not found” must never be presented as proof that a filing or entitlement does not exist.

### Commercial launch gates and scorecard

Do not launch paid claims until all relevant product release gates and a legal/privacy review are passed. Start with a limited research pilot.

Track monthly:
- number of issuer records with primary-source identity evidence;
- number of annual-report periods actually reviewed and number still pending;
- number of issuer-specific IEPF filing records verified, separately from annual-report disclosures;
- percentage of published facts with source, page/clause, retrieval date and review status;
- qualified enquiries, pilot customers, paid conversion and repeat purchase;
- average delivery hours and gross contribution per product;
- complaints, corrections, refunds, privacy incidents and unresolved support cases.

### Execution order

1. Complete and quality-check the five priority features and core evidence registers.
2. Prepare one sample issuer-history report using only verified evidence; mark all gaps visibly.
3. Conduct customer discovery and test the sample with prospective users before setting prices.
4. Run a small paid pilot for research deliverables only, with written scope and appropriate professional boundaries.
5. Consider institutional retainers and data/API access only after repeatable delivery, data rights and support capacity are established.

**Success definition:** a trusted, evidence-led platform with demonstrably useful workflows, a small set of paying customers who value the research, repeatable delivery economics and no misleading claims about recovery or coverage.
