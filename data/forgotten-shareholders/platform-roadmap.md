# VARTA Forgotten Shareholders — Top Five Feature Plan

Last updated: 10 December 2026

## Product focus — only these five features

Development priority is restricted to the following features. Do not start unrelated modules until these five are stable, evidence-backed, mobile-tested and documented.

1. **Searchable IEPF Database** — searchable public issuer-disclosure evidence register related to IEPF-2 / IEPF-4; not a copy of restricted MCA filing datasets; includes public aggregate annual-report disclosures. Show issuer, CIN/ISIN where verified, form, FY, source, filing date, aggregate shares/amount where lawfully public and evidence status. The current workqueue has 150 issuer/form rows across 75 issuer entries (70-name SEBI starter cohort plus 5 supplemental issuers) and zero issuer-specific filing rows verified. A separate dated-disclosure history captures two annual-report statements for one issuer (FY2021-22 and FY2024-25); neither is an IEPF-2/IEPF-4 filing. Both MCA IEPF-2 and IEPF-4 datasets are CAT-3 restricted access; personal name/folio searches stay on official MCA services.
2. **Company History Tracker** — source-backed legal name, CIN, ISIN, exchange, merger, demerger, delisting and successor history. Never merge entities on name similarity alone. Preserve conflicting and provisional evidence.
3. **Corporate Action Calculator** — chronological split, bonus, consolidation, merger and demerger share-quantity chain. Only primary-source verified events are applied; pending/conflicting events are excluded. Fractional entitlements, multiple successor securities, eligibility and cash-in-lieu require explicit source terms.
4. **AI Share Certificate Scanner** — build on local OCR, issuer-name matching and human review. The current release uses browser-side Tesseract OCR, issuer-name matching and local rule-based hints for likely issuer/share count/face value; no AI extraction model is connected. Never infer ownership, legal entitlement or successor status from OCR alone. Do not upload/store certificate images or sensitive identifiers on the public site.
5. **Personalized Claim Roadmap** — browser-local checklist based on holding location, holder situation, holding format and issue type. It provides general next steps only; current issuer/RTA/IEPF requirements must be confirmed from official instructions.

## Current feature status

| Feature | Current implementation | Remaining work |
|---|---|---|
| Searchable IEPF Database | Searchable 75-issuer / 150-form workqueue | Verify and ingest issuer-level public filings and annual-report aggregate disclosures; national expansion |
| Company History Tracker | Searchable 70-company cohort, alias file and 25 dated events (15 verified, 9 provisional, 1 supported with date unresolved). Thirteen additional entries record the 27-Jul-2000 Lok Sabha answer identifying overlapping cohort companies as not traceable; spelling-variant cohort mappings remain provisional.; the latest adds the official 28-Feb-2000 Lok Sabha answer for Advance Bio-Coal, recording the exact issuer name and ROC prosecution action. CIN, BSE scrip and ISIN continuity remain separately unverified.; the latest adds an official 2003 Lok Sabha answer naming ADITYA ALKALOIDS in the prosecution list, without resolving its CIN or identity continuity with a similarly named private-company candidate.; the newest is a 2003 parliamentary/DCA historical-list entry for ACME Spinners (incorporation date stated as 04-Jun-1992), not proof of CIN or exchange listing. | Expand authoritative CIN/ISIN/name-history coverage and resolve conflicts |
| Corporate Action Calculator | Manual source-gated calculation worksheet and CSV ledger; reviewer attestation is explicit, and verified events require a source URL plus page/clause note | Automated verified action ingestion, multi-successor and fractional treatment, QA |
| AI Share Certificate Scanner | Browser-local OCR and candidate issuer-name search | better rule-based field coverage, explicit confidence/review cues and safer guided redaction; optional local AI only if a free model can run without sending certificate data to a server |
| Personalized Claim Roadmap | Browser-local personalized checklist | Better route rules and dated issuer/RTA/IEPF guidance |

## Pre-NSE and regional stock-exchange lineage — priority expansion (13 December 2026)

### Investor problem this must solve

An investor may hold a physical certificate or old dividend record issued when a company traded on a regional stock exchange, decades before NSE's equity market began operations. NSE was incorporated in 1992, recognised in April 1993 and commenced equity trading on 3 November 1994. VARTA must therefore not make NSE admission, a modern ISIN or a current BSE/NSE ticker a prerequisite for starting a company-history investigation.

### Required investigation path

1. Capture the exchange printed on the old certificate, broker contract note or contemporaneous company notice (for example Calcutta, Ahmedabad, Jaipur, Delhi, Madras, Bangalore, Hyderabad, Cochin, Ludhiana, Gauhati, Bhubaneswar, Pune, Vadodara, Saurashtra Kutch, Madhya Pradesh or U.P. Stock Exchange). Allow “other / not known”; do not assume the list is exhaustive.
2. Capture the historical company name exactly as printed, approximate year/period, share class, face value, certificate date and any old scrip/security number the investor can read. Never require sensitive holder details.
3. Search historical exchange admission/listing notices, annual official lists, price lists, company annual reports, prospectuses, corporate filings and contemporaneous newspaper/archive evidence. Record the exact source and page/date.
4. Reconstruct issuer identity independently from security identity: historic legal name and spelling variants; incorporation/ROC jurisdiction and CIN where evidenced; old scrip/security class; later BSE/NSE listing identifiers; ISIN history; RTA changes; and predecessor/successor entities.
5. Trace every dated event to the present: name changes, mergers/amalgamations, demergers, splits, bonuses, consolidation, suspension, delisting, regional exchange exit, dissemination-board status, insolvency/liquidation, strike-off/restoration, revival and current legal status.
6. For each transition, state what is proven, what is only a candidate match, what contradicts it, and which primary document would close the gap. Never connect two companies solely because their names resemble each other.
7. Finish with an issuer/security timeline and a separate “what this means for the investor” route: issuer/RTA, current successor, depository, IEPF, suspense account, liquidator/insolvency process, court/other authority, or unresolved. Do not infer the individual investor's ownership or entitlement from issuer-level records.

