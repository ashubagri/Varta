# Laptop handoff — SEBI identity and annual-report retrieval batches 02–03

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base branch: `main`  
Base SHA: `28dd4cfd42024044f71437b6bbca292653bd181e`  
Working branch: `research/sebi-isin-identity-batch-2026-12-24`  
Draft PR: https://github.com/ashubagri/Varta/pull/135

## Exact commits

- `ab4800b669151a31fec1d30a0f45ee924b304a78` — four SEBI ISIN directory observations in the RTA directory.
- `7da69c1d53f56f2c5da3082e4b5c4f9bb88a971b` — batch-02 SEBI ISIN audit note.
- `68ff7178a71962d57d7873c8c6fedf93d2f65fdf` — original handoff.
- `5f3a8daeb9edb69965984ac9157bca1504770aeb` — verified VFS-0018 current issuer/RTA details.
- `cdf3fe4f4993701c0cc359f942d4539cb05fabed` — two VFS-0018 annual-report rows updated.
- `c202af50154ff3ad40680b363ce2a695502d60df` — batch-03 lineage and annual-report retrieval note.
- This handoff update is the final commit; re-fetch the branch head and workflow status before describing CI.

## Work completed

### Four SEBI ISIN observations

- VFS-0006 AMIGO EXPORTS — INE531101017, SEBI directory ACTIVE.
- VFS-0007 ANKUSH FINSTOCK — INE403101012, ACTIVE.
- VFS-0009 ARROW SECURITIES — INE409601015, ACTIVE.
- VFS-0010 AVR SECURITIES — INE430701016, ACTIVE.
- These are current SEBI ISIN-directory observations only. They do not establish CIN, current exchange listing/trading, uninterrupted historic security continuity, or RTA appointment. All four remain Pending for current RTA recipient.

### One issuer identity/RTA chain and two annual reports

- VFS-0018 historic Dhruv Makhan (India) Limited → Vaghani Techno-Build Limited → Emrock Corporation Limited.
- Current CIN: `L41001GJ1994PLC168513`; BSE scrip 531676.
- Current RTA named in issuer FY2025-26 annual report: Accurate Securities & Registry Private Limited, Ahmedabad address.
- FY2024-25 and FY2025-26 annual reports retrieved from issuer-hosted URLs; detailed review pending.
- RTA email/phone are sourced from FY2024-25 report and carry a re-confirm-before-dispatch caveat.
- FY2021-22 to FY2023-24 annual reports remain open. IEPF-2/IEPF-4 original filing receipts remain unverified.

## Current workqueue impact

- Two of the 331 previously unlocated annual-report workqueue rows now have report URLs; detailed review is still pending. Recount the CSV on the exact final head before publishing the remaining denominator.
- Four additional pending RTA rows have a primary SEBI ISIN source URL but no current RTA contact verified.
- One further historical RTA row (VFS-0018) now has issuer-originated current identity/RTA evidence. Confirm current contact details before dispatch.

## Files changed in this PR

- `data/forgotten-shareholders/issuer-rta-contact-directory.csv`
- `data/forgotten-shareholders/issuer-year-coverage.csv`
- `data/forgotten-shareholders/research/register-audits/sebi-isin-identity-crosscheck-2026-12-24-batch-02.md`
- `data/forgotten-shareholders/research/register-audits/issuer-lineage-and-annual-report-retrieval-2026-12-24-batch-03.md`
- `data/forgotten-shareholders/handoffs/2026-12-24-sebi-isin-identity-batch-02.md`

## Validation and safety

- Both CSVs were re-fetched from the isolated branch before editing and rewritten with proper CSV quote escaping.
- Only the four named SEBI ISIN records and VFS-0018 in the RTA directory were intentionally modified.
- Only VFS-0018 FY2024-25 and FY2025-26 rows were intentionally modified in the annual-report coverage register.
- No IEPF receipt or investor-specific record was retrieved.
- No personal investor data, credentials, external package, model, or API integration was used.
- No main-branch write, merge, production code change, or deployment.

## Next steps

1. Review the two retrieved annual reports substantively, especially IEPF/unclaimed dividend/suspense disclosures.
2. Obtain original issuer-specific IEPF-2/IEPF-4 receipts via authorised public/issuer routes.
3. Continue FY-specific report retrieval for remaining workqueue rows, using exchange/issuer primary sources and preserving no-record/access-blocker distinctions.
4. Continue current identity/RTA verification for remaining historical names, using MCA name-history plus issuer-originated current RTA mandates.
5. Fetch exact final head, CSV counts and CI results. Do not claim checks passed unless the exact final SHA has completed successfully.

## Release state

PR #135 is Draft and unmerged. No merge or deployment. Keep `main` unchanged without explicit approval.
