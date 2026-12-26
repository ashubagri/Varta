# Issuer evidence verification — batch 13 (VFS-0061 to VFS-0065)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0061 — SPARKLE FOODS LTD.** | **PARTIALLY VERIFIED** | MCA's official 1986 registration list records SPARKLE FOODS LIMITED, CIN U99999MH1986PLC040529, registered 31-Jul-1986. SEBI's 1999 notice and 2009 company-order list name Sparkle Foods Ltd. MCA's CMC minutes dated 05-Jul-2005 discuss the case, a Bombay High Court order, and ROC Mumbai FIR/EOW investigation context; the minutes say a promised deposit had not been received. | Underlying High Court order, FIR number/disposition, current MCA status, exchange/security, RTA and IEPF remain open. The CMC minutes are not a final criminal finding or current liquidation record. |
| **VFS-0062 — STATUS MGMT. SERVICES LTD.** | **CONFLICT — appellate remand** | SEBI's 1999 notice lists the company. SAT Appeal No. 5/2000, order dated 02-Aug-2000, records its incorporation, conversion to public company and 1996 public prospectus; SAT set aside the 17-Dec-1999 SEBI mass order insofar as it applied to this appellant and remanded for de novo consideration after hearing. | Subsequent de novo SEBI outcome not located. The original 1999 order must not be presented as a final operative finding against this appellant. CIN candidate remains secondary-only. |
| **VFS-0063 — SUKHCHAIN CEMENT LTD.** | **PARTIALLY VERIFIED — company/director order distinction** | SEBI's 2004 order states the original 17-Dec-1999 directions applied to Sukhchain Cements Ltd. and two directors, citing listing-agreement reporting defaults and a registered-office issue. The 2004 order revoked the 1999 directions only as they related to former director J.P. Gupta, not as a company-wide revocation. | Original company order, any company appeal/de novo outcome, CIN, scrip, ISIN, current legal status, RTA and IEPF remain open. |
| **VFS-0064 — TACTFULL INVESTMENTS LTD.** | **PARTIALLY VERIFIED — winding-up process identified** | SEBI's official ISIN directory lists TACTFULL INVESTMENTS LIMITED / INE241D01016. An NSE-hosted Form WIN 14 notice dated 27-Mar-2026 names the company as “In Liquidation”, CIN U74899DL1994PLC060715, and states NCLT ordered winding-up on 07-Jun-2024 and appointed a Provisional Liquidator on 26-Feb-2026. | Latest liquidator process status, certified CIN conversion/name history, depository/ISIN cancellation or suspension, RTA and IEPF remain open. Winding-up is not dissolution or share extinguishment. |
| **VFS-0065 — UNICORN PHARMACEUTICALS INDIA LTD.** | **PARTIALLY VERIFIED** | MCA's official 1987 registration list, entry 1685/page 28, records UNICORN PHARMACEUTICALS (INDIA) LIMITED, CIN L24231TN1987PLC013998, registered 09-Feb-1987. SEBI's 1999 notice and official 2001 debarred-company list use the near-exact name without parentheses. | Certified name continuity, current legal status, any winding-up order, exchange/security, RTA and IEPF remain open. Third-party “liquidated” claim is not promoted. |

## Source register — authority, date and limitations

1. **MCA — List of Companies/LLPs registered during 1986**, page 148, entry 9152. Records Sparkle Foods Limited, CIN U99999MH1986PLC040529, registration 31-Jul-1986.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1986.pdf#page=148
2. **MCA — Minutes of the 15th Coordination and Monitoring Committee meeting**, 05-Jul-2005, pages 5–6. Records the Sparkle Foods Limited case, Bombay High Court order, ROC Mumbai FIR/EOW investigation context and reported non-receipt of promised deposit. It is an administrative meeting record, not the underlying court order or final criminal disposition.  
   https://www.mca.gov.in/Ministry/vanish/minutes.pdf#page=5
3. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999; and **SEBI — List of Companies Against Which Orders Have Been Passed u/s 11B**, as at 30-Apr-2009. Both include Sparkle Foods Ltd.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html  
   https://www.sebi.gov.in/pmd/debarredco1.html
4. **SEBI — SAT Appeal No. 5/2000, Status Management Services Ltd. v. SEBI**, order dated 02-Aug-2000. Records incorporation/public-issue facts, procedural history and sets aside the 17-Dec-1999 order insofar as it applied to the appellant, remanding for de novo consideration. No later de novo outcome is located in this pass.  
   https://www.sebi.gov.in/satorders/Status.html
5. **SEBI — Order in the matter of Shri J.P. Gupta, former director of Sukhchain Cements Ltd.**, 09-Jun-2004. Recounts the original company-level 17-Dec-1999 directions and revokes those directions only insofar as they related to former director J.P. Gupta.  
   https://www.sebi.gov.in/enforcement/orders/jun-2004/order-under-section-11-1-and-11b-of-the-sebi-act-1992-in-the-matter-of-shri-j-p-gupta-the-former-director-of-m-s-sukhchain-cements-ltd-vanishing-company_10642.html
6. **SEBI — Official debarred-company index**, includes Sukhchain Cement Ltd. and Tactfull Invst. Ltd. with 17-Dec-1999 order dates. An index is not a substitute for each underlying company order.  
   https://www.sebi.gov.in/pmd/debarredco.html
7. **SEBI — ISIN directory, T**, lists Tactfull Investments Limited / INE241D01016. The ACTIVE field in the directory is not a current trading or liquidation-status confirmation.  
   https://www.sebi.gov.in/sebi_data/commondocs/AnnexureA20052014_p.pdf#page=36
8. **NSE-hosted Form WIN 14 notice**, 27-Mar-2026, Tactfull Investments Limited. States CIN U74899DL1994PLC060715, NCLT winding-up order dated 07-Jun-2024 and provisional-liquidator appointment dated 26-Feb-2026. This notice is a later process snapshot; obtain the original NCLT orders and current liquidator updates.  
   https://nsearchives.nseindia.com/corporate/TIGER_27032026173212_Newspaper_Advertisement_Result_of_Postal_Ballot.pdf#page=2
9. **MCA — List of Companies/LLPs registered during 1987**, page 28, entry 1685. Records Unicorn Pharmaceuticals (India) Limited, CIN L24231TN1987PLC013998, registration 09-Feb-1987.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1987.pdf#page=28
10. **SEBI — Official debarred-company index**, as at 30-Apr-2001. Lists Unicorn Pharmaceuticals India Ltd. with order date 17-Dec-1999.  
    https://www.sebi.gov.in/pmd/debarredco.html

## Register corrections made

- **VFS-0061:** added MCA legal identity and CMC case-history evidence; retained court/FIR disposition as open.
- **VFS-0062:** recorded SAT's set-aside/remand outcome; prevented the original mass order being treated as final against this appellant.
- **VFS-0063:** distinguished the company-level 1999 order from the limited 2004 revocation for one former director.
- **VFS-0064:** added SEBI ISIN and 2026 winding-up/provisional-liquidator notice, with explicit process-date limits.
- **VFS-0065:** added MCA official CIN/registration date and SEBI 2001 company-order index; quarantined the secondary liquidation claim.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0061 through VFS-0065 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 13 is not full issuer verification.** Continue VFS-0066 onward; resolve legal identity, court/liquidator outcomes, exchange/security lifecycle, current status, RTA and IEPF gaps.
