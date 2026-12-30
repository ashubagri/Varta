# Security-history retrospective research ledger — Runs 9–11

**Prepared:** 27 December 2026 (IST)  
**Repository baseline:** `bd012745047c529006a6ddcc92ec378c5cb03a49`  
**Purpose:** Preserve prior research notes not committed to the security-history register because PR #161 had diverged from main. This is a retrospective transcription, not a claim that every source was freshly reopened on 27-Dec. No row is promoted to VERIFIED.

## Run 9 — SEC-0021 to SEC-0027 (26-Dec-2026, approx. 20:17 IST)

Common source family: CSE company profiles/database and notice `CSE/LD/15801/2023` dated 23-Mar-2023; SEBI ISIN directory; MCA identity candidates; DSE/BSE references where noted. The CSE notice establishes cohort inclusion only, not individual operative exit, dissolution, security continuity, RTA mandate or entitlement.

| ID | Issuer | Prior-session finding | Status / next action |
|---|---|---|---|
| SEC-0021 | Anand Cotspin | CSE scrip 11095; listing date 21-Aug-1994 vs 19-Aug-1994; suspended vs de-listed; SEBI ISIN INE532301012 appears Active. | PARTIAL — retrieve CSE operative exit and MCA CIN; verify ISIN crosswalk. |
| SEC-0022 | Ankit Yarns | SEBI Certificate of Completion dated 07-Dec-2026 and Recovery Certificate 4382/2021 located; recovery completion does not prove all complaints resolved or trading restored. | PARTIAL — inspect original SEBI records; keep recovery separate from listing/trading and entitlement. |
| SEC-0023 | Arihant Thermoware | CSE de-listed; SEBI ISIN INE006601012 appears Active; 26-Aug-2016 restraint event noted; current legal status/crosswalk unresolved. | PARTIAL — retrieve original restraint and CSE exit records; verify CIN/depository lifecycle. |
| SEC-0024 | ASEAN Industrial | CSE scrip 11139; CIN L45201GJ1994PLC021580; SEBI ISIN INE403501013 appears Active; CSE suspended/de-listed conflict; no BSE crosswalk. | PARTIAL — verify CSE operative status and ISIN issuer master. |
| SEC-0025 | Asha Agro | CSE scrip 11107; CSE database says De-listed; SEBI ISIN INE009401014 appears Active. | PARTIAL — obtain CSE exit and issuer/depository crosswalk. |
| SEC-0026 | Ashok Fashions | CSE scrip 11044; CSE date/status conflict; SEBI ISIN INE010501018 appears Active. | PARTIAL — retrieve original CSE admission/exit and crosswalk. |
| SEC-0027 | Atma Steels | Included in CSE 2023 notice; SEBI ISIN INE014801018 appears Active; DSE reference and BSE scrip 513313 unverified. | PARTIAL — verify identifiers against primary records; no cross-exchange join. |

**Repository state:** no register changes, audit file or commits were made for Run 9 because PR #161 had diverged from main (branch head `56ad8eac...`, main `bd012745047c529006a6ddcc92ec378c5cb03a49`, reported 87 ahead/1 behind). Next ID was SEC-0028.

## Run 10 — SEC-0038 to SEC-0047 (26-Dec-2026, approx. 22:16 IST)

| ID | Issuer | Prior-session finding | Status / next action |
|---|---|---|---|
| SEC-0038 | Bemco Jacks — CSE | CSE scrip 012153; listing 13-Nov-1986; CSE database says De-listed. | PARTIAL — obtain original exit and class/ISIN records. |
| SEC-0039 | Bemco Jacks — MCA | MCA historical registration number 3600; PDF retrieval failed. 3600 is not a CIN. | BLOCKED — retrieve original MCA record and CIN/name history. |
| SEC-0040 | Bemco Jacks — BSE | BSE scrip 522055 is a secondary-source lead only; no official BSE confirmation or CSE/BSE crosswalk. | OPEN — retrieve official BSE master and notices; do not join by name. |
| SEC-0041 | Best Boards — CSE | CSE scrip 012158; listing 26-Feb-1988; database says De-listed. | PARTIAL — obtain original CSE admission/exit and class/ISIN. |
| SEC-0042 | Best Boards — DSE | DSE file/code 5743; directory records delisting 12-Jul-2004. Same name does not prove same security/certificate as CSE scrip 12158. | PARTIAL — keep identifiers separate; seek issuer CIN and primary crosswalk. |
| SEC-0043 | Bharatpur Nutritional Products | CSE scrip 014025; listing 26-Feb-1997; database says De-listed. | PARTIAL — retrieve operative exit, CIN and ISIN/security-class evidence. |
| SEC-0044 | Bharatpur Nutritional — MCA | Historical CIN candidate; current CIN conversion not established because MCA source inaccessible. | BLOCKED — retrieve authoritative MCA CIN history. |
| SEC-0045 | Bhutta Printing | CSE scrip 012081; listing 06-May-1994; database says De-listed. | PARTIAL — obtain operative exit and issuer/CIN/security-class/ISIN evidence. |
| SEC-0046 | Bhuvan Tripura — CSE | CSE scrip 012053; listing 20-Jan-1995; database says De-listed. | PARTIAL — obtain original CSE exit and issuer/depository master. |
| SEC-0047 | Bhuvan Tripura — SEBI/MCA | Original SEBI circular and MCA historical register unavailable for inspection. | BLOCKED — retrieve original circular and MCA record. |

