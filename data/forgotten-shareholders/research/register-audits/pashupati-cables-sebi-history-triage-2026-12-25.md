# Pashupati Cables — primary SEBI historical-context triage

**Review date:** 25 December 2026 (Asia/Kolkata)  
**Base main SHA:** `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
**Research branch:** `research/pashupati-sebi-history-triage-2026-12-25`  
**VARTA ID:** VFS-0045

## Primary sources

1. **SEBI WTM/RKA/CFD/151/2016, Order in the matter of Vanishing Companies**  
   https://www.sebi.gov.in/sebi_data/attachdocs/1477050739633.pdf#page=8  
   - Printed page 8 / PDF text around paragraphs 5(VI) and 9(i).
   - Paragraph 5(VI) records the company's submission that BSE had delisted Pashupati Cables Limited effective 15-Mar-1999 and that the company filed annual returns with RoC through FY ended 31-Mar-2014.
   - Paragraph 9(i) records Western Regional Task Force minutes dated 22-Jul-2016 stating that Pashupati Cables Limited was traceable and active and had filed annual returns and balance sheets through FY ended 31-Mar-2015.
   - This is a SEBI regulatory order reciting company submissions and task-force minutes. It is **not** the original BSE delisting order, a certified MCA filing receipt, a current listing-status extract or an annual report.

2. **MCA Company Master Data catalogue**  
   https://data.gov.in/catalog/company-master-data  
   The current main identity-evidence row records the exact-name candidate PASHUPATI CABLES LTD., CIN U31300MH1994PLC076819, status Active / listing status Unlisted, incorporation 25-Feb-1994, ROC Mumbai. The underlying OGD data vintage is older than the current review date; catalogue refresh date must not be confused with underlying company-data vintage.

3. **MCA 1994 company-registration list**  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf  
   Records the exact name, CIN U31300MH1994PLC076819 and incorporation date 25-Feb-1994.

## Evidence interpretation

- Exact issuer-name appearance in the SEBI order is a historical name-level link.
- MCA OGD and the MCA 1994 registration list support the legal-entity candidate and CIN.
- The SEBI order does not state the CIN, BSE scrip code or ISIN. The connection between the historical SEBI-notice issuer and the MCA CIN candidate is therefore **not yet a fully proven security/legal-entity continuity chain**.
- The reported 15-Mar-1999 BSE delisting date is recorded as a statement reproduced in the SEBI order, not as a directly reviewed operative BSE order.
- The 2016 “traceable and active” observation and filings through FY2014-15 are historical statements only. They do not establish present status or filings after FY2014-15.
- No annual report for FY2021-22 through FY2025-26 was located or reviewed in this batch. Those five issuer-year rows remain **Not yet checked** with blank document URLs.
- No current RTA appointment, IEPF-2 receipt, IEPF-4 filing or individual entitlement was verified.

## Register change

Updated the existing VFS-0045 row in `data/forgotten-shareholders/issuer-identity-evidence.csv` to add the official SEBI order as a third primary source, clarify the historical evidence and preserve the unresolved CIN/security continuity.

No annual-report status, document URL, filing date or RTA status was changed. No row count was added. No personal investor data was accessed or copied.

## Next verification

1. Obtain the original BSE delisting order/security master for the reported 15-Mar-1999 event.
2. Obtain certified MCA name/CIN/registered-office history sufficient to link the SEBI-notice issuer to CIN U31300MH1994PLC076819.
3. Search official issuer/exchange sources for FY2021-22 to FY2025-26 annual reports; if unavailable, record the lawful access blocker without treating it as non-filing.
4. Establish current RTA only from a current issuer or exchange appointment disclosure.
5. Keep IEPF-2/IEPF-4 status unresolved until original issuer-specific filing evidence is captured.

## Safety

Issuer-level public evidence only. No investor-wise IEPF-4 material, names, addresses, folios, DP/client identifiers, PAN/Aadhaar, bank details, signatures, claims, emails, registrar contact, CAPTCHA/login bypass or undocumented scraping.
