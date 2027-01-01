# Individual Wealth Finder — five-issuer primary-source triage (batch 02)

**Research date:** 2027-01-01  
**Repository baseline:** main `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`  
**Scope:** VFS-0008 to VFS-0012, annual-report evidence and provenance-register metadata.  
**Disposition:** research note only. No issuer identity, security continuity, listing/delisting, shareholder ownership or entitlement has been inferred beyond the specific evidence stated below. No annual-report workqueue status was changed merely because a source lead was found.

## Findings

### VFS-0008 — AQUA DEV INDIA LTD.
- Existing issuer evidence points to the MCA-hosted 2010 vanishing-company list, which records the historical name and incorporation date 31-May-1993 (source URL already held in the identity register: https://www.mca.gov.in/MCA21/dca/RegulatoryRep/pdf/Vanishing_Companies_4jun2010.pdf).
- A secondary company-data page suggests a possible `AQUADEV INDIA LTD.` entity and CIN `L05005TG1993PLC015827`, but it is not a primary MCA record and the spacing/name variant is material. Do not attach this CIN to VFS-0008 or import the secondary “listed/active” labels without a certified MCA company master/name-history record and exchange evidence.
- No actual FY2021-22 to FY2025-26 annual report was retrieved and reviewed in this batch. All five workqueue rows remain unchanged.
- **Next primary evidence:** MCA master data and incorporation/name-change filings; original BSE/NSE admission/security-master records; ISIN lifecycle; RTA/IEPF records.

### VFS-0009 — ARROW SECURITIES LTD.
- SEBI's 14-Sep-1999 vanishing-companies notice is the historical notice-name lead already recorded in the register.
- SEBI's current public ISIN directory lists **ARROW SECURITIES LIMITED**, fully paid-up equity ISIN **INE409601015**, status **ACTIVE** (https://www.sebi.gov.in/isin/isin_a.html).
- This is a regulator-published issuer/ISIN observation. It does not by itself prove CIN identity, BSE/NSE admission, current exchange trading, that the 1999 notice entity and present ISIN issuer are legally continuous, or any investor holding.
- No actual FY2021-22 to FY2025-26 annual report was retrieved and reviewed in this batch. All five workqueue rows remain unchanged.
- **Next primary evidence:** MCA CIN and name history; original exchange admission/delisting and security-master records; NSDL/CDSL ISIN lifecycle; issuer/RTA and IEPF disclosures.

### VFS-0010 — AVR SECURITIES LTD.
- The existing identity register records the 1999 SEBI notice name and a 2010 MCA-hosted vanishing-company-list observation.
- SEBI's current ISIN directory lists **A V R SECURITIES LIMITED**, fully paid-up equity ISIN **INE430701016**, status **ACTIVE** (https://www.sebi.gov.in/isin/isin_a.html).
- A secondary company-data result separately surfaced **AVR SECURITIES LIMITED**, CIN **U67120TZ1994PLC005500**, ROC Coimbatore, reported unlisted. This is not an official MCA master extract and the legal-name/CIN and regulator ISIN observations are not yet reconciled. Treat them as a possible identity collision, not as a verified mapping.
- Do not assign CIN U67120TZ1994PLC005500 to the SEBI ISIN record or to VFS-0010 without a primary MCA/issuer crosswalk.
- No actual FY2021-22 to FY2025-26 annual report was retrieved and reviewed in this batch. All five workqueue rows remain unchanged.
- **Next primary evidence:** certified MCA master/name history for the exact CIN; issuer filings or allotment documents connecting that CIN to ISIN INE430701016; exchange admission/security master; NSDL/CDSL lifecycle and RTA.

### VFS-0011 — BHAVNA STEEL CAST LTD.
- MCA's official 1989 company-registration list is already linked in the identity register and records **BHAVNA STEEL CAST LIMITED**, CIN **L27109GJ1989PLC012346** (https://www.mca.gov.in/Ministry/pdf/llpreg_1989.pdf). This is a strong legal-entity lead, not proof of exchange admission or present status.
- The official Lok Sabha answer dated 27-Jul-2000 names Bhavna Steel Cast Ltd. among companies reported as not traceable by the Department of Company Affairs (https://eparlib.sansad.in/bitstream/123456789/759370/1/lsd_13_04_27-07-2000.pdf#page=37). This is a dated historical government finding; it is not a winding-up order or proof of present dissolution.
- A secondary company-data page reports last AGM 31-Dec-1992 and last balance-sheet filing 31-Mar-1992. Those dates are not used as primary evidence and must not be presented as current MCA status.
- No actual FY2021-22 to FY2025-26 annual report was retrieved and reviewed in this batch. All five workqueue rows remain unchanged.
- **Next primary evidence:** current/certified MCA master and filing history; original BSE/NSE admission, suspension and delisting records; ISIN and depository lifecycle; court/NCLT winding-up or dissolution orders; RTA/IEPF records.

### VFS-0012 — CHARMS INDUSTRIES LTD.
- The issuer's official annual-report index lists reports FY2017-18 through FY2025-26 and names Bigshare Services Private Limited as RTA; it states CIN **L72900GJ1992PLC017494** (https://charmsindustries.co.in/annual-reports/).
- The official FY2025-26 annual report was directly opened and text-checked in this batch: https://charmsindustries.co.in/wp-content/uploads/2026/09/Annual-Report-2025-26.pdf.
  - Corporate information, PDF page 1: CIN L72900GJ1992PLC017494; BSE scrip 531327; ISIN INE442C01012; Bigshare Services Private Limited as RTA.
  - Notice, PDF pages 7-8: company identifies Bigshare as RTA for physical and dematerialised holdings.
  - Directors' report, PDF pages 24-25: no dividend recommended for FY2025-26; NCLT Ahmedabad order dated 26-Mar-2026 approved reduction of paid-up face value from ₹10 to ₹1 while retaining 41,06,100 shares.
  - The searchable PDF text returned no match for “IEPF” or “suspense”. This is only a text-search outcome; it does not establish that no IEPF filing or suspense balance exists.
- The issuer's company-information page independently identifies BSE scrip 531327, ISIN INE442C01012 and Bigshare as RTA (https://charmsindustries.co.in/company-info/).
- The workqueue already marks the FY2021-22 through FY2025-26 annual reports reviewed. This batch adds an independent direct re-open/check of FY2025-26; it does not create a new reviewed year or claim an IEPF-2/IEPF-4 filing was verified. No workqueue status was changed.
- **Next primary evidence:** post-reduction BSE trading approval/resumption and NSDL/CDSL corporate-action completion; current ISIN mapping and RTA confirmation; actual issuer IEPF-2/IEPF-4 filings or IEPF Authority record where accessible. Keep old and new ISINs distinct until depository evidence proves the lifecycle.

## Register-provenance audit — ten missing register-level primary-source URLs

The main-branch provenance audit file has 39 register rows. Ten rows have a blank `primary_source_url`:

1. `issuer-year-coverage.csv`
2. `issuer-identity-evidence.csv`
3. `issuer-security-history.csv`
4. `historical-listing-evidence.csv`
5. `delisting-evidence-register.csv`
6. `issuer-iepfevidence-register.csv`
7. `nse-70-cohort-index-crosscheck-2026-12-11.csv`
8. `nse-delisting-committee-order-index.csv`
9. `nse-delisting-committee-orders-2016-2018.csv`
10. `nse-delisting-committee-orders-2020.csv`

**Decision:** do not fill these with generic MCA/SEBI/BSE homepages or a convenient but non-representative source. The first six are multi-publisher, row-level evidence registers; a single publisher URL would misrepresent their lineage. Their register-level metadata should explicitly say “mixed publishers; row-level source_url governs” and either cite a documented source inventory/index that actually covers the register or use a clearly labelled methodology/source-catalogue URL if one is created. The four NSE files have a single official index publisher, but the audit still needs the exact official index URL verified against each file's row-level URLs before populating it. No metadata fields were changed in this batch.

## Annual-report workqueue — status discipline
Main currently contains **352 issuer-financial-year rows across 71 VFS IDs**. The register audit's latest recorded distribution is 16 reviewed, 5 access-restricted, and 331 not yet checked; 336 rows have blank report URLs. Identity/security triage is not annual-report review. A report row may be advanced only after the exact issuer-period document is opened and the dividend, IEPF, suspense, listing/security and RTA sections are checked. An inaccessible MCA VPD/GCC document is an access blocker, not proof that a report was never filed.

## Verification and release boundary
- This batch is research evidence only, based on the exact main snapshot above.
- No main-branch file was changed; no PR was merged; no deployment was performed.
- PR review/CI remains a separate gate. The three independent human reviews (privacy/data handling; false-positive/issuer identity resolution; accessibility/screen-reader) remain deferred by the user and are not completed.
- Branch protection and exact-main live desktop/mobile acceptance remain outstanding.