### Historical exchange register and data model

Create a maintained `regional-exchange-register.csv` with one record per exchange and documented alias, including exchange ID, official name, known aliases, city/state, recognition period (only where sourced), SEBI exit/de-recognition order/date, official source URL, archive availability, records coverage and review status.

Create a separate `historical-listing-evidence.csv` with one record per issuer/security/exchange/listing period. Minimum fields: VARTA ID; exact historical issuer name; normalized search aliases (not automatic identity links); exchange ID/name; scrip/security number; security class; face value; listing/admission date; suspension/delisting/exit date; contemporaneous company name; CIN (if verified); later BSE/NSE scrip and ISIN (if verified); evidence type; source URL; document title; page/clause; publication/effective date; retrieval date; identity-link assessment; verification status; conflicts; next verification action; reviewer.

Use a separate dated event ledger for company changes and corporate actions. Never overwrite the old exchange/scrip identity with a modern identifier. Keep exchange listing, legal issuer and security continuity as distinct relationships.

### Evidence hierarchy and limitations

- Primary: original exchange circular/listing register/official notice; SEBI order; MCA/ROC record; court/NCLT order; issuer annual report, prospectus or scheme; depository/issuer/RTA notice.
- Supporting: archived exchange publications, contemporaneous press reports and recognised archival collections. Clearly label secondary evidence.
- A regional exchange's exit does not by itself prove that an issuer was liquidated, that shares were extinguished, or that a shareholder received an exit offer. Check the exact issuer-specific SEBI/exchange record and applicable legal process.
- A company may have been exclusively listed on an exiting regional exchange, listed on multiple exchanges, migrated to another exchange, or become delisted by operation of law. These are different histories and must not be collapsed into one outcome.
- Missing archive material means “not yet verified,” not “never listed.”
- Public issuer research must not expose investor-wise personal data or imply that a company-level match proves an individual's holding.

### Initial official reference points

- NSE history and milestones: https://www.nse.in/static/national-stock-exchange/history-milestones — NSE incorporation, recognition and operations timeline.
- SEBI stock-exchange directory: https://www.sebi.gov.in/stock-exchanges.html — includes regional exchanges and recorded SEBI exit orders/dates (page notes last update 17 January 2020).
- SEBI 30 May 2012 exit policy: https://www.sebi.gov.in/sebi_data/attachdocs/1338376477669.pdf — framework for de-recognised/non-operational exchanges and exclusively listed companies.
- SEBI 29 December 2008 regional exchange exit guidelines: https://www.sebi.gov.in/legal/circulars/dec-2008/guidelines-in-respect-of-exit-option-to-regional-stock-exchanges_6994.html
- SEBI 2014 consolidated framework reference: https://www.sebi.gov.in/sebi_data/commondocs/dec-2024/RE_CHAPTER%206%20SE%20%20CC_1_p.pdf

### Current research-register implementation (13 December 2026)

- `regional-exchange-register.csv`: 24 exchange/reference entries seeded from SEBI's stock-exchange directory, SEBI's 1998 regional-area circular and NSE's official history. It includes regional exchanges, national exchanges and historically relevant other exchange categories. Status fields deliberately distinguish a SEBI exit reference from a verified issuer-specific delisting. Calcutta is not marked as exited: SEBI's directory lists it separately, while CSE's 30-Jul-2025 notice described its exit proposal as under process.
- `historical-listing-evidence.csv`: 4 issuer/exchange evidence rows. Two are issuer-reported historic Ahmedabad/Madras listings for Interactive Financial Services; one is a direct CSE company-database record for Maa Leafin & Capital (scrip 023476; initial listing 06-May-1996), cross-referenced to the CSE notice dated 23-Mar-2023 listing that scrip among 217 companies being delisted; one is CILSON Finance & Investment (CSE scrip 13069; initial listing 05-Aug-1995; 2014 database status SUSPENDED; included in the 2023 217-company notice). CILSON's CSE record gives CIN as NA, so its link to VFS-0014's MCA/SEBI candidate remains provisional. These are not fully reconstructed shareholder chains: effective delisting dates, identity continuity and individual security entitlement remain open where stated.
- Old Shares Problem Solver now captures an original/regional exchange and approximate original year, loads both registers and displays issuer-specific historical listing evidence, source links and gaps after an exact issuer/VARTA-ID match. If no record is found, it explicitly says that absence from the current index is not proof of no historical listing.
- The CSE's 23-Mar-2023 official notice identifies 217 company/scrip pairs under SCRR Rule 21(2)(b); VARTA has begun issuer-level matching from this notice rather than assuming all entries are linked to its 70-company cohort. Supporting linked registers now contain 15 issuer/security identifier records and 27 dated company-history event records. CSV structure was revalidated: all rows match their headers; no malformed field counts remain in the five checked registers.
- Current register sizes are seed-stage research counts, not national coverage or an exhaustive exchange archive.

