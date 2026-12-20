# Individual Wealth Finder — initial gap audit
**Repository:** ashubagri/Varta  
**Audit date:** 20 December 2026 (IST)  
**Base main:** 3ab611f9d978a785239532a3ffafeefb5ebf918b

## User need
An individual wants to discover possible forgotten shares or unclaimed dividends across Indian companies using their own name, name variants, father's/husband's name, old address, company clues, physical certificate or folio clues.

## Existing components inspected
- `forgotten-shareholders.html`: public-interest entry page and links to existing tools.
- `iepf-filing-index.html`: original 70-company starter cohort plus 5 supplemental issuer entries / 150 issuer-form rows. It explicitly says personal investor records remain on official MCA services; its displayed count says zero original MCA form receipts independently verified; issuer annual-report disclosures are recorded separately.
- `old-shares-problem-solver.html`: browser-side diagnostic with no personal details; routes users to official institutions. It is not an individual holdings search.
- `investor-entitlement-checker.html`: browser-local reconstruction worksheet; it searches public issuer datasets, not personal investor records.
- Public CSVs inspected: `issuer-dividend-disclosures.csv`, `corporate-action-history.csv`, `company-name-successor-events.csv`, and `iepf-issuer-filing-index.csv`. Their rows are issuer/company-level evidence, not a national investor-wise register.
- `forgotten-shareholders-product-blueprint.md`: explicitly prohibits a public people-search engine for PAN, Aadhaar, folio/DP identifiers, addresses, bank details, signatures and family/ancestor names; directs personal searches to authenticated official channels.
- `mvp-acceptance-matrix.md`: existing tools still have open full end-to-end, mobile, accessibility and error-state acceptance work.

## Gap conclusion
**The requested end-to-end personal wealth discovery feature did not exist on the audited main branch.** Existing tools organise an investigation and search issuer-level records, but do not discover an individual's personal folios or shares across all companies.

## Data-access boundary
1. MCA/IEPFA offers official personal search and company-filed IEPF services; some investor-level data is restricted, authenticated or presented through portal workflows.
2. VARTA may index lawfully public issuer-level disclosures and source links with provenance.
3. VARTA must not bypass CAPTCHA/login/access controls, republish investor-wise attachments, or imply a public dataset is complete.
4. Name/family/address clues must not be sent to public VARTA endpoints, query strings, analytics, logs or public repositories.
5. Any future server-side personal-data matching requires a separate lawful basis, consent, threat model, encryption, access control, retention/deletion and independent privacy review.

## First implementation delivered on feature branch
- Added `individual-wealth-finder.html`, a mobile-friendly entry flow.
- Personal clue fields remain tab-local, are not persisted and are not transmitted to VARTA.
- Company clue searches four existing public issuer-level CSV registers.
- Results are labelled issuer-level only and link to source/official services.
- Personal name/family-name search is handed off to MCA/IEPFA/issuer/RTA official services; no private match is fabricated.

## Remaining work before acceptance
- Verify official portal field names, search modes and current user journey from primary sources; do not assume undocumented query parameters.
- Expand public issuer evidence coverage with denominators, freshness and deduplication; avoid claiming national coverage until measured.
- Add reviewed matching rules for issuer aliases/CIN/ISIN and explain false-positive handling.
- Add automated synthetic browser tests for all result categories, duplicate/common names, family-name distinction, joint/deceased holders, no-result and CSV-fetch failure.
- Run privacy/network inspection to prove personal clues are not transmitted, persisted, placed in URLs or included in telemetry.
- Add Hindi/Marwari help content and accessible mobile/manual acceptance.
- Update site navigation, run CI, deploy Pages, and verify live URLs.
- Publish a completion report only when every acceptance gate in the automation prompt is met.

## Open risks
- Current public data coverage is sparse and incomplete; an empty result is not evidence of no assets.
- Company name alone may match multiple legal entities; CIN/ISIN and source evidence must disambiguate.
- No access to private issuer/RTA/depository accounts is implemented or claimed.


## Official personal-search route verified on 20 December 2026
- MCA's current IEPF-related services page explicitly lists “Search Unclaimed/ Unpaid Amount and Shares” alongside IEPF-2, IEPF-4 and IEPF-5.
- MCA21 online help documents investor-wise search fields: Investor Name, Father/Husband Name, Folio Number and DP ID–Client ID–Account Number; documented combinations include Investor Name + Father/Husband Name or Folio Number.
- The finder now directs users to this official MCA search and instructs them to enter personal identifiers only on MCA, not VARTA. The IEPFA and issuer/RTA routes remain supplementary.
- Primary sources checked: MCA IEPF-related services page; MCA21 Application Online Help, Investor Services section; MCA public-interest search-facility notice.

## Measured public-register coverage on 20 December 2026
Counts are the repository snapshot inspected on this date; they are not a national coverage claim.

| Public register | Rows | Distinct issuer/name entries | Evidence note |
|---|---:|---:|---|
| Unpaid-dividend disclosures | 30 | 15 issuer names | Mix of primary exchange/issuer disclosures and annual-report evidence; each row has its own evidence class and review note. |
| Corporate-action history | 7 | 6 issuer names | Small curated sample; some actions still require additional old-ISIN/holder-level verification. |
| Company-name/successor events | 2 | 2 old legal names | Both are identity leads; legal/effective-date or ISIN continuity caveats remain on the rows. |
| IEPF issuer filing workqueue | 150 | 75 issuer names | Exactly two form rows per issuer entry (70 starter-cohort issuers plus 5 supplemental evidence issuers); all 150 remain unverified as original MCA filing receipts. |

The current indexed public sample therefore covers 15 issuer names in dividend disclosures, 6 in corporate actions, 2 old-name events and 70 in the IEPF starter workqueue (overlap between sets is not deduplicated here). This is a small research sample, not nationwide individual-wealth discovery. The IEPF-2/IEPF-4 workqueue is not evidence that those companies have a verified filing or any named claimant record.
