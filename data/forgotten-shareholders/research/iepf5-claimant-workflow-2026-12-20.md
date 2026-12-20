# IEPF-5 claimant workflow — product rules and evidence checkpoints

**Research retrieved:** 2026-12-20  
**Source status:** Official MCA/IEPFA guidance; dynamic web pages and an official instruction kit. Re-check the live guidance before a claimant acts.  
**Privacy:** This note describes public process requirements only. It contains no claimant records or investor-wise filing rows.

## Primary sources

1. **MCA, “FAQs for filing new IEPF-5 - Claimant”**  
   URL: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html  
   Publication date: not displayed on the retrieved page; retrieved 2026-12-20.  
   Relevant sections: questions 4–9 and 20–22.  
   Status: **verified as current published guidance on retrieval date**; operational portal behaviour can change.

2. **MCA, “IEPF related services”**  
   URL: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html  
   Publication date: not displayed; retrieved 2026-12-20.  
   Relevant content: links to IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, unclaimed/unpaid amount and share search, and nodal officer details.  
   Status: **verified as a live service directory**; availability of individual records is not inferred.

3. **IEPFA, “Instruction Kit for Form No. IEPF-5”**  
   URL: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-5-20240718.pdf  
   Document date/version indicated by URL: 2024-07-18; retrieved 2026-12-20.  
   Relevant page: printed page 2 (application process).  
   Status: **official historical instruction kit**; use the current MCA claimant FAQ for later V3-specific changes.

4. **MCA, “IEPF” FAQ**  
   URL: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html  
   Publication date not displayed; retrieved 2026-12-20.  
   Relevant content: V2/V3 process distinctions and IEPF form purposes.  
   Status: **verified as published guidance on retrieval date**.

## Claimant workflow controls for VARTA

The current MCA claimant FAQ says IEPF-5 is an online web form on MCA21 and directs users to the V3 platform for registration/upgrade. It describes this sequence:

1. Register or upgrade the MCA user account to V3.
2. Open MCA Services → IEPF-related Services → IEPF-5.
3. Complete and submit the web form; retain the generated SRN and acknowledgement.
4. Use the generated indemnity bond and prepare the supporting documents specified by the current instructions.
5. Intimate the relevant company/bank about the IEPF-5 filing.
6. Dispatch the required physical documents to the company/bank where applicable.
7. Enter the postal receipt date and upload dispatch proof in the claimant dashboard.
8. Track the SRN and subsequent e-verification status.

The FAQ explicitly says dispatch proof and postal receipt details are required for the claim to be treated as finally submitted and moved to “Pending for E-Verification Report”. VARTA must therefore model **web-form submission**, **company/bank intimation**, **physical dispatch**, **proof-of-dispatch upload**, and **e-verification** as separate states. An SRN alone must not be labelled as completed submission or successful claim.

The FAQ also states that the company/bank provides the e-verification report and that a separate SRN is required for each company in amalgamation/demerger cases. The dossier must not collapse multiple issuer claims into one merely because there is a corporate relationship.

## Evidence-ledger fields and states

For each filing workflow event, retain:
- event name and event date;
- claimant-supplied evidence reference (private vault only);
- official source URL, source title, retrieved date and relevant FAQ question/page;
- status: `verified`, `partial`, `unverified`, `conflicting`, `restricted`, or `not_checked`;
- what the evidence proves and what it does not prove;
- next action and responsible actor (claimant, company/bank, IEPF Authority);
- human-review and approval timestamps.

Do not infer:
- dispatch merely from an SRN;
- receipt merely from a dispatch label;
- company/bank verification from a claimant upload;
- IEPF approval or refund from an e-verification status;
- actual shares or dividend entitlement from a search result without issuer-level primary evidence.

## Product acceptance tests to add

1. An SRN exists but no dispatch proof is supplied → filing state remains **submitted; dispatch proof outstanding**, not fully submitted.
2. Dispatch date is supplied but postal receipt evidence is absent → **partial**, with a request for the missing receipt/proof.
3. Postal receipt proof is uploaded → mark dispatch evidence as **provided**, not proof that the company received/accepted the claim unless delivery/receipt evidence supports that.
4. Company/bank e-verification is pending → do not mark claim approved.
5. Two successor/related companies are involved → require separate issuer claim records/SRNs, each with its own identity and evidence chain.
6. Missing dividend acknowledgement → do not fabricate a receipt; request the issuer/bank ledger reconciliation and preserve the deficiency as unresolved.

## Access and privacy boundary

The MCA service directory exposes public form entry points and a search service, but this does not authorise bulk extraction or publication of investor-wise rows. Keep claimant uploads, folios, certificates, addresses, signatures, bank details, SRNs and investor-specific IEPF extracts in a future authenticated private case vault only. No such live vault is implemented by this research note.

## Limitations

- The MCA FAQ is a dynamic page without a displayed publication date in the retrieved content; retrieval date is recorded above.
- The 2024 instruction kit predates the later V3 FAQ and must not override current V3 directions.
- This is workflow research, not legal advice and not confirmation of any particular claimant's eligibility, issuer, holding or refund.
- No portal submission, email, company contact or representation was made.
