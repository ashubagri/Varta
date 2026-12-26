# Issuer evidence verification — batch 20 (VFS-0097 to VFS-0100)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Four existing issuer records. A later full-file re-scan found VFS-0096 present at the tail of the CSV; it is audited separately in batch 22. VFS-0105 remains absent and was not fabricated or added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0097 — BONANZA PHARMACEUTICALS LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 012021, De-listed, listing 26-Feb-1997; CSE's 23-Mar-2023 notice lists it at serial 27. DSE's 2012 suspended-company list separately records file no. 5958, suspension 07-Apr-2003. | CIN U24230MH1986PLC040197 and liquidation status remain unverified pending certified MCA/court evidence. |
| **VFS-0098 — BOSS TECHNOLOGIES LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 012218, De-listed, listing 26-Feb-1997; CSE's 23-Mar-2023 notice lists it at serial 28. DSE's 2012 suspended-company list records file no. 7388, suspension 08-Jan-2002. | No CIN, ISIN or current legal status verified. |
| **VFS-0099 — BROTHER FLORATECH INDIA LTD.** | **PARTIALLY VERIFIED — name variant** | CSE database lists scrip 012115, De-listed, listing 02-Sep-1996; CSE's 23-Mar-2023 notice lists it at serial 29. DSE's 2012 suspended-company list uses BROTHER FLORATECH (INDIA) LTD, file no. 8984, suspension 01-Apr-2003. | The CSE/DSE punctuation variant and secondary CIN/former-name chain require certified MCA continuity evidence. |
| **VFS-0100 — CARBON COMPOSITES INDIA LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 013050, De-listed, listing 05-Apr-1993; CSE's 23-Mar-2023 notice lists it at serial 30. | Calcutta High Court BIFR/58/1998 cause-list reference is not a final winding-up order; BSE scrip 526215 and CIN remain secondary-only. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 350. Records BONANZA PHARMACEUTICALS LTD, scrip 012021, De-listed, paid-up capital ₹34,500,000 and listing date 26-Feb-1997; BOSS TECHNOLOGIES LTD, scrip 012218, De-listed, paid-up capital ₹340,000,000 and listing date 26-Feb-1997; BROTHER FLORATECH INDIA LTD, scrip 012115, De-listed, paid-up capital ₹87,072,000 and listing date 02-Sep-1996.  
   https://www.cse-india.com/listi/database/350
2. **CSE — Company Database**, page 390. Records CARBON COMPOSITES INDIA LTD, scrip 013050, De-listed, paid-up capital ₹42,794,520 and listing date 05-Apr-1993.  
   https://www.cse-india.com/listi/database/390
3. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 1 serials 27–29 and page 2 serial 30. Lists Bonanza Pharmaceuticals Ltd. / 12021, Boss Technologies Ltd. / 12218, Brother Floratech India Ltd. / 12115 and Carbon Composites India Ltd. / 13050 among the 217 companies being delisted under Rule 21(2)(b). The notice is an exchange delisting notice, not company dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
4. **DSE — List of Suspended Companies as on 29-Oct-2012**, page 5. Records Bonanza Pharmaceuticals Ltd., file no. 5958, suspended 07-Apr-2003; Boss Technologies Limited, file no. 7388, suspended 08-Jan-2002; Brother Floratech (India) Ltd., file no. 8984, suspended 01-Apr-2003. These are separate DSE observations, not CSE delisting dates.  
   https://www.dseindia.org.in/suspended.pdf#page=5
5. **Calcutta High Court cause-list lead**, BIFR/58/1998 (IN LIQN.), associated in the existing register with Carbon Composites India Ltd. A cause-list label is not the underlying winding-up order or final legal status. The BSE scrip 526215 lead is secondary-only and not promoted.

## Register corrections made

- **VFS-0097:** added CSE database/2023 notice and separate DSE suspension; quarantined CIN/liquidation leads.
- **VFS-0098:** added CSE database/2023 notice and separate DSE suspension; no CIN inferred.
- **VFS-0099:** added CSE database/2023 notice and DSE suspension; kept the punctuation/name continuity question open.
- **VFS-0100:** added CSE database/2023 notice; did not treat a cause-list entry as a final liquidation order.

## Register ID-integrity exception

A full ID scan of the 136-row issuer register found:
- 136 data rows and 136 unique VARTA IDs.
- Highest observed ID is VFS-0137.
- VFS-0105 is absent.
- VFS-0096 and VFS-0137 are present; VFS-0096 is reviewed in batch 22 and VFS-0137 is reserved for separate review.
- The physical CSV row order is not a reliable proxy for VFS ID order.

No missing row was invented, no ID was renumbered, and VFS-0137 was not merged into this batch. Reconcile the absent VFS-0105 ID and the VFS-0137 record against the repository's authoritative source/history before asserting a continuous 001–136 sequence.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 present VARTA IDs are unique.
- Only VFS-0097 through VFS-0100 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 20 is not full issuer verification.** Continue with VFS-0101 onward; process VFS-0137 separately after the 001–136 range and resolve the missing IDs through primary repository evidence.
