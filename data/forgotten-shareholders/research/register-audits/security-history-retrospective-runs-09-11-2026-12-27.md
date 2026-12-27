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
