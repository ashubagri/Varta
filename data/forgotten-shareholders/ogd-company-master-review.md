# MCA OGD Company Master lookup — 70-company cohort

**Research status:** API query completed locally; candidate output reviewed.  
**Input cohort:** SEBI 14 September 1999 vanishing-companies notice starter cohort (70 issuer names).  
**Source:** Ministry of Corporate Affairs, Company Master Data, Open Government Data Platform India.  
**Catalogue:** https://www.data.gov.in/catalog/company-master-data  
**Resource ID:** 4dbe5667-7b6b-41d7-82af-211562424d9a

## Results

| Result | Count |
|---|---:|
| Exact-name candidate returned | 1 |
| No exact-name result returned | 69 |
| API failures during completed local run | 0 |
| Total issuer names processed | 70 |

A zero exact-name result is **not** evidence that a company does not exist. It means only that the exact-name filter did not return a record. Name variants, historical legal names, punctuation, abbreviations, spelling differences, converted company names, and historical CIN changes require separate matching research.

## Exact-name candidate

| VARTA ID | SEBI notice name | MCA OGD company name | CIN | MCA company status | Listing status | Class | Registration date | ROC |
|---|---|---|---|---|---|---|---|---|
| VFS-0045 | PASHUPATI CABLES LTD. | PASHUPATI CABLES LTD. | U31300MH1994PLC076819 | Active | Unlisted | Public | 25-Feb-1994 | ROC Mumbai |

Additional returned fields: company limited by shares; non-government company; authorised capital ₹15,00,00,000; paid-up capital ₹6,70,82,000; state Maharashtra; industrial classification “Manufacturing (Machinery and Equipments)”.

**Assessment:** This is an exact-name legal-entity candidate supported by the MCA OGD Company Master response. It is not proof that the company is the same security referred to in the 1999 SEBI notice, nor proof of historical exchange admission, delisting, shareholding, IEPF transfer, or an individual investor's entitlement. The OGD field says “Unlisted”; this must not be rewritten as a historical exchange-status conclusion.

## Research treatment

1. Preserve the original 70-company cohort unchanged.
2. Record VFS-0045 as an official MCA OGD exact-name candidate, pending historical security/notice continuity checks.
3. Keep the other 69 issuers unresolved by this exact-name query; do not mark them non-existent or dissolved.
4. Continue with alias/phonetic matching, MCA name-history evidence, CIN cross-checks, and exchange/ISIN records from primary sources.
5. Do not infer shareholder ownership or recovery entitlement from company-master data.

## Attribution

Contains Ministry of Corporate Affairs Company Master Data, published on the Open Government Data Platform India under the Government Open Data License – India. MCA and OGD do not endorse VARTA. The lookup did not request or process shareholder personal data.
