# Official-source observation — SEBI ISIN directory and MCA master-data route

**Observed:** 22 December 2026 (IST)  
**Repository baseline:** `b9756ca45c323264635669b12be3f819b1099433`  
**Scope:** Individual Wealth Finder source-provenance and issuer/security lineage only.  
**Method:** Public pages retrieved without authentication, CAPTCHA bypass or personal investor identifiers.

## SEBI public ISIN directory

- Directory landing page: https://www.sebi.gov.in/isin/isin.html
- Alphabet I page: https://www.sebi.gov.in/isin/isin_i.html
- Publisher: Securities and Exchange Board of India (SEBI).
- Page observation date: 22-Dec-2026.
- Observed record: **IB INFOTECH ENTERPRISES LTD (formerly INDIAN BEVERAGES LIMITED)**; security type equity fully paid-up; ISIN **INE162901016**; status **ACTIVE**; separate **Demat ISIN INE678B01013**.
- This confirms that the public SEBI directory currently displays the issuer/security fields recorded in VARTA's IB Infotech security-history candidate. It does not establish a predecessor ISIN, an old certificate conversion, a holder balance or entitlement. The Demat ISIN field must not be relabelled as a predecessor ISIN.
- SEBI directory search result: https://www.sebi.gov.in/isin/isin_i.html
- Supporting historical legal-name source already recorded in VARTA: SEBI 2013 Detailed Public Statement, https://www.sebi.gov.in/sebi_data/commondocs/IBinfotech-dps_p.pdf#page=1

The same live alphabet-I page contains distinct entries for Infosys Technologies Limited FV Rs.10 (INE497001011; separate Demat ISIN INE009A01013), Infosys Technologies Limited FV Rs.5 (INE666001016), and Infosys Limited current equity (INE009A01021 is supported by separate issuer/exchange filings). The directory's co-presence does **not** prove a lifecycle bridge between these ISINs. Keep all three security records distinct until NSDL/CDSL lifecycle and corporate-action evidence establishes the relationship.

## MCA company master-data route

- Current public master-data search page: https://www.mca.gov.in/content/mca/global/hi/mca/master-data/MDS.html
- Publisher: Ministry of Corporate Affairs (MCA), Government of India.
- Page observation date: 22-Dec-2026.
- The page exposes company/LLP search by name or CIN/FCRN/LLPIN/FLLPIN, with ROC/state filters. It is an interactive official verification route, not a downloadable nationwide historical investor register.
- MCA help documentation explains that company master data is based on eForms filed by the company and is viewed through MCA master-data services: https://www.mca.gov.in/Ministry/pdf/MCAV2Release2_Help.pdf#page=24
- For disputed CIN prefix, former name or registered-office history, obtain the relevant official current master result and certified historical filings. Do not use a third-party profile as the deciding evidence.

## Provenance classification

| Source | Publisher | Retrieval date | What it supports | What it does not support |
|---|---|---|---|---|
| SEBI ISIN directory, I page | SEBI | 22-Dec-2026 | Current public issuer/security/ISIN/Demat-ISIN row observations | Predecessor-successor continuity or holder entitlement |
| MCA master-data search page | MCA | 22-Dec-2026 | Official name/CIN lookup route | Bulk nationwide historical identity graph or investor-wise holdings |
| MCA master-data help PDF, p.24 | MCA | 22-Dec-2026 | Master data is based on company-filed eForms and accessed through MCA services | Independent proof that every historical record is complete/current |

## Acceptance impact

This observation refreshes two official verification endpoints and records the currently visible SEBI ISIN rows. It does not close the known Infosys lifecycle gap, the Suven/Cohance CIN conflict, the ACC former-name conflict, or the 39-register row-level provenance/freshness requirement. No unique issuer count is inferred from mixed CSV rows. No private investor information was accessed or added.


## SEBI investor FAQ — authoritative route cross-check

- Document: SEBI Investor FAQ, Chapter VIII — Miscellaneous, January 2026 PDF, page 43.
- Publisher: Securities and Exchange Board of India.
- URL: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf#page=43
- Retrieved: 22-Dec-2026.
- The FAQ directs investors to BSE/NSE corporate-action and company-directory pages for dividend, annual-report, company and RTA details, and to MCA Master Data for company details. It separately describes checking listing status through exchange sources.
- This provides a regulator-published verification-route cross-check for the Finder's official hand-offs. It does not establish any individual's shareholding, dividend entitlement or completeness of a public issuer register.
- The FAQ is dated January 2026; the 22-Dec-2026 date is the retrieval date, not the document publication date.

This strengthens the provenance for the Finder's guidance routes. It does not close row-level register provenance, historical successor-security conflicts or the independent review gate.


## MCA Find CIN — old-name search capability observed

- Official service: https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/findCinFinalSingleCom.html
- Publisher: Ministry of Corporate Affairs, Government of India.
- Retrieved/observed: 22-Dec-2026.
- The live service exposes a distinct **Search Based on Old Company/LLP Name** path. Its displayed result fields include old name, new name, current company/LLP name, CIN/LLPIN, start date, end date and company/LLP status.
- The page also displays a CAPTCHA field. No CAPTCHA was solved or bypassed, no search was submitted, and no issuer-specific result was inferred in this observation.
- Evidence class: primary-source description of an official interactive identity-verification capability; not a retrieved issuer result.
- Relevance: this is the appropriate official route to pursue old-name/CIN questions such as the ACC former-name and Suven/Cohance CIN discrepancies. A result must still be captured with its official filing/document context and checked against certified historical MCA records before a lineage field is changed.
- Limitation: the visible interface description does not itself resolve any of the named company conflicts and does not supply a bulk historical crosswalk.

The MCA V3 help documentation also describes Find CIN searches using existing and old company/LLP names (MCA21 Application — Online Help, p.29): https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=29. This help PDF is legacy navigation guidance; the live V3 Find CIN page is the current observed interface. Treat the current page as the live route and the PDF as procedural background, not proof that all historical records are available.

## SEBI directory cross-check — distinction retained

The current SEBI alphabet-I page explicitly lists IB Infotech Enterprises Ltd as formerly Indian Beverages Limited, with equity ISIN INE162901016 and separate Demat ISIN INE678B01013: https://www.sebi.gov.in/isin/isin_i.html. Retrieved 22-Dec-2026. This remains a current directory observation only. It does not identify a predecessor ISIN or prove physical-certificate conversion or individual ownership.
