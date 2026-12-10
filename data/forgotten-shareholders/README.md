# India's Forgotten Shareholders — research data

## Dataset: SEBI public notice on vanishing companies (14 September 1999)

File: `sebi-vanishing-notice-1999.csv`

This file records the 70 company names enumerated in SEBI's public notice dated 14 September 1999.

Primary source:
- https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html

## Important interpretation limits

- Inclusion means the company was named in this historical SEBI public notice concerning alleged listing-agreement non-compliance and non-traceability.
- Inclusion is **not** a final finding of fraud.
- The notice refers to the concerned stock exchanges; it does **not** by itself establish that each named company was listed on BSE.
- CIN, historical BSE scrip code, present MCA status, delisting status, IEPF linkage and later regulatory/court outcomes must be independently verified before publication as facts.
- Names are preserved as published in the notice, including apparent abbreviations or spelling variants. Do not silently normalize them; store normalized aliases separately after authoritative identity matching.
- Personal addresses and director contact details appearing in the historical notice are intentionally excluded from this public dataset.

## Status vocabulary

All verification fields are initially marked "No". Change them only when a primary source is captured and logged. Use "Unknown" where evidence is not found; do not infer status from the company's absence from a current trading list.

## Project objectives

1. Build a traceable archive of historical Indian listed companies and their securities.
2. Help investors and legal heirs understand official routes for checking and claiming shares/dividends.
3. Document regulatory and court findings accurately, distinguishing allegations, interim directions and final findings.

## Maintainer note

This is a research and public-awareness dataset, not a shareholder register, investment recommendation, legal opinion or claim-filing service. Never submit PAN, Aadhaar, bank details, folio-level personal data or identity documents to this public repository.
