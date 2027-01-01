# Issuer evidence verification — batch 08 (VFS-0036 to VFS-0040)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0036 — KOME-ON COMMUNICATION LTD.** | **PARTIALLY VERIFIED** | BSE official corporate-filing archive, 02-Jul-2025, directly identifies KOME-ON COMMUNICATION LTD., CIN L74110GJ1994PLC021216, BSE scrip 539910 and ISIN INE833C01012. SEBI's 14-Sep-1999 notice independently lists the exact issuer name. | Current trading status, current MCA status, complete security lifecycle, RTA and IEPF remain open. The old workbook CIN-prefix variant is treated as a transcription error against the official BSE filing. |
| **VFS-0037 — LAKSHYA SECURITIES & CREDIT HOLDINGS LTD.** | **PARTIALLY VERIFIED** | MCA-hosted NBFC Companies register, row 2737/page 77, records LAKSHYA SECURITIES AND CREDIT HOLDINGS LIMITED, CIN L67120DL1994PLC062046, incorporation 10-Oct-1994. SEBI's 1999 notice corroborates the historical issuer name. | No primary exchange admission/security, ISIN, current legal status, RTA or IEPF evidence verified. A secondary NSDL-related snapshot is not promoted as primary ISIN evidence. |
| **VFS-0038 — LYMPHA LABORATORIES LTD.** | **CONFLICT — do not merge** | SEBI's 1999 notice and 2009 section 11B company list both use LYMPHA LABORATORIES LTD. A separate secondary profile describes LYMPHA LABORATORIES P. LTD., CIN U99999MH1990PTC058626, as a private company. | The public/private suffix and CIN chain are not reconciled by primary MCA evidence. Do not assign the private-company CIN to the historical notice issuer. |
| **VFS-0039 — MAA LEAFIN & CAPITAL LTD.** | **PARTIALLY VERIFIED** | CSE's official company database lists MAA LEAFIN AND CAPITAL LTD, scrip 023476, listing date 06-May-1996, paid-up capital ₹5,18,14,000 and status De-listed. SEBI's 20-Oct-2020 adjudication order concerns the issuer in a matter of non-redressal of investor grievances. SEBI's 1999 notice lists the historical issuer name. | CSE database does not provide the effective delisting date or operative order. Candidate CIN L65910GJ1992PLC018055 remains unverified against a certified MCA company master. Delisting is not company dissolution or share extinguishment. |
| **VFS-0040 — MOON HOLDINGS & CREDIT LTD. (BIG STAR FILMS LIMITED)** | **PARTIALLY VERIFIED** | Lok Sabha Standing Committee on Finance 41st Report (2003), page 15, explicitly states BIG STAR FILMS LTD. Formerly MOON HOLDINGS & CREDIT LTD. A Lok Sabha DCA answer dated 08-May-2000 repeats the name relationship. MCA's official 1989 registration list records BIG STAR FILMS LTD, CIN L95910DL1989PLC035423, registered 10-Mar-1989. SEBI's ISIN directory lists Moon Holdings & Credit Ltd. with fully paid ISIN INE519001015 and partly paid ISIN INE519001023, both ACTIVE. | The complete ISIN-to-CIN/name-change lifecycle and exchange chronology remain open. ACTIVE ISIN registry status does not prove live trading or current legal status; the two share classes must remain distinct. |

## Source register — authority, date and limitations

1. **BSE — Kome-On Communication Ltd. corporate filing archive**, 02-Jul-2025. Direct BSE-hosted filing states exact legal name, CIN L74110GJ1994PLC021216, scrip 539910 and ISIN INE833C01012. It is a dated issuer filing, not a live trading-status check.  
   https://www.bseindia.com/xml-data/corpfiling/AttachHis/8d704dc4-8dcb-4337-8154-e244ab898548.pdf#page=1
2. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Kome-On Communication Ltd., Lakshya Securities & Credit Holdings Ltd., Lympha Laboratories Ltd., Maa Leafin & Capital Ltd. and Moon Holdings & Credit Ltd. (Big Star Films Limited). Notice-name inclusion is not a final adjudication or complete security crosswalk.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
3. **MCA — NBFC Companies register**, page 77, row 2737. Records Lakshya Securities and Credit Holdings Limited, CIN L67120DL1994PLC062046 and incorporation 10-Oct-1994. It does not establish exchange admission or current status.  
   https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Nbfc_Companies_6nov2008.pdf#page=77
4. **SEBI — List of Companies Against Which Orders Have Been Passed u/s 11B**, as at 30-Apr-2009. Includes Lympha Laboratories Ltd. The index does not resolve the private-company candidate or prove its CIN.  
   https://www.sebi.gov.in/pmd/debarredco1.html
5. **CSE — Company Database**, MAA LEAFIN And CAPITAL LTD, scrip 023476. The page reports status De-listed, initial listing date 06-May-1996 and paid-up capital ₹5,18,14,000; CSE cautions that its data reflects latest information available and errors/omissions are possible. No effective delisting date or operative order is supplied in this profile.  
   https://www.cse-india.com/listi/database/1220
6. **CSE — Notice for 217 Delisted Companies**, group notice. A cohort notice is not treated as the issuer-specific operative order or as proof of the effective exit date.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
7. **SEBI — Adjudication order in respect of Maa Leafin and Capital Ltd. in the matter of non-redressal of investor grievances**, 20-Oct-2020. Confirms a dated issuer-specific regulatory proceeding; it does not establish company dissolution, share extinguishment or holder entitlement.  
   https://www.sebi.gov.in/enforcement/orders/oct-2020/adjudication-order-in-respect-of-maa-leafin-and-capital-ltd-in-the-matter-of-non-redressal-of-investor-grievances_47905.html
8. **Lok Sabha — Standing Committee on Finance, 41st Report (2003)**, page 15. Explicitly records Big Star Films Ltd. formerly Moon Holdings & Credit Ltd. This is parliamentary name-history evidence, not a security lifecycle record.  
   https://eparlib.sansad.in/bitstream/123456789/64610/1/13_Finance_41.pdf#page=15
9. **Lok Sabha — DCA answer**, 08-May-2000, page 86. Repeats Big Star Films Ltd. formerly Moon Holdings & Credit Ltd. and records the answer's filing/prosecution context. This is not a final court finding or exchange order.  
   https://eparlib.sansad.in/bitstream/123456789/759554/1/lsd_13_03_08-05-2000.pdf#page=86
10. **MCA — List of Companies registered during 1989**, page 76, entry 4386. Records BIG STAR FILMS LTD, CIN L95910DL1989PLC035423, registration 10-Mar-1989.  
    https://www.mca.gov.in/Ministry/pdf/llpreg_1989.pdf#page=76
11. **SEBI — ISIN directory, M**. Lists MOON HOLDINGS & CREDIT LTD. with fully paid ISIN INE519001015 and partly paid ISIN INE519001023, both ACTIVE. These are two separate share classes; registry status is not proof of live trading.  
    https://www.sebi.gov.in/isin/isin_m.html

## Register corrections made

- **VFS-0036:** replaced reliance on a third-party-hosted filing mirror with the direct BSE-hosted 2025 filing and corrected the CIN to the exact BSE record.
- **VFS-0037:** strengthened the MCA-hosted legal name/CIN evidence and quarantined the secondary ISIN lead.
- **VFS-0038:** preserved the public/private suffix conflict and explicitly prohibited a merge.
- **VFS-0039:** added CSE's direct scrip/listing/status data and SEBI's issuer-specific 2020 adjudication order; kept the CIN candidate and exact delisting date open.
- **VFS-0040:** recorded the parliamentary former-name chain, MCA CIN and both SEBI ISIN share classes separately.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0036 through VFS-0040 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 08 is not full issuer verification.** Continue with VFS-0041 onward; resolve current status, RTA, IEPF and remaining legal/security gaps.