### CSE 217-company notice ingestion and search integration (13 December 2026)

- Added `cse-2023-rule21b-delist.csv` containing all 217 company-name/CSE-scrip pairs transcribed from the Calcutta Stock Exchange notice CSE/LD/15801/2023 dated 23-Mar-2023, which states the companies were being delisted under SCRR Rule 21(2)(b).
- Each row preserves the original notice serial, exact published company name, CSE scrip, notice date, source URL and an explicit limitation statement. The notice's group-level basis must not be mistaken for a company-specific effective date, exit offer, valuation or shareholder entitlement.
- Old Shares Problem Solver now loads this 217-row register. If a company does not match the 70-company VARTA cohort but exactly matches a CSE notice name or scrip code, the tool shows the historical exchange record and its evidence limitations rather than returning only a no-match result.
- The 217 entries are an exchange notice index, not 217 verified legal-entity identities or recovered-investor cases. Each requires separate MCA/CIN/name-history, company-history, RTA/security and present-status research.

### Acceptance tests

- A search beginning with “Calcutta Stock Exchange + old company name + approximate year” can be recorded even when no NSE symbol or ISIN exists.
- A verified old exchange listing is displayed as its own dated evidence item and is not silently inferred from a modern listing.
- If the same issuer later appears on BSE/NSE, the linkage is shown only when legal-entity and security continuity evidence supports it.
- If the regional exchange exits, the tool distinguishes exchange exit from issuer delisting, company strike-off, liquidation and successor status.
- The timeline reaches the latest sourced company/security event and displays the last checked date; gaps remain visible.
- A negative search result states exactly which archives/registers and date ranges were checked.
- The investor receives a practical next-step route without entering holder personal data.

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

## Competitor intelligence — public website review (13 December 2026)

This is a desk review of publicly visible website claims and pages, not an independent audit of competitor databases, accuracy, customer numbers or service outcomes. Recheck before making commercial decisions.

### Direct and adjacent comparators

| Platform | Publicly described focus | Commercial / product observations | Implication for VARTA |
|---|---|---|---|
| IEPFA — https://www.iepf.gov.in/ | Official government search and claims route for unclaimed shares/dividends | Official source of record for eligible investor searches and claims; PIB states filing a claim with IEPFA is free | VARTA must complement, not imitate or charge for access to official claim filing. Link users to official services. |
| Recoversy — https://search.recoversy.in/ | Search portal for IEPF and physical/suspense shares | Public page claims coverage of 3,000+ listed/unlisted companies and 180+ crore unclaimed shares; it says data is aggregated from official and third-party providers | Strong direct comparator for searchable unclaimed-share discovery. VARTA should differentiate through issuer identity provenance, historical event chains and explicit evidence confidence, not unsupported coverage-size claims. |
| Share Samadhan — https://sharesamadhan.com/ | Broad lost/unclaimed investment recovery and advisory services | Public pricing page displays Basic/Premium/Gold registration prices of ₹1,499/₹1,699/₹1,999 and subscription validity of 1/2/3 years; the page also displays a promotional checkout amount, so prices need reconfirmation | Demonstrates a membership/advisory monetisation model. VARTA should test demand for research deliverables rather than copy the model. |
| PhysicalShare — https://physicalshare.in/ | Physical shares, IEPF, transmission, duplicate certificates, dematerialisation and related recovery paperwork | Promotes a free initial search, written fee proposal and end-to-end paperwork support | Strong service-led competitor. VARTA should provide transparent self-help and evidence reports, and avoid taking on regulated or case-specific execution without qualified partners. |
| Expertvuw — https://expertvuw.in/find-old-shares/ | Team-conducted searches for old/lost shares and written holding-status notes | Public page describes company/RTA/IEPF checks and a written note showing present company, holding location and next documents | Closest comparator for a written research finding. VARTA can make its research reproducible with source URLs, page/clause references, review dates and uncertainty labels. |
| Jeevantika — https://jeevantika.com/ | Historical unclaimed-share discovery reference | Mentioned in an Association of Registered Investment Advisers article as a place to search names for forgotten assets; current product coverage was not independently confirmed in this review | Treat as a historical lead, not a fully benchmarked active competitor. Recheck functionality before drawing conclusions. |

### Strategic conclusions

1. Do not position VARTA as the biggest unclaimed-share database. Recoversy already makes substantial scale claims, which have not been independently verified here.
2. Do not charge users to access or submit official IEPFA claims. The official route should remain clearly linked and distinguished from VARTA's optional research products.
3. Differentiate on the difficult upstream problem: reconstructing the correct historical legal issuer and security across spelling variants, name changes, CIN/ISIN transitions, exchange admission, suspension, delisting, mergers and corporate actions.
4. Make every result auditable: source URL, exact document/page/clause, retrieval date, evidence class, reviewer status and explicit unresolved gaps.
5. Build a public company-history layer from corporate-level sources only. Never turn investor-wise personal records into a public searchable database.
6. The best first paid pilot is a fixed-scope, source-cited issuer-history report or corporate-action research note, not a promise to recover an individual's shares.
7. Validate demand with a small number of prospective customers before committing to prices, subscriptions or API products.

### Evidence and caveats

