# VFS-0105 identifier-integrity resolution — 30 December 2026

**Repository:** `ashubagri/Varta`  
**Main baseline used by this PR:** `bd012745047c529006a6ddcc92ec378c5cb03a49`  
**Question:** Why is VFS-0105 absent from the issuer-verification register?

## Finding

VFS-0105 is not an unexplained missing issuer row. It was intentionally consolidated as a duplicate CILSON Finance identity under the original 1999 SEBI cohort ID VFS-0014.

### Repository evidence

1. Commit `6e68905a272d2c3a5756f35d52330c16482e9821` (23-Dec-2026), **Consolidate CILSON issuer identity and repair listing evidence IDs**:
   - The commit records that CSE scrip 13069 had been split across VFS-0014 and VFS-0105.
   - MCA historical NBFC register row 5429 identifies CIN `L65921DL1994PLC056823`, incorporation 10-Jan-1994 and registered office E-2/3 Malviya Nagar, New Delhi.
   - The CSE profile shows the same address and scrip 13069; the 2023 CSE notice uses the same scrip/name.
   - The commit consolidated the identity under VFS-0014, reassigned the VFS-0105 observation, SEC-0058 and HLE-0043 to VFS-0014, and merged the duplicate verification row.
   - It preserved HLE-0004 and HLE-0043 as separate source observations with differing listing dates/status snapshots; it did not collapse the chronology.
2. Commit `d3396893f6bcc839bd01dd8eae8a9252a09ead68` (23-Dec-2026), **Restore VFS-0106 after CILSON verification merge**:
   - The post-commit integrity check confirms VFS-0105 was the duplicate row removed by consolidation.
   - The separate VFS-0106 CILSON Organics issuer row was restored.
   - The resulting issuer-verification register is 136 rows / 136 unique VFS IDs, with VFS-0105 absent and VFS-0106 present.

## Disposition

**CON-12 — CORRECTED / CLOSED for identifier integrity.**

- VFS-0014 remains the original cohort ID for the CILSON Finance record.
- VFS-0105 remains absent as the duplicate identity alias.
- VFS-0106 remains a separate issuer record for CILSON Organics Limited.
- Do not recreate VFS-0105 or infer a new issuer.
- The certified MCA legal-name-history gap for CILSON Finance and any security/ISIN continuity questions remain separate open research items. This resolution closes only the ID-integrity question.

No current-main register or Finder behavior is changed by this audit note.
