# Corporate-action entitlement engine — design and limitations

**Status:** synthetic implementation; not a live claimant calculation service.  
**Source vintage:** no issuer-specific corporate-action records ingested in this batch.  
**Evidence classification:** implementation/test fixtures are synthetic; real corporate-action evidence remains not checked.

## Purpose

The entitlement calculator performs exact-ratio arithmetic for bonus, split, rights, merger and demerger events. It accepts an eligible quantity, a published ratio, effective date, explicit rounding policy and at least one evidence reference.

Formula:

`eligible quantity × ratio numerator ÷ ratio denominator`

It uses rational arithmetic, preserves the fractional remainder and returns `quantity_status=calculated_only` and `actual_allotment_confirmed=false` for every calculation.

## Required evidence before a real calculation

- Primary issuer, exchange, tribunal/court or depository document identifying the action.
- Exact security/issuer identity and the old-to-new security relationship.
- Record/entitlement date and effective date as stated in the source.
- Ratio, eligibility conditions and fractional-entitlement treatment.
- Source title, URL, publication date, retrieval date, page/row and file hash where available.

## What this module does not prove

A calculated entitlement does not prove allotment, credit, dispatch, ownership, continued holding, dividend payment, transfer to IEPFA or current claim eligibility. Those require independent issuer/RTA/depository/authority evidence and separate ledger entries.

## Rounding

The caller must specify `floor`, `half_up` or `ceiling`. The selected policy is stored in the result; the module does not decide which policy a particular scheme legally requires. Fractions are preserved relative to the selected whole-share result.

## Privacy boundary

The module accepts synthetic/public event inputs only. Do not put client folios, certificate identifiers, distinctive-number ranges, personal documents or investor-wise restricted IEPF data into public fixtures or repository files. Private case records remain outside GitHub.

## Next integration

Connect the calculation output to a private evidence ledger. Add a distinct allotment-confirmation record with its own source reference, date, quantity and verification status. Never overwrite the calculated entitlement with a confirmed quantity.