- IEPFA/PIB: https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&id=156739&lang=1&reg=3 — PIB describes the IEPFA search facility and says there is no charge for filing an IEPF claim.
- Recoversy public search page: https://search.recoversy.in/ — company-count and unclaimed-share figures are platform-published claims, not independently verified metrics.
- Share Samadhan pricing page: https://sharesamadhan.com/price — displayed registration prices and validity are subject to promotions and should be checked again before quoting.
- PhysicalShare service page: https://physicalshare.in/ — service descriptions and process are provider-published claims.
- Expertvuw search page: https://expertvuw.in/find-old-shares/ — written-note process is provider-published.
- ARIA article mentioning Jeevantika: https://aria.org.in/beta/article/searchable-database-for-unclaimed-shares-needed/ — historical reference only.

## VARTA competitive advantage matrix and build priorities

This matrix is a strategic product assessment based on the public-facing competitor descriptions recorded above. “Not established” means the reviewed public pages did not demonstrate the capability; it does not prove the provider lacks it. Revalidate competitor capabilities periodically.

| Capability | IEPFA official portal | Recoversy | Share Samadhan | PhysicalShare | Expertvuw | VARTA target |
|---|---|---|---|---|---|---|
| Official IEPF claim route | Core | Guidance/search support | Assistance | Assistance | Research support | Link to official route; never impersonate it |
| Unclaimed-share discovery | Official search | Prominent searchable offering | Recovery-led | Search/assistance | Research-led | Issuer-level evidence index with explicit coverage denominator |
| Physical certificate support | Official process guidance | Publicly promoted | Assistance | Core service | Research support | Browser-local OCR, user confirmation and privacy-first checklist |
| Historical legal-entity identity graph | Not its main purpose | Not established | Not established | Not established | Not established | Core differentiator: aliases, CIN, predecessor/successor links with evidence |
| Historical exchange/security continuity | Not its main purpose | Not established | Not established | Not established | Not established | Separate legal issuer, security, exchange admission, ISIN and delisting facts |
| Delisted/suspended issuer history | Not its main purpose | Not established | Not established | Not established | Not established | Core research capability, primary-source first |
| Corporate-action share chain | Not its main purpose | Not established | Not established | Case assistance may cover | Not established | Chronological, source-gated calculator with explicit assumptions |
| Auditable source/page-level citations | Official records | Public page does not establish full provenance schema | Public page does not establish full provenance schema | Public page does not establish full provenance schema | Written research notes described | Mandatory source, page/clause, date, evidence class and reviewer status |
| Personal claim execution | Official authority process | Service model | Service model | Service model | Service model | Not a public platform function; refer regulated work to qualified providers |
| Institutional historical data/API | Not the main purpose | Not established | Not established | Not established | Not established | Long-term option only after rights, quality and coverage gates |

### Defensible advantage: five layers

1. **Issuer identity resolution:** Never collapse similar names without primary evidence; maintain alias, CIN, historic names and entity relationships separately.
2. **Security continuity:** Link issuer identity to BSE/NSE scrips, ISINs, security status, listing periods and delisting evidence only when supported.
3. **Event-sourced corporate history:** Store each name change, merger, demerger, bonus, split, suspension and delisting as a dated event with a source and confidence status.
4. **Transparent calculations:** Derive share quantities only from verified chronological events; show formulas, assumptions, fractional treatment and excluded unresolved events.
5. **Evidence provenance and correction trail:** Let users see what is known, unknown, conflicting and last reviewed; retain correction history and never imply completeness where coverage is partial.

### Prioritised product backlog

| Priority | Build item | Why it matters | Completion test |
|---|---|---|---|
| P0 | Evidence/provenance schema and coverage counters | Trust is the product's foundation | Every published record exposes source, date, status and denominator |
| P0 | Issuer identity graph and unresolved-alias queue | Prevents false matches and wrong recovery paths | Similar-name cases remain separate until primary evidence links them |
| P0 | Searchable IEPF issuer/form index | Core discovery utility | Search/filter counts reconcile to 75 issuer entries / 150 workqueue rows; verified filings are not conflated with annual-report statements |
| P0 | Company history tracker | Main differentiator | Each event has source, effective date, evidence class and unresolved fields |
| P1 | Corporate-action calculator | Useful shareholder research output | Test cases cover chronology, ratios, fractional entitlements, cash-in-lieu and excluded events |
| P1 | Privacy-first certificate scanner | Helps interpret old documents | OCR runs locally; candidate fields require human confirmation; no image upload/storage |
| P1 | Personalised claim roadmap | Converts research into actionable education | Supported pathways link to current official sources and clearly disclaim outcome guarantees |
| P1 | Mobile, accessibility and end-to-end QA | Essential for public trust and adoption | Latest commit passes automated checks and manual mobile workflows |
| P2 | Sample issuer-history report | First paid research product | Complete sample with primary sources, gaps, review date and independent QA |
| P2 | Customer discovery and paid pilot | Tests commercial demand | Documented interviews, pilot conversion, delivery time, feedback and economics |
| P3 | Institutional dashboard/API | Potential recurring revenue | Only after verified coverage, data-rights review, access controls, service levels and support model |

### What VARTA should not compete on

- Do not claim the largest database or national completeness until measured and independently supportable.
- Do not copy competitors' recovery promises, testimonials or pricing without evidence and legal review.
- Do not charge for official IEPFA filing access or suggest VARTA is a government portal.
- Do not expose personal investor names, folios, PAN/Aadhaar, bank details, signatures or investor-wise IEPF records.
- Do not mark an issuer or filing as absent merely because a web search or public dataset did not find it.
- Do not use a guessed CIN, ISIN or scrip code to join records.

