# Issuer and RTA contact directory — methodology

**Version date:** 15 December 2026  
**Scope:** The 70 historical issuer names published in SEBI's 14 September 1999 vanishing-companies public notice. This is a starter cohort only.

## Purpose

Help an investor locate a current issuer/RTA recipient using dated, issuer-specific official evidence. It is not a shareholder register, not proof of current legal identity, not proof of exchange listing and not proof of an investor's entitlement.

## Dataset

- `issuer-rta-contact-directory.csv` contains exactly one row for each of the 70 VARTA IDs in `sebi-vanishing-notice-1999.csv`.
- Historical notice name is preserved as published. It is not silently replaced by a similar current company name.
- Current issuer name, CIN, RTA, email, phone and postal address are populated only when evidence supports that field.
- The record has a checked date, source URL, status and scope note. Unknown fields stay blank.
- Statuses: **Verified** (current issuer-originated source supports the contact and identity mapping), **Conflict** (a contact lead exists but identity/security conflict must be reconciled), **Pending** (no current issuer-specific recipient has been verified), **Stale** (re-check required).

## Evidence captured in this initial release

### VFS-0012 — Charms Industries Limited

- Current issuer identity/CIN: Charms Industries Limited; CIN L72900GJ1992PLC017494.
- RTA: Bigshare Services Private Limited.
- RTA postal address published by issuer: A-802, Samudra Complex, Near Klassic Gold Hotel, Off C.G. Road, Navrangpura, Ahmedabad-380009, Gujarat, India.
- Issuer source: https://charmsindustries.co.in/contact-us/
- Cross-check: https://charmsindustries.co.in/company-info/
- The issuer page does not publish a specific RTA email or telephone number in the contact block; those fields are intentionally blank. The issuer's own email and phone are listed separately and must not be misrepresented as RTA contacts.
- Status: Verified for the issuer-published RTA name and postal address only. Reconfirm before physical dispatch.

### VFS-0021 — Frontline Financial Services Limited

- Current issuer website contact page names Linkintime (India) Private Limited as RTA and publishes its Ahmedabad address, telephone and email.
- Source: https://frontlinefsl.com/contactus/
- Conflict: the issuer's Investor's Corner page has displayed a BSE scrip number inconsistent with another issuer page/security-history record. The current RTA contact is preserved as a lead but the historical notice-to-current-security identity bridge is not treated as verified.
- Status: Conflict — do not use for dispatch until CIN/security identity and current RTA mandate are reconciled.

## Verification rules

1. Start with the exact historic notice name and VARTA ID. Preserve spelling, punctuation and aliases separately.
2. Confirm current legal entity and CIN from MCA company master/name-history records. An exact-name or fuzzy-name result is only a candidate; reconcile old CIN, new CIN, merger, conversion and name-change history.
3. Confirm the security independently using official BSE/NSE notices, issuer filings, ISIN/security records and effective dates. Do not infer BSE listing from the SEBI notice alone.
4. Confirm the RTA mandate from a current issuer website, latest annual report or dated exchange filing. A provider directory entry or a historical RTA appointment is not enough.
5. Capture exact RTA postal address, official email and phone only when the source publishes them. Distinguish issuer contact details from RTA contact details.
6. Record the URL, title/context, publication or page date where available, retrieval/check date, and exactly which fields the source supports.
7. Re-check current details immediately before dispatch. Confirm whether originals are required and the correct recipient department.
8. Conflicting CINs, scrip codes, ISINs, names, addresses or RTA mandates remain flagged. Never auto-merge or resolve by guess.
9. Do not scrape private RTA portals, bypass CAPTCHA/login, or copy investor-wise personal records. Never store shareholder names, PAN/Aadhaar, folio/DP IDs, bank details, signatures or certificate images in this public dataset.

## Regulatory/source guidance

- SEBI January 2026 FAQ for investor service requests: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf
  - The FAQ describes where RTA addresses can be found: SEBI's registered RTA list, BSE/NSE issuer pages and issuer websites.
- SEBI Master Circular (June 2025): https://www.sebi.gov.in/sebi_data/attachdocs/jun-2025/1750678372996.pdf
  - Section 19.10 says RTAs are to provide complete contact details on their own websites and on listed-company and exchange websites.
- MCA company name search: https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/company-llp-name-search.html
- MCA Company Master Data catalogue: https://www.mca.gov.in/content/mca/global/en/data-and-reports/company-llp-info/company-master-data.html
- SEBI registered intermediaries: https://www.sebi.gov.in/sebiweb/other/OtherAction.do?doRecognised=yes

## Current completion statement

The 70-row workqueue has been created. It is **not** a fully populated 70-issuer contact directory. At this version, only one issuer/RTA contact record is verified; one is flagged as a conflict; 68 are pending. The next research pass must work issuer-by-issuer and must not bulk-fill provider names or addresses without issuer-specific evidence.