## Run 11 — SEC-0048 to SEC-0057 (26-Dec-2026, approx. 23:20 IST)

| ID | Issuer | Prior-session finding | Status / next action |
|---|---|---|---|
| SEC-0048 | Blue Diamond Securities — ISIN | SEBI historical ISIN entry does not prove current equity status or CSE continuity; original circular inaccessible. | BLOCKED — retrieve original SEBI circular and current depository lifecycle. |
| SEC-0049 | Blue Diamond Securities — RBI | RBI CoR cancellation does not prove corporate dissolution or equity delisting. | PARTIAL — verify MCA legal status separately from equity/listing history. |
| SEC-0050 | Bonanza Pharmaceuticals | CSE listing/scrip partly established; operative exit and ISIN crosswalk outstanding. | PARTIAL — retrieve CSE exit and issuer/depository ISIN. |
| SEC-0051 | Boss Technologies | Historical CSE identity does not establish legal status or successor. | PARTIAL — verify CIN/current MCA status and primary successor evidence. |
| SEC-0052 | Brother Floratech | Original CSE exit and depository evidence outstanding. | OPEN — retrieve CSE exit and NSDL/CDSL lifecycle records. |
| SEC-0053 | Carbon Composites | Security class and operative delisting evidence outstanding. | OPEN — obtain original exchange order and security-class/ISIN. |
| SEC-0054 | Cauvery Software | CIN and security continuity outstanding. | OPEN — retrieve authoritative MCA CIN history and depository lifecycle. |
| SEC-0055 | Cawnpore Sugar Works | CSE profile/database disagree on listing date/status. | CONFLICT — obtain original CSE admission/suspension/exit orders. |
| SEC-0056 | Chain Impex | CSE profile/database disagree on date/status; 2023 notice is contextual, not individual implementation proof. | CONFLICT — obtain original CSE orders; preserve both observations. |
| SEC-0057 | Chinar Exports | CSE profile/database disagree on date/status; 2023 notice is contextual, not individual implementation proof. | CONFLICT — obtain original CSE orders; preserve both observations. |

**Repository state:** no register/audit commits were made for Runs 10–11 in the recorded session because PR #161 remained divergent from main. This report does not claim primary documents were reopened during this retrospective write.

## Correction — SEC-0065 to SEC-0069

The earlier assistant status message incorrectly said yesterday's five new source assessments were SEC-0065–SEC-0069. The retrieved prior-session record does not support that claim. Those five rows already existed in `issuer-security-history.csv` on main SHA `bd012745047c529006a6ddcc92ec378c5cb03a49`; their presence is not proof they were newly researched yesterday. They are not counted as new work here.

## Next non-duplicative work

1. Re-open primary sources for each blocked/conflicted record and update only fields supported by evidence.
2. Keep conflicting observations separate until an original order/filing resolves them.
3. For each future batch, record exact register blob SHA, changed IDs, row/column counts, unique IDs, insertions/deletions and exact-head CI.
4. Runs 7/8 (Batches 34/35) and Run 13 (Batch 37, SEC-0080/0081) already have separate commits on the verification branch; do not recreate them.
5. PR #161 still requires base/head reconciliation before integration. No main write, merge or deployment is authorised here.

## Fresh primary-source retrievals — 27-Dec-2026

Official CSE/SEBI source pages were fetched again on 27-Dec-2026. These checks confirm only what the page text states; they do not prove legal identity continuity, operative delisting, dissolution, ownership or entitlement.

### CSE and SEBI rechecks for SEC-0021–SEC-0027