### Management scorecard

Review monthly and publish a dated internal snapshot:
- 70-company cohort: issuer identity evidence status and unresolved entity joins.
- Annual reports: reviewed rows / 350, with source and page-level evidence.
- IEPF index: verified issuer/form rows / 150, separating restricted-access limitations from negative findings.
- Corporate events: verified / provisional / conflicting / date unresolved.
- Product quality: search correctness, calculator test pass rate, OCR confirmation rate, roadmap branch tests.
- Trust: percentage of published facts with complete provenance, correction turnaround, privacy/security incidents.
- Commercial validation: qualified enquiries, pilot customers, paid conversion, repeat demand, hours per deliverable and contribution margin.

**Strategic north star:** VARTA should become the most transparent and useful research layer for reconstructing the history of Indian listed companies and their securities—not another generic share-recovery agency.

## First commercial pilot assets — 13 December 2026

- Created a primary-source sample issuer-history report for VFS-0001 ACME SPINNERS LTD. at `data/forgotten-shareholders/commercial/sample-issuer-history-vfs-0001-acme-spinners.md`.
- The sample uses the SEBI 14-Sep-1999 notice, MCA-hosted company list and 2003 Parliamentary Standing Committee report. It labels exchange/security continuity, scrip/ISIN, delisting, RTA, IEPF filing history and personal entitlement as unverified/not assessed where primary evidence is absent.
- Created a fixed-scope pilot service description at `data/forgotten-shareholders/commercial/pilot-service-description.md`, including target customer segments, deliverables, engagement process, privacy safeguards and professional boundaries.
- These are internal/public-repository draft assets, not a launched paid service. No customer has been contacted, no fee has been validated, and no revenue has been earned or recorded.
- Next commercial gate: obtain independent factual review of the sample, then prepare a prospect list from publicly verifiable professional organisations and draft tailored outreach for user approval. Do not send outreach without explicit approval.
- GitHub commits: sample report `ba5f255a9fbea75e0f7085913c882a6d631f35db`; pilot service description `311fdcbb9dc331ea9f3a48f833c9806ebfb4dde5`.
- The two files were re-fetched from GitHub and verified. No workflow runs were returned for the latest commit at the time of checking; deployment and tests remain unconfirmed.

## First prospect research and outreach preparation — 13 December 2026

- Created `commercial/first-25-prospect-research-list.md` with 25 sourced targets: 10 Jaipur CA firms from ICAI's CA Connect directory, 8 investor/shareholder associations from SEBI's recognised investor-association directory, and 7 SEBI-listed RTA ecosystem participants.
- Each target is categorised as customer prospect, distribution prospect or industry/channel conversation. RTA firms are explicitly not assumed to be customers and may compete with parts of VARTA's offering.
- Created `commercial/first-outreach-drafts.md` with separate first-contact drafts for CA firms, investor associations and RTAs, plus one restrained follow-up draft.
- The first customer-acquisition sequence prioritises five Jaipur firms with listed corporate-law, forensic-accounting, insolvency or valuation capabilities, then five investor associations for free educational-resource discovery.
- No messages have been sent. No recipient has expressed interest. No customer, partnership, fee or revenue is confirmed. User approval is required before sending any outreach.
- Sources: ICAI CA Connect Jaipur directory; SEBI Recognised Investors Associations directory; SEBI Registered RTAs directory (page states registered intermediaries as at 12-Dec-2026).
- Both files were re-fetched from GitHub and verified. Latest outreach-draft commit `f08e3eca59c1b4d272d5a96bc1bc209dca3f3c37`; no workflow runs were returned for that commit at check time, so deployment/tests remain unconfirmed.

## Commercial model correction — free government service versus VARTA value (13 December 2026)

### Strategic decision

IEPFA is the official route for unclaimed-share/dividend searches and IEPF claims; the claim filing route is free. VARTA must not charge for access to IEPFA, MCA, exchange or other government services, or imply that paid assistance is required to submit IEPF-5. The official route remains the first destination for personal claim searches and filing.

VARTA's potential paid value is limited to independent research that goes beyond a basic government portal lookup: reconstructing complex historical legal-entity identity, security/scrip/ISIN continuity, listing/suspension/delisting evidence, successor relationships and verified corporate-action chains. Each result must be source-cited and expose unknowns. This is a hypothesis to validate, not proven customer demand.

### Free public layer

- Official IEPFA/MCA/BSE/NSE links and general claim-process education.
- Basic self-help checklists, fraud-prevention guidance and public issuer facts.
- Basic company-name and historical-event education where evidence is adequate.
- Evidence labels and explanations of unresolved records.

### Potential paid layer — only where customers confirm value

- Complex historical issuer dossiers.
- Source-cited corporate-action reconstruction notes.
- Professional archival research support for CA/CS practices and law firms.
- Institutional issuer datasets/API only after data rights, coverage, quality and support gates.

The buyer pays only if the research saves professional time, resolves a difficult historical identity/security question, or creates a usable audit trail. Never sell the impression that VARTA is needed for ordinary IEPF claims or that payment increases recovery chances.

### Revised customer discovery gate

