# Laptop handoff — SEBI ISIN identity batch 02

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base branch: `main`  
Base SHA: `28dd4cfd42024044f71437b6bbca292653bd181e`  
Working branch: `research/sebi-isin-identity-batch-2026-12-24`

## Exact commits

- `ab4800b669151a31fec1d30a0f45ee924b304a78` — updated four rows in `data/forgotten-shareholders/issuer-rta-contact-directory.csv`.
- `7da69c1d53f56f2c5da3082e4b5c4f9bb88a971b` — added `data/forgotten-shareholders/research/register-audits/sebi-isin-identity-crosscheck-2026-12-24-batch-02.md`.
- This handoff is a separate final commit; re-fetch branch head before relying on CI results.

## Work completed

- Four records (VFS-0006 AMIGO EXPORTS, VFS-0007 ANKUSH FINSTOCK, VFS-0009 ARROW SECURITIES, VFS-0010 AVR SECURITIES) now cite SEBI's alphabetical ISIN directory.
- Captured the exact issuer labels, ISINs and ACTIVE directory status displayed by SEBI.
- Kept current issuer/CIN/RTA/contact fields blank and verification status Pending. ISIN directory status does not prove current listing/trading, continuity from the historical notice, or RTA appointment.
- No annual-report status or URL was changed. No IEPF receipt was retrieved.
- No external package, model, API credential, production code, personal investor data, merge or deployment was involved.

## Validation

- The source CSV was re-fetched from the isolated branch before modification.
- Exactly four intended VARTA IDs were modified; no other rows were intentionally changed.
- CSV was serialized with RFC-style double-quote escaping.
- The audit note records primary-source URLs and limitations.
- CI has not yet been checked for the final branch head; do not describe checks as passed until exact-head results are fetched.

## Remaining work

1. Search primary MCA master-data/name-history evidence for the four and remaining 64 pending historical records.
2. Independently establish current BSE/NSE listing or delisting/security history.
3. Verify current issuer-appointed RTA from issuer-originated sources.
4. Continue FY-specific annual-report retrieval for the 331 outstanding rows. SEBI's 1999 vanishing-company notice is historical context, not proof of no later filing.
5. Preserve fail-closed handling: no invented identity bridge, no generic RTA, no access-control bypass.

## Release state

Draft PR only; no merge or deployment. Do not change `main` without explicit approval.
