# Public issuer disclosure research protocol

Status: **Operational process defined; nationwide collection remains in progress**

## Research unit

One evidence row represents one public document or a specific disclosure within it. Coverage is measured by issuer × financial year × document type, not by an unverified total company count.

Prioritise:
1. Issuer annual reports and investor-relations archives.
2. BSE/NSE issuer filings and corporate-action notices.
3. Issuer/RTA public unclaimed suspense account notices and claim contacts.
4. Official MCA/IEPF public search and filing references that do not expose restricted personal data.
5. SEBI, NSDL, CDSL, courts, NCLT and IBBI official orders/notices.

## Permitted public fields

Issuer name, CIN, ISIN, exchange code, FY, document type, filing/publication date, official source URL, page/section, aggregate number of shareholders, aggregate number of shares, aggregate amount, status of the disclosure, reviewer, retrieval date and evidence note.

Do not copy names of investors, joint holders, legal heirs, folios, DP/client IDs, PAN/Aadhaar, bank details, addresses, signatures or certificate images into public data.

## Evidence states

- `Located — pending review`: source found but not checked.
- `Verified — primary`: issuer/regulator/exchange/depository/court primary source inspected.
- `Verified — secondary`: reliable secondary reproduction only; never equivalent to primary.
- `Conflicting`: two sources disagree; preserve both and explain.
- `Not located`: searched documented sources and not found; not proof of non-existence.
- `Restricted`: source exists but access is not public/authorised.
- `Not applicable`: reason documented.

## Extraction checklist

For every record:
- Confirm legal issuer identity separately from security identity.
- Capture exact document title, URL, publication date, FY, page/paragraph/table and retrieval date.
- Extract aggregate values exactly as reported; retain units and whether shares are physical/demat/suspense.
- Record whether figures are as at year-end, filing date or another date.
- Keep unpaid dividend, shares in suspense, shares transferred to IEPF and unclaimed dividends as separate measures.
- Reconcile totals only when definitions and dates match.
- A missing table is not zero; use `Not located` or `Not disclosed`.
- Have a second reviewer check material numbers before publication.

## IEPF caution

IEPF-2 and investor-wise IEPF-4 data must not be treated as public bulk datasets where access is restricted. VARTA may link to official search services and index issuer-level aggregate facts from public annual reports/filings. Never bypass CAPTCHA, login or access restrictions.

## Section 124 caution

Track dividend transfer date, seven-year unclaimed period and the statutory share-transfer test separately. Do not calculate an investor's deadline from an annual-report aggregate or incomplete history. Verify the applicable Companies Act and rules as at the event date.

## Coverage reporting

Publish denominators and numerator counts: issuer count in the defined cohort, financial years in scope, document types expected, documents located, documents verified, restricted, not located and not yet checked. Do not present an empty or unsearched cell as “no filing”.