1. Prioritise professional buyers (CA/CS practices and law firms) rather than individual shareholders seeking routine IEPF help.
2. Complete at least five genuine discovery conversations before investing in subscriptions or scaling outreach. Ask about recent real cases, research time, existing tools, missing evidence and budget authority.
3. Show the sample report and ask whether it would have helped with a real case; record concrete objections and no-interest responses.
4. Count only a paid pilot or explicit, scoped willingness to pay as commercial validation. Directory listings, compliments, clicks and downloads are not demand.
5. Quote only after checking scope, evidence availability, delivery time and unit economics. No standard price is validated.
6. Investor associations are free-education/referral channels unless they independently confirm a paid need. RTAs are industry feedback/channel contacts, not presumed buyers and may be competitors.

### Commercial guardrails

- Never charge for IEPFA/MCA/exchange access, government claim filing or standard self-help instructions.
- Never promise claim approval, recovery, ownership, entitlement, value or turnaround.
- Never request investor PAN/Aadhaar, folio, demat/client ID, bank data, signature, OTP, password or original certificate for the public-research pilot.
- No outreach is sent without explicit user approval.
- If five professional discovery conversations do not demonstrate a concrete paid need, revise the offer rather than disguising free government services as paid assistance.

### Current validation status

- Sample issuer-history report: prepared; ACME exchange/security continuity remains unresolved.
- 25-target prospect research list and outreach drafts: prepared, not sent.
- Discovery conversations: 0 confirmed.
- Paying customers: 0.
- Validated price: none.
- Actual revenue: ₹0.
- The revised pilot service description is saved at `commercial/pilot-service-description.md`.

**Strategic principle:** IEPFA handles the official claim route. VARTA may charge only for additional, demonstrably useful historical research — never for access to what the government provides free.

## Strategic product pivot — solve problems outside the IEPFA claim workflow (13 December 2026)

### Decision

VARTA must not be another IEPFA search page, IEPF-5 explainer, document checklist clone or catalogue of issuer reports. The central product should solve the investor's upstream problem:

**"I have old shares or an old investment record. What exactly happened to this company/security, which authority or institution is responsible now, and what is the correct next step?"**

IEPFA remains the official route when the shares/dividends have been transferred to the Fund. VARTA's role is to help users distinguish IEPF cases from cases that remain with the company/RTA, involve suspended or delisted securities, involve renamed/merged/successor issuers, or need a different official grievance/insolvency/company-law route.

### Evidence for the problem boundary

- IEPFA search and claim facilities are intended for unclaimed shares/dividends/deposits transferred to IEPF; VARTA must direct eligible users to IEPFA and never charge for government filing.
- SEBI's current SCORES FAQ says complaints against unlisted/delisted companies, struck-off or vanishing companies, liquidated/insolvency companies and other excluded categories cannot be handled through SCORES. It directs certain matters to MCA, insolvency authorities or the relevant stock exchange; complaints concerning IEPF-transferred assets are outside SEBI's SCORES jurisdiction.
- SEBI's investor FAQ explains that suspended shares cannot be traded through the exchange while suspended, and delisted shares are no longer exchange-traded. This creates a different problem from an IEPF claim.
- The records and processes are spread across IEPFA, MCA, BSE, NSE, SEBI SCORES, company/RTA disclosures and insolvency sources. VARTA's hypothesis is that investors need a reliable diagnostic and evidence-backed route map across these systems.

Sources:
- SEBI SCORES FAQ: https://scores.sebi.gov.in/faqs
- SEBI Common Queries of Investors: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2017/1485857440106.pdf
- IEPFA official portal: https://www.iepf.gov.in/
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html

### Proposed core product: VARTA Old Shares Problem Solver

Build a guided diagnostic that starts with a company/security situation, not a paid report. It should work without collecting or uploading investor personal identifiers.

1. **IEPFA transfer check route:** If the investor's shares/dividend are shown as transferred to IEPF, explain the official search and free claim route, link to IEPFA/MCA and stop short of acting as a paid filing agent.
2. **Still with company/RTA route:** If not transferred to IEPF, guide the user to verify the current issuer, RTA, unpaid dividend/suspense-account disclosures and the issuer's official process.
3. **Suspended security route:** Identify the exchange and security status from dated exchange evidence; explain that trading may not be available while suspended and route complaints to the relevant exchange where appropriate.
4. **Delisted security route:** Distinguish voluntary, compulsory and other delisting contexts; show official delisting order, dates, public shareholder process or unresolved evidence. Never imply that delisted shares automatically become worthless or guarantee a remedy.
5. **Renamed/merged/successor issuer route:** Reconstruct the legal entity and security continuity with CIN, ISIN, scrip, scheme/order and effective dates. Similar names alone must never create a match.
6. **Struck-off, vanishing, liquidation or insolvency route:** Explain that SCORES may not handle these categories and identify the relevant MCA, exchange, IBBI/insolvency or legal route based on verified facts.
7. **Lost/damaged certificate, deceased holder, transmission or name mismatch:** Provide official issuer/RTA/depository/SEBI process links and a neutral checklist. Do not collect personal documents or make entitlement decisions.
8. **Corporate-action reconstruction:** Where the identity and event terms are verified, calculate the possible share-quantity chain; show every event, formula, source and excluded uncertainty.

### Product principles and differentiator

