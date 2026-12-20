# Individual Wealth Finder — Release 3 acceptance gap audit

**Audit date:** 2026-12-20  
**Repository baseline:** `b9ee7642edd1b89f3e3411b47f1fb578364c14a1`  
**Scope:** Individual Wealth Finder only. This is an acceptance audit, not a completion declaration.

## Current implementation observed on main

- Entry point: `forgotten-shareholders.html` links to `individual-wealth-finder.html`; the feature is also present in the primary navigation.
- Finder page: `individual-wealth-finder.html` provides browser-tab-only optional clues and loads five public CSV registers: issuer dividend disclosures, corporate-action history, company-name/successor events, IEPF issuer filing index, and issuer alias evidence.
- Search behaviour: the public-register query uses the company clue. Holder name, father/husband name and former address are not sent to those registers and are not matched against investor-level data. This limitation is disclosed in the UI.
- Result cards identify issuer-level records, source links, reported aggregate amount where present, dates/status and limitations. They expressly state that issuer-level evidence does not establish personal ownership.
- Clear action removes entered values and result content from the page. No URL query construction, localStorage/sessionStorage, beacon or XHR use was found in the inspected page. The public CSV fetches are expected and contain issuer-level research only.
- Official hand-offs currently link to MCA IEPF-related services, IEPFA, NSDL and CDSL.

## Public evidence coverage snapshot

The merged Release 3 PR #123 and follow-on PR #124 descriptions report the following register counts. These are register/workqueue counts, not a nationwide count of verified investor matches.

| Register | Reported count | Interpretation |
|---|---:|---|
| Issuer dividend disclosures | 46 records / 24 issuer names | Issuer-level disclosure evidence; not individual entitlement |
| Public IEPF disclosure history | 23 rows | Public issuer disclosure history; not a complete investor register |
| IEPF issuer/form workqueue | 164 rows / 82 issuer IDs | Research rows for IEPF-2/IEPF-4; not 164 independently verified original MCA filings |
| Unique issuer master IDs | 136 | Issuer research records; not all Indian issuers |
| Alias evidence | 13 records | Candidate historical-name relationships, with evidence status retained |
| Company-name history events | 10 | Dated/partially dated events; some dates are not exact |
| Original MCA IEPF form rows independently verified in the PR #124 batch | 0 | Must not be described as verified filings |

Supplemental issuer records include ACC, Birla Corporation and Infosys. Their annual-report statements are issuer-level evidence. A due date is not proof of completed transfer; a cumulative dividend amount is not period-specific; an IEPF-held year-end share balance is not the year's transfer count.

## Matching and false-positive controls observed

- Unicode and punctuation normalization, legal-suffix normalization, alias evidence and former-name/successor events are used for company-clue discovery.
- Private Limited versus Limited boundary is tested to reduce a known false-positive class.
- Ambiguous historical-name matches are described as discovery clues, not legal identity or ISIN continuity.
- Personal clues remain browser-local and are not matched against private investor records.

## Acceptance gaps still open

1. **Coverage disclosure:** publish a live, reproducible per-register count and source-vintage panel in the Finder itself, with a clear denominator where a denominator exists. Do not call 136 issuer IDs nationwide coverage.
2. **Personal clue workflow:** name variants, father's/husband's name, old address and joint-holder clues are currently collected locally but not used by the public issuer matcher. Keep them local and explain the exact official search combinations the person can try; do not claim they were searched.
3. **Official IEPFA route:** verify the current official investor search entry point and distinguish it from MCA issuer/company e-filing services. Do not imply an investor can use a company filing route as an investor search.
4. **Demat route:** add explicit own-account NSDL/CDSL/DP statement and service-request instructions; never ask for credentials or DP identifiers in VARTA.
5. **Result taxonomy:** make issuer-held unpaid dividend, IEPF-transferred amount, IEPF-transferred shares, suspense account, physical certificate lead and demat hand-off visually distinct.
6. **Evidence detail:** show source publisher, title, publication date, retrieval date, source row/page, evidence class, vintage and unresolved conflict on every candidate.
7. **Deceased/joint holders:** add separate guidance for joint-holder operation and legal-heir/succession documentation using source-dated official instructions.
8. **Privacy tests:** confirm no personal clue appears in URLs, browser history links, network requests, console logs, analytics, referrers or public artifacts. Existing page inspection is not a substitute for full browser automation.
9. **Accessibility and responsive tests:** require keyboard/screen-reader checks and 360, 390 and 768px layouts on the deployed page, including loading, fetch failure, empty and clear states.
10. **Live deployment:** independently verify Finder and Forgotten Shareholders URLs after the latest Pages deployment. The web page fetch attempt in this audit environment returned an accessibility error, so live HTTP/mobile/desktop acceptance is not claimed here.

## Official routes and source notes

Sources checked on 2026-12-20:

- MCA, **IEPF related services**: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, Search Unclaimed/Unpaid Amount and Nodal Officer details. This is the MCA service directory; do not conflate company filing functions with investor search.
- MCA, **IEPF FAQ**: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — distinguishes IEPF form purposes and describes IEPF-4 investor-wise attachments in the company filing workflow.
- IEPFA official website: https://www.iepf.gov.in/content/iepf/global/master/Home/Home.html — official investor portal entry point; personal search must remain on the official service and may require registration/login.
- PIB, **Dividends and Shares – IEPFA Portal**: https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&id=156739&lang=1&reg=3 — describes search by PAN, name or company name with demat/folio clue and the seven-year transfer context. Retrieval: 2026-12-20.
- NSDL, **Investor's Guide to Claim Unclaimed Shares & Unpaid Dividends**: https://nsdl.com/an-investors-guide-to-claim-unclaimed-shares-and-dividends — investor education and official verification route. Retrieval: 2026-12-20.
- CDSL, **Investor Guide to IEPFA**: https://www.cdslindia.com/downloads/CDSL%20Investor%20Guide%20to%20IEPFA%20Sep%202025.pdf — dated September 2025. Retrieval: 2026-12-20.

The MCA legacy help PDF describes name/father-husband and folio search combinations, but it is dated/legacy guidance and should not override the current portal interface. Do not state that the current portal accepts a particular combination unless confirmed on the current official service.

## Privacy boundary

VARTA public GitHub contains issuer-level source material and synthetic tests only. Do not add names of actual holders, family names, former personal addresses, folios, certificate numbers, distinctive-number ranges, PAN/Aadhaar, DP IDs, signatures, bank data, investor-wise IEPF rows or private documents. No personal investor query should be transmitted to a VARTA server, written to public logs/analytics, or encoded in a URL.

No server-side personal-data feature is approved by this audit. Before any such feature is enabled, a threat model, consent, encryption/key management, access control, retention/deletion, audit and incident response review are mandatory.

## Current acceptance decision

**Not accepted as complete.** The public issuer-level finder is deployed on main and its main-push VARTA site checks and GitLab mirror are successful. However, current public dataset coverage is partial, the personal clues are not searched by VARTA, and independent live-page/mobile/browser acceptance evidence is incomplete.

**Next action:** finish the source-dated official-route and coverage disclosures inside the Finder, then run the complete browser/privacy/accessibility suite against the deployed page. Do not resume any unrelated VARTA work until all acceptance criteria pass.