- CSE profile `/listi/company/100`: Anand Cotspin scrip 11095, listing 21-Aug-1994, SUSPENDED.
- CSE database `/listi/database/100`: Anand Cotspin scrip 011095, listing 19-Aug-1994, De-listed. Conflict reconfirmed, not resolved. CSE's profile notes data was collated under a SEBI directive dated 04-Feb-2014; retrieval date is not the source's underlying data date.
- CSE database `/listi/database/110`: Arihant Thermoware scrip 011274, listing 28-Sep-1994, De-listed.
- CSE profile `/listi/company/160`: ASEAN 11139 (10-Jul-1996, SUSPENDED); Asha Agro 11107 (28-Sep-1993, SUSPENDED); Ashok Fashions 11044 (19-Dec-1992, SUSPENDED).
- CSE database `/listi/database/170`: ASEAN 11139 (08-Jul-1996, De-listed); Asha 11107 (28-Sep-1993, De-listed); Ashok 11044 (17-Dec-1992, De-listed). ASEAN and Ashok conflicts remain.
- SEBI ISIN directory `isin_a.html`: active fully-paid entries returned for Anand INE532301012; Ankit INE002101017; Arihant INE006601012; ASEAN INE403501013; Asha INE009401014; Ashok INE010501018. These are separate ISIN observations; no CSE scrip or old physical certificate crosswalk is established. The retrieved directory text exposed no publication date.

### CSE database rechecks for SEC-0038–SEC-0057

- `/listi/database/250`: Bemco Jacks 012153, listing 13-Nov-1986, De-listed.
- `/listi/database/290`: Best Boards 012158 (26-Feb-1988); Bharatpur Nutritional 014025 (26-Feb-1997); Bhutta Printing 012081 (06-May-1994); Bhuvan Tripura 012053 (20-Jan-1995); all De-listed.
- `/listi/database/310`: repeated Bhutta/Bhuvan entries; not independent corroboration.
- `/listi/database/340`: Bonanza Pharmaceuticals 012021 (26-Feb-1997); Boss Technologies 012218 (26-Feb-1997); Brother Floratech India 012115 (02-Sep-1996); all De-listed.
- `/listi/database/350`: repeated Bonanza/Boss/Brother entries.
- `/listi/database/370`: Carbon Composites India 013050 (05-Apr-1993); Cauvery Software Engineering System 013076 (08-Sep-1993); Cawnpore Sugar Works 013020 (26-Feb-1997); all De-listed.
- `/listi/database/390`: repeated Carbon/Cauvery/Cawnpore entries.
- `/listi/database/400`: Cawnpore 013020; Chain Impex 013059 (05-Feb-1994); Chinar Exports 013179 (16-Jun-1994); all De-listed.
- `/listi/database/410`: repeated Chain/Chinar entries.
- `/listi/database/420`: Chinar Exports 013179, listing 16-Jun-1994, De-listed.

### Remaining limits

1. These CSE pages are database/profile observations, not original operative delisting orders.
2. Anand, ASEAN, Ashok, Cawnpore, Chain and Chinar profile/database discrepancies remain open. Database-side values are freshly re-observed; no conflict is auto-resolved.
3. Active SEBI ISIN directory entries are separate evidence. No CSE scrip/ISIN/physical-certificate equivalence is inferred.
4. MCA CIN/current status, BSE/DSE crosswalks, NSDL/CDSL lifecycle, issuer-specific RTA mandate and investor entitlement remain separate checks.
5. MCA public-notice and historical-company-list URLs attempted earlier returned HTTP 403; this is an access block, not proof that records do not exist.

The consolidated CSV adds 16 source recheck rows (SRC-11–SRC-26) and updates freshness fields on 19 existing SEC assessment rows where the corresponding source was re-fetched. No main-branch register was changed.

## Original PDF visual checks — 27-Dec-2026

Two primary PDFs were visually inspected after the HTML/text fetch returned no readable PDF lines:

1. **CSE notice CSE/LD/15801/2023**, dated 23-Mar-2023, six pages. Page 1 (PDF page 1) and page 2 (PDF page 2) visually confirm the notice states 217 companies are being delisted under SCRR Rule 21(2)(b), and identify the serial/scrip/name combinations recorded in SRC-27, including SEC-0021–0027, SEC-0038, SEC-0041, SEC-0043, SEC-0045, SEC-0046, SEC-0048, SEC-0050–SEC-0057 and the pre-existing SEC-0065–SEC-0069 rows. This is notice inclusion evidence only; it does not prove individual implementation/effective dates, current legal status, ISIN continuity or entitlement.
2. **SEBI Completion of Recovery Certificate 4382/2021 against Ankit Yarns Limited**, dated 07-Dec-2026. The original PDF states the recovery certificate was drawn on 17-Dec-2021 for Rs.6,14,699 plus interest/costs in a SCORES authentication/investor-grievance matter; because the amount due was paid, the certificate was completed on 07-Dec-2026. This does not prove every investor complaint is resolved or trading has resumed.

The consolidated CSV adds SRC-27 and SRC-28 and updates SEC-0022's freshness/provenance fields. The CSE PDF check is limited to the first two pages; the remaining pages and all 217 entries were not inspected.
