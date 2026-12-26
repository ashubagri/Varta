# Security-history verification — batch 32 (SEC-0001–SEC-0005)

**Checked:** 26 December 2026 (IST)  
**Register:** `data/forgotten-shareholders/issuer-security-history.csv`  
**Scope:** First five existing security-history records in record-ID order. No new rows or issuer IDs.

## Record findings

| Record | Controlled result | Evidence and scope | Remaining |
|---|---|---|---|
| SEC-0001 / VFS-0007 — ANKUSH FINSTOCK LIMITED | PARTIALLY VERIFIED | Issuer-originated filing to BSE dated 06-Sep-2017 identifies Ankush Finstock Ltd and scrip 531519; source hosted on BSE announcement distribution. The MCA-hosted NBFC list was not retrievable on this check (web retrieval returned an internal error), so its historical CIN/date claim is not newly re-inspected. IDBI Capital's delisted-shares page reports an exchange delisting effective 13-Jul-2022, but is treated as a secondary lead, not the operative order. | Retrieve MCA master/history and original BSE Delisting Committee order/public notice; verify ISIN lifecycle with NSDL/CDSL. |
| SEC-0002 / VFS-0024 — GLOBAL BLOOMS (INDIA) LIMITED | PARTIALLY VERIFIED | SEBI `ISIN_G` alphabetical directory, lines 137–138, lists exact issuer name, fully paid-up equity ISIN INE402601012, status ACTIVE; observed 26-Dec-2026. | CIN, exchange admission/trading, CSE scrip, depository lifecycle and RTA remain unverified. |
| SEC-0003 / VFS-0029 — ICHALKARANJI SOYA LIMITED | PARTIALLY VERIFIED | SEBI `ISIN_I` directory, lines 12–14, lists exact issuer name, fully paid-up equity ISIN INE436001015, status ACTIVE; observed 26-Dec-2026. | Exchange admission/trading, legal status, depository lifecycle and RTA remain unverified. |
| SEC-0004 / VFS-0032 — INTERACTIVE FINANCIAL SERVICES LIMITED | CONFLICT | SEBI `ISIN_I` directory, lines 238–241, lists INE395601011 as fully paid-up equity / ACTIVE for the exact issuer name. It does not list or corroborate the second candidate INE064T01018 in this issuer row. | Keep the second ISIN quarantined. Obtain separate NSDL/CDSL lifecycle and original BSE notices for both candidates; verify CIN/name chain before any crosswalk. |
| SEC-0005 / VFS-0039 — MAA LEAFIN & CAPITAL LIMITED | PARTIALLY VERIFIED | CSE company database page 1220, lines 742–749, lists MAA LEAFIN And CAPITAL LTD, scrip 023476, status De-listed, initial listing date 06-May-1996; observed 26-Dec-2026. The 217-company CSE PDF notice dated 23-Mar-2023 was reachable but text extraction returned no readable lines; its row-level attribution was not newly confirmed from the page image. | Inspect notice page image and operative delisting implementation/order; retrieve MCA CIN/name history and NSDL/CDSL lifecycle/RTA. |

## Source register and retrieval notes

1. **Securities and Exchange Board of India — ISIN_G**, current alphabetical ISIN directory, exact row for GLOBAL BLOOMS (INDIA) LIMITED; URL: https://www.sebi.gov.in/isin/isin_g.html ; observed 26-Dec-2026. Proves only directory association and status snapshot, not exchange listing/trading.
2. **Securities and Exchange Board of India — ISIN_I**, current alphabetical ISIN directory, rows for ICHALKARANJI SOYA LIMITED and INTERACTIVE FINANCIAL SERVICES LIMITED; URL: https://www.sebi.gov.in/isin/isin_i.html ; observed 26-Dec-2026. Proves only published name/ISIN/status associations.
3. **Calcutta Stock Exchange — Company Database, page 1220**, MAA LEAFIN And CAPITAL LTD entry; URL: https://www.cse-india.com/listi/database/1220 ; observed 26-Dec-2026. The page itself warns its data are based on latest available exchange records and may contain errors/omissions.
4. **Calcutta Stock Exchange — Notice for 217 Delisted Companies**, dated 23-Mar-2023; URL: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf . PDF accessible (6 pages) but no searchable text was returned; row-level claim remains unconfirmed in this batch.
5. **MCA — NBFC Companies list**, recorded URL https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Nbfc_Companies.pdf#page=3 . Retrieval attempt on 26-Dec-2026 returned internal error; do not treat this as evidence of absence.
6. **Ankush Finstock Limited — issuer-originated letter to BSE**, 06-Sep-2017, reference AFL/BSE/28/17, scrip 531519; BSE-hosted announcement PDF: https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/06092017/3c254b88-06d0-42e3-9cb6-dc835b98d149.pdf#page=1 . Supports historical issuer-name/scrip identity on that date, not current listing.
7. **IDBI Capital Markets — Delisted Shares page**, secondary lead reporting Ankush Finstock delisting effective 13-Jul-2022; URL: https://idbidirect.in/Markets/Equity/Delisted-Shares . Not used as primary proof of the operative order.

## Structural validation

- 139 data rows; 14 columns.
- 139 unique `record_id` keys; no duplicate record IDs.
- Existing IDs preserved; no rows inserted or deleted.
- Changed IDs: SEC-0001, SEC-0002, SEC-0003, SEC-0004, SEC-0005.
- No CIN, successor, ownership, entitlement or investor-specific data inferred.
- No PII or restricted attachment content copied.

## Next batch

Continue SEC-0006–SEC-0010 in record-ID order. Preserve the distinction between issuer-published historical RTA references and a current mandate; do not infer a current appointment from a 2018 contact sheet.