- One guided path across fragmented official channels; do not pretend to replace any authority.
- Explain *why* a route applies, cite the official source and display last-checked date.
- Separate facts about the issuer/security from the investor's private ownership and entitlement.
- Provide explicit statuses: verified, provisional, conflicting, not found in searched sources, not reviewed.
- Inputs should stay in the browser wherever practical; no PAN, Aadhaar, folio, DP/client ID, bank data, signatures, OTPs, passwords or certificate uploads.
- Provide a free first-line diagnostic. Do not charge investors merely to learn which authority to approach.
- Any future paid offering must be optional, genuinely additional, and validated with actual users/professionals; no ACME-style report is presumed commercially viable.

### Commercial model — do not force a report business

1. **Free investor utility first:** The diagnostic and official next-step routing should be freely accessible.
2. **Professional workflow only if validated:** CA/CS/law firms may value bulk issuer-history research, evidence packs or workflow tools, but willingness to pay must be demonstrated through interviews and a live pilot.
3. **Potential B2B data product later:** Structured issuer/security event data may be licensed only after coverage, data rights, source provenance, QA and update cadence are established.
4. **No paid IEPF assistance:** Government services, official searches and IEPF-5 filing instructions remain free. VARTA must not imply payment improves claim outcomes.

### Validation gate before more commercial spending

- Interview at least five actual old-share investors with different case types (IEPFA-transferred, still with company/RTA, suspended/delisted, renamed/merged, deceased/lost certificate).
- Observe where each gets stuck, which official websites they tried, what information they could not reconcile and whether the VARTA diagnostic would give a materially clearer next step.
- Test the prototype with real, anonymised scenarios. Never request personal identifiers or original documents.
- Separately interview five CA/CS/legal professionals to assess whether a bulk issuer-history/evidence workflow saves measurable time.
- Do not count praise, page views or directory listings as validation. Record task completion, wrong-route rate, unresolved cases, time saved and repeat use.
- If the free diagnostic does not outperform simply sending users to IEPFA/official portals, redesign it before launch.
- If professional buyers do not confirm a paid use case, do not sell reports or build subscriptions.

### ACME sample report decision

Keep the ACME report only as an internal methodology demonstration of source provenance and honest uncertainty. It is not the flagship product, not proof of investor value and not evidence that customers will pay. Do not use it as the principal sales proposition. Build a complete scenario-led problem-solving demonstration instead.

**North-star test:** Can an investor with a difficult old-share problem identify the correct issuer/security history, responsible institution and next official step more accurately and with less confusion using VARTA than by visiting the official portals separately? If not, VARTA has not yet established a reason to exist.

## Expanded VARTA capability promise — beyond individual institutions (13 December 2026)

### Positioning

VARTA is not claiming that IEPFA, MCA, SEBI, BSE, NSE, depositories, companies or RTAs provide no investor guidance. SEBI Investor Support already guides investors on company status, name changes, RTA details, corporate actions and grievance routes. Each institution has its own legal mandate, records and procedures. VARTA's proposed differentiator is an investor-facing integrated investigation that connects the relevant records for one issuer/security problem, reconciles contradictions and maintains a transparent next-step roadmap.

### Capabilities VARTA should provide in addition to official portals

1. **Full issuer/security lineage graph:** historical legal names, CIN, scrip codes, ISINs, exchange listing periods, mergers, demergers, successor entities, delisting/suspension and security-class changes, with source-backed links and no name-only joins.
2. **Cross-source evidence reconciliation:** compare MCA, IEPFA, SEBI, BSE, NSE, NSDL/CDSL, company/RTA, annual reports, court and insolvency records; expose contradictory dates/identifiers and identify the missing primary record needed to resolve them.
3. **Asset-location diagnostic:** distinguish possible IEPF transfer, issuer unpaid-dividend account, unclaimed/suspense demat account, active RTA folio, depository, delisted/suspended issuer, insolvency/liquidation or unknown location. Never claim personal ownership/holding from issuer-level data.
4. **Corporate-action time machine:** reconstruct a verified chronological quantity chain across bonus, split, consolidation, rights, merger, demerger, fractional entitlements and cash-in-lieu. Show formulas, assumptions, sources and excluded unresolved events.
5. **Privacy-first certificate decoder:** browser-local OCR and human review for candidate issuer, folio/certificate number, share count and face value. No server upload or storage; OCR is not proof of authenticity, ownership or entitlement.
6. **Case-specific official route builder:** distinguish IEPF, issuer/RTA, suspense accounts, duplicate/reissue, transmission, name/signature mismatch, dematerialisation, delisting, struck-off, vanishing, liquidation and insolvency scenarios. Provide the correct official authority, current instructions, prerequisites and links.
7. **Evidence-backed grievance preparation:** build a dated chronology, issuer/security identity summary, public evidence index, unresolved question list and draft complaint/letter for user review. Never submit it, represent the user or promise resolution.
8. **Issuer change watch:** track public notices for RTA appointments, unpaid dividend/suspense disclosures, corporate actions, delisting/suspension, insolvency developments and procedural changes. Display exact coverage denominator and last-checked date.
9. **Jurisdiction and dead-end explanation:** explain why a matter is outside IEPFA/SCORES or another body's remit and show the alternative route in official guidance; never invent a remedy.
10. **Multilingual guided explanations:** plain-language Hindi and English initially, with further Indian languages after factual/legal review.

### Official-process updates to reflect in the product

