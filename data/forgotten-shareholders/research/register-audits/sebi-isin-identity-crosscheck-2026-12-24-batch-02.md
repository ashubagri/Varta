# Historical issuer identity cross-check — SEBI ISIN directory batch 02

**Review date:** 2026-12-24  
**Base:** `main` at `28dd4cfd42024044f71437b6bbca292653bd181e`  
**Scope:** Four of the 68 pending historical issuer/RTA directory records (VFS-0006, VFS-0007, VFS-0009, VFS-0010).  
**Source:** SEBI alphabetical ISIN directory A: https://www.sebi.gov.in/isin/isin_a.html  
**Historical cohort source:** SEBI public notice dated 14-Sep-1999: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html

## Primary-source observations

| VARTA ID | Historical notice name | SEBI ISIN-directory issuer label | ISIN | Directory status |
|---|---|---|---|---|
| VFS-0006 | AMIGO EXPORTS LTD. | AMIGO EXPORTS LTD | INE531101017 | ACTIVE |
| VFS-0007 | ANKUSH FINSTOCK LTD. | ANKUSH FINSTOCK LIMITED | INE403101012 | ACTIVE |
| VFS-0009 | ARROW SECURITIES LTD. | ARROW SECURITIES LIMITED | INE409601015 | ACTIVE |
| VFS-0010 | AVR SECURITIES LTD. | A V R SECURITIES LIMITED | INE430701016 | ACTIVE |

The SEBI directory establishes that these exact or punctuation/spacing-normalised issuer labels have equity ISIN records shown as ACTIVE in the directory retrieved on 2026-12-24. This is a valuable current registry observation, but it does **not** establish:
- a CIN or certified MCA name-history bridge to the 1999 historical notice entity;
- current BSE/NSE admission, trading status, or listing continuity;
- whether any intervening merger, name change, reconstruction, or security replacement occurred;
- a current issuer-appointed RTA, RTA mandate date, email, telephone, or dispatch address;
- that a particular investor holds shares or is entitled to recovery.

## Register changes

- Added the SEBI ISIN directory URL to `evidence_source_url` for the four records.
- Added checked date 2026-12-24 and the exact issuer label, ISIN and status to each scope note.
- Kept current issuer name, CIN, RTA, email, phone and postal-address fields blank.
- Kept verification status **Pending**. An ACTIVE ISIN directory entry is not an RTA appointment.
- No annual-report URL or annual-report status was changed. No annual report was retrieved or reviewed in this batch.
- No original IEPF-2/IEPF-4 receipt was retrieved.

## Search protocol and limitations

This is a targeted cross-check of the official SEBI ISIN directory, not a declaration that all 68 pending records were searched or resolved. The 1999 SEBI public notice documents historical non-compliance and non-traceability; it must not be interpreted as proof that no later annual report exists. Annual-report work remains FY-specific and must use the actual issuer/exchange/MCA document, not a registry entry or a search-result snippet.

No login, CAPTCHA, paywall, or access control was bypassed. No personal investor data was accessed. No third-party provider contact was promoted to an official RTA.

## Next actions

1. Obtain primary MCA company master data/name-history for each candidate and reconcile CINs.
2. Check official BSE/NSE company-directory and historical listing/delisting records independently.
3. Check current issuer website or latest issuer-originated exchange filing for the current RTA mandate and contact destination.
4. Search issuer/exchange annual-report archives FY by FY; attach a report URL only after confirming issuer, FY and document type.
5. Keep unresolved records pending; never infer a current contact from the 1999 notice or from an ISIN alone.

**Outcome:** Four records gained a dated primary SEBI ISIN observation. Zero current RTA contacts were verified. Zero annual-report gaps were closed by this batch.
