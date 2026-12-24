# Issuer identity and annual-report triage — batch 06

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Branch: `research/issuer-annual-report-acceleration-batch-06-2026-12-24`

## Scope

Rapid multi-issuer pass for VFS-0016 to VFS-0020. Four records (VFS-0016, VFS-0017, VFS-0019, VFS-0020) gained source-backed identity/status observations. VFS-0018 was deliberately left untouched because its separate lineage and annual-report work is already proposed in PR #135.

This is an issuer-identity triage, not a completed annual-report audit. No new annual-report PDF or original issuer-specific IEPF-2/IEPF-4 receipt was retrieved in this batch. All annual-report year rows remain at their existing status; no missing URL was fabricated.

## Findings

### VFS-0016 — CAREWELL HYGIENE PRODUCTS LTD.

- MCA's official list of entities registered in 1987 records CAREWELL HYGIENE PRODUCTS LIMITED, CIN L17301CH1987PLC007627, incorporated 26-Aug-1987: https://www.mca.gov.in/Ministry/pdf/llpreg_1987.pdf#page=179
- SEBI Investor portal's Northern Region vanishing-companies list records Carewell Hygiene Products Ltd, Chandigarh address and matching incorporation date: https://investor.sebi.gov.in/pdf/Northern-Region.pdf#page=1
- A secondary corporate profile reports last AGM 30-Mar-2003 and last balance-sheet filing 30-Sep-1999; this is a research lead only, not primary proof of current legal status or absence of assets: https://www.zaubacorp.com/CAREWELL-HYGIENE-PRODUCTS-LIMITED-L17301CH1987PLC007627
- Status: Partial. Current status, current RTA, successor security and claim route remain unverified.

### VFS-0017 — DIGITAL LEASING & FINANCE LTD.

- SEBI's alphabetical ISIN directory explicitly records HARBOR NETWORK SYSTEMS LTD. (formerly DIGITAL LEASING AND FINANCE LTD) and ISIN INE594601010 as ACTIVE: https://www.sebi.gov.in/isin/isin_h.html
- MCA's company list records HARBOR NETWORK SYSTEMS LIMITED with CIN L99999MH1992PLC068111: https://www.mca.gov.in/LLP/dca/EES_Companies_List/CompanyListG_L.pdf#page=93
- This is a strong former/current name and CIN/ISIN bridge. SEBI's ACTIVE ISIN field does not establish current exchange trading, transferability, continuous security history, current RTA or an investor's entitlement.
- Status: Partial.

### VFS-0019 — EFCON SECURITIES LTD.

- MCA's official 1994 incorporation list records EFCON SECURITIES LIMITED, CIN L67120GJ1994PLC021494: https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=108
- CSE's company database lists scrip 015029 and status Under Liquidation: https://www.cse-india.com/listi/database/590
- SEBI's alphabetical ISIN directory separately lists ISIN INE544701019 as ACTIVE: https://www.sebi.gov.in/isin/isin_e.html
- Preserve the status conflict as separate observations: an ACTIVE ISIN is not proof of current trading or that liquidation has ended. No current RTA or operative liquidation order retrieved.
- Status: Conflict.

### VFS-0020 — ESSKAY TELECOM

- CSE's company database lists ETL INFRASTRUCTURE FINANCE LIMITED, scrip 015062, listed 19-Feb-1996, trading status Suspended: https://www.cse-india.com/listi/database/610
- FIU India's Feb-2026 non-compliant NBFC list records Esskay Telecom Ltd (name as per MCA: ETL Infrastructure Finance Limited), CIN U32204WB1993PLC060443, Kolkata address: https://fiuindia.gov.in/pdfs/downloads/NonCompliantNBFC28022026.pdf#page=69
- A secondary transcription of RBI's register reports the RBI certificate of registration cancelled; the primary RBI cancellation order was not retrieved: https://www.buckinghamcapitalconsulting.com/register/in/etl-infrastructure-finance-limited-formerly-esskay-telecom-ltd
- Status: Partial. CSE suspension is recorded; current RTA and claim route remain unverified.

## Annual-report retrieval outcome

No issuer-hosted or exchange-hosted annual-report PDF was authenticated for VFS-0016, VFS-0017, VFS-0019 or VFS-0020 in this short pass. Carewell's secondary profile indicates historic filing activity only through 1999; this does not prove that later reports do not exist. For the others, annual-report retrieval and issuer-specific IEPF-2/IEPF-4 receipt checks remain open. Do not convert a search failure into a "not filed" conclusion.

## Files and controls

- Updated only four corresponding rows in `issuer-rta-contact-directory.csv`.
- Did not alter VFS-0018 or annual-report coverage rows.
- No RTA contact details were invented.
- No investor personal data, credentials, package, model or API was used.
- No main write, merge or deployment.

## Next steps

1. Obtain MCA public-document filings for the relevant CINs where legally accessible; record login/paywall/access restrictions distinctly.
2. For EFCON, obtain operative liquidation order and liquidator/claim route; reconcile the CSE status with SEBI ISIN evidence.
3. For ETL, retrieve RBI's primary cancellation record and identify any liquidator/claim route; verify RTA history separately.
4. Retrieve archived issuer/exchange annual reports only when a primary URL and financial year can be confirmed.
5. Continue the annual-report queue independently of the issuer identity queue; do not mark an annual report reviewed without reading the report's relevant sections.