- MCA's IEPF FAQ describes IEPF-2 (unclaimed/unpaid amounts), IEPF-4 (shares transferred and related information) and IEPF-5 (claim application). Personal investor-level searches must remain on official MCA/IEPFA services; no investor-wise data is copied into the public VARTA index.
- SEBI Investor FAQ (January 2026) lists RTA/issuer services including duplicate securities, suspense-account claims, transmission, transposition, splitting/consolidation and release of corporate benefits.
- SEBI's January 2026 announcement says the direct-credit process for specified investor-service requests replaces the earlier Letter of Confirmation flow from 2 April 2026. VARTA must use the current process and date its guidance.
- SEBI Investor Support already offers guidance on issuer status, name changes, RTA details, corporate actions, complaint routes and other regulators. VARTA must not claim these topics are entirely absent from existing support.

### What VARTA can and cannot do

**Can do:** organise public evidence, connect issuer/security records, identify discrepancies, calculate verified corporate actions, explain route options, prepare draft correspondence, create private local checklists and monitor public notices.

**Cannot do:** compel an institution/company/RTA to respond, access restricted investor-wise filings, authenticate an original certificate, determine beneficial ownership or legal entitlement, adjudicate disputes, provide legal representation, file claims on a user's behalf or guarantee recovery.

### Product acceptance tests

- Given an old company name, the user can see all verified aliases and security links, with unverified links clearly separated.
- Given conflicting CIN/scrip/ISIN/date records, VARTA shows the conflict and the source needed to resolve it; it never silently chooses one.
- Given a problem category, VARTA routes the user to the right official process and explains why, with current links and last-checked date.
- Given verified corporate actions, the calculator produces a reproducible quantity chain and excludes unresolved events.
- Certificate OCR runs locally; no image or personal identifier is sent to the server.
- The grievance pack contains facts, evidence and questions but no legal conclusions or fabricated allegations.
- Change alerts disclose which issuers/sources are actually monitored and when last checked.
- Every page distinguishes official facts, VARTA analysis, user-entered information and unknowns.

### Website update

The public `forgotten-shareholders.html` page now includes the section “One connected investigation for problems that cross institutions”, a nine-capability explanation, a problem-to-route table, implementation requirements and explicit boundaries. The section acknowledges that SEBI already provides investor guidance and defines VARTA's differentiator as joined evidence and case-specific analysis.

### Sources

- SEBI Investor Support: https://investor.sebi.gov.in/Investor-support.html
- SEBI SCORES FAQ: https://scores.sebi.gov.in/faqs
- SEBI Investor FAQ (Jan 2026): https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- SEBI direct-credit process update (effective 2-Apr-2026): https://www.sebi.gov.in/web/?file=https%3A%2F%2Fwww.sebi.gov.in%2Fsebi_data%2Fattachdocs%2Fjan-2026%2F1769778787692.pdf

**North star:** VARTA is successful only when it can take a confusing old-share problem, reconstruct the evidence across institutions, explain what is known and unknown, and guide the investor to the correct official next step more clearly than disconnected portal visits.


### CSE issuer-profile reconciliation update (13 December 2026)

- Rechecked the official CSE listed-company profile and current CSE company database for CILSON Finance & Investment Ltd. The CSE profile for scrip 13069 records initial listing on 05-Aug-1995, trading status **SUSPENDED**, CIN **NA**, and registered office **E 2/3 Malviya Nagar, New Delhi 110017**. The current CSE company database entry (scrip 013069) labels the company **De-listed**. The 23-Mar-2023 Rule 21(2)(b) notice separately includes scrip 13069 at serial 35.
- These status labels are preserved as distinct source observations; they are not treated as a proven individual effective delisting date. The CSE record does not establish the issuer's CIN. The candidate VFS-0014 CIN/legal entity remains provisional pending MCA historical name/CIN/address records.
- Maa Leafin & Capital Ltd remains supported by CSE database scrip 023476, initial listing 06-May-1996 and database status De-listed, with the same scrip included at serial 103 of the 2023 notice. The notice alone does not prove the effective delisting date, exit price or any holder's entitlement.
- Updated `historical-listing-evidence.csv` HLE-0004 to add the current CSE database source and explicitly record the CILSON status discrepancy. The register still contains 4 issuer/exchange evidence rows; this is a quality/reconciliation update, not a new issuer-history completion.

Primary CSE sources:
- CILSON listed-company profile: https://www.cse-india.com/listi/company/420
- CSE company database (CILSON and adjacent entries): https://www.cse-india.com/listi/database/410
- Maa Leafin database entry: https://www.cse-india.com/listi/database/1220
- 217-company notice: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf

### Expanded issuer register — ACE Laboratories (13 December 2026)

- Added `VFS-0071` for **A C E LABORATORIES LTD**, CSE scrip `11064`, as an exchange-evidence lead beyond the original 70-issuer starter cohort.
- CSE's 2014 listed-company disclosure page records initial listing **21-Oct-1993** and trading status **SUSPENDED**; the current CSE company database records listing **19-Oct-1993** and status **De-listed**. The 23-Mar-2023 Rule 21(2)(b) notice includes the same exact name and scrip at serial 1.
- The two-day listing-date difference and status labels are preserved as source conflicts. CSE profile shows CIN NA. No CIN, operative individual delisting date, successor/ISIN, current legal status or holder entitlement is inferred.
- Updated issuer verification, historical listing evidence and security-history registers. The original annual-report coverage remains 350 periods across the original 70-company cohort; this new issuer is not counted as an annual report review.
