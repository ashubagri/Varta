# VARTA Case Intelligence — operating model

**Status:** foundation specification and validation prototype  
**Purpose:** turn real shareholder-recovery work into a repeatable, evidence-led workflow.

## Product boundary

VARTA has two separate data domains:

1. **Public research domain:** issuer-level company identity, exchange lifecycle, corporate actions, public annual reports, issuer-level IEPF disclosures, public RTA contacts and source provenance.
2. **Private client domain:** claimant identity, folios, certificate images, distinctive numbers, addresses, signatures, bank records, personal correspondence, client instructions and case-specific claim documents.

The public GitHub repository may contain the schema, generic workflow, public issuer evidence and synthetic tests only. It must never contain client uploads, claimant personal data, private case records, credentials or investor-wise IEPF schedules. A schema or template is not a secure case-management service. Do not accept live client documents until a separate authenticated, encrypted, access-controlled storage service and retention/audit controls have been implemented and reviewed.

## Case lifecycle

1. **Intake:** assign an opaque case reference; record consent/authority to act; inventory supplied documents without copying sensitive values into public research.
2. **Document registration:** store original bytes in private storage; calculate SHA-256; record file type, page count, received date, source/issuer and access scope.
3. **Extraction:** OCR into a draft transcript with page/region references. A human must confirm extracted names, folios, certificate numbers, quantities and dates.
4. **Evidence ledger:** connect each claim or objection to evidence, source, page/row, verification state, contradiction, missing proof and next action.
5. **Issuer identity:** resolve legal entity using CIN and primary MCA/issuer evidence. Record former names, exchange identifiers, ISINs and RTA only with source-backed edges.
6. **Ownership reconstruction:** reconcile folio/certificate/distinctive-number records and dated corporate actions. Show formula, ratio, rounding and source for every calculated quantity. A computed entitlement is not proof of allotment.
7. **Dividend and IEPF:** maintain a financial-year ledger distinguishing declared, due, paid, unpaid, transferred and not verified. An absent acknowledgement is not proof of non-payment; a public disclosure is not automatically an original IEPF filing.
8. **Objection resolution:** map each RTA objection to the requirement, evidence already supplied, unresolved deficiency and a precise question or draft response. Never promise that an alternative document will be accepted.
9. **Authority routing:** identify issuer, RTA, IEPF Authority, exchange or other authority from the actual record and current official sources.
10. **Dossier:** assemble chronology, holdings reconciliation, dividend/IEPF ledger, evidence index, unresolved issues, document checklist and a draft representation for client approval.
11. **Outcome:** record dispatch proof, acknowledgement, response, further objections and final outcome in private storage.

## Evidence status vocabulary

- `verified`: the specific proposition is directly supported by an inspected primary source.
- `partial`: evidence supports part of the proposition, but a required link is missing.
- `unverified`: no sufficient evidence has been inspected.
- `conflicting`: credible sources disagree; preserve both and explain the conflict.
- `restricted`: source exists but access is blocked or restricted.
- `not_checked`: work has not yet been performed.

Do not use a numerical confidence score as a substitute for explaining the evidence chain.

## Unidentified-amount rules

- Treat every amount as a separate lead with its own immutable lead ID.
- Do not combine amounts because the shareholder name or address looks similar.
- Do not attribute an amount to an issuer without a primary company identifier or a defensible chain of primary evidence.
- Keep the result `unidentified` when company/folio fields are absent.
- Record exactly which original company-wise IEPF-2, IEPF-1/1A, IEPF-4 or issuer register would resolve the gap.
- After issuer identification, independently establish the original holding, corporate actions, shares transferred, dividends, successor security and responsible authority.

## Pilot acceptance scenarios (anonymised)

### Scenario A — registrar objections

A historic issuer letter and certificate support an ownership lead; a bank-verified identity/signature form has been submitted; the RTA still alleges a specimen mismatch; an old address is supported by issuer correspondence; a historic dividend acknowledgement is unavailable.

Expected system behaviour:
- keep each objection separate;
- distinguish documents supplied from documents accepted;
- request the RTA to identify the specific specimen discrepancy and additional verification required;
- ask the RTA/issuer to reconcile its own dividend ledger;
- do not fabricate a dividend receipt or mark the claim resolved;
- independently reconcile the original allotment and later quantity using primary corporate-action evidence.

### Scenario B — unidentified amount

An imported public-record screenshot shows an amount but omits company and folio identifiers. Other records with similar claimant details exist for different issuers.

Expected system behaviour:
- preserve each amount as a separate lead;
- keep issuer status unidentified;
- prohibit fuzzy name/address similarity from creating an issuer link;
- request the original company-wise filing or other primary issuer identifier;
- only after issuer identification, investigate holding, successor shares, dividends and authority routing.

## Security and governance checklist before live case intake

- authenticated user accounts and least-privilege roles;
- encryption in transit and at rest, with managed key rotation;
- private object storage, signed short-lived document access and malware scanning;
- no PII in URLs, analytics, public logs, client-side source maps or Git history;
- audit log for every view, edit, export and disclosure;
- explicit client consent/authority and purpose limitation;
- retention/deletion schedule and secure backup deletion;
- export controls and human approval before sending any letter or filing;
- incident response and access revocation procedure;
- independent security and privacy review.

## Current implementation boundary

This branch adds a data contract, CSV template, validation utility and synthetic unit tests. It does **not** implement secure document upload, OCR, user authentication, private storage, legal advice, email delivery or external claim submission.
