# Official MCA IEPF source register

**Scope:** public issuer-level filing guidance for VARTA Case Intelligence. This register does not contain investor-wise rows or client case evidence.

**Retrieval date:** 2026-12-19. **Source vintage:** live MCA pages retrieved on this date; pages do not display a clear publication/update date for every FAQ entry. Preserve that limitation.

## Source records

| Source ID | Publisher / title | Document date | URL | Page / section | Finding | Status |
|---|---|---|---|---|---|---|
| MCA-IEPF-FAQ | Ministry of Corporate Affairs, IEPF FAQ | Not stated on page; retrieved 2026-12-19 | https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html | FAQ, form IDs and V3 changes | IEPF-1 covers amounts credited / transfers on account of shares transferred; IEPF-1A covers amounts credited; IEPF-2 covers unclaimed/unpaid amounts and nodal officer details; IEPF-4 covers shares transferred and information about shares and unclaimed/unpaid dividend not transferred; IEPF-5 is claimant application to Authority. FAQ says investor-wise Excel is a mandatory attachment for IEPF-1, IEPF-2 and IEPF-4 and validates totals entered in form. | verified for form-purpose descriptions; not claimant-level evidence |
| MCA-IEPF-KITS | Ministry of Corporate Affairs, IEPF Services / instruction kits | Displayed upload date 2025-10-07 for listed kits; retrieved 2026-12-19 | https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html | Service table | Official service page lists current instruction kits and upload dates; consult the relevant kit for field-level requirements before building form-specific extraction. | verified for listing and displayed upload dates |
| MCA-IEPF-SERVICES | Ministry of Corporate Affairs, IEPF related services | Not stated on page; retrieved 2026-12-19 | https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html | Start Filing | Lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, search unclaimed/unpaid amounts and shares, and nodal officer details as separate services. | verified for service separation |
| MCA-NODAL-LOOKUP | Ministry of Corporate Affairs, Details of Nodal Officer & Deputy Nodal Officer | Not stated on page; retrieved 2026-12-19 | https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html | Disclaimer below search facility | MCA says lookup uses latest IEPF-2 submitted by companies and should not be used for legal purposes; claimants are advised to verify details through the concerned company's nodal officer. | verified for disclaimer; current contact still needs direct verification |

## Product rules derived from the sources

1. Never conflate IEPF-2, IEPF-1/1A and IEPF-4: their declared purposes differ.
2. An aggregate amount, a company-level IEPF form, an investor-wise attachment row and an actual bank/fund credit are separate evidence objects. Do not treat one as proof of another.
3. Preserve form number, SRN, company identity, filing date, reporting period, investor-row locator and source file hash when lawfully available in a private case environment. Investor-wise rows must never be placed in this public repository.
4. MCA's nodal-officer lookup is a routing lead, not conclusive legal evidence of the current responsible contact. Re-verify directly with the issuer before client correspondence.
5. An amount lacking issuer/folio/company-wise filing identifiers must remain unidentified; similarity of amount, name or address is not an issuer identity edge.

## Limitations

- No investor-wise attachments were downloaded or stored for this register.
- No issuer was inferred for any unidentified amount.
- The live FAQ does not provide a stable publication date for all entries; retrieval date is recorded separately.
- This register records public form guidance only; it does not establish payment, transfer, share allotment, ownership or any claimant entitlement.
- Source content hashes were not available from the retrieved HTML page metadata; no hash is fabricated.

## Next integration action

Implement source-aware parsers that retain the above form distinctions and provenance fields, then validate them against synthetic fixtures. Keep all real investor rows and uploaded source files in a separately secured private store.


## Additional MCA data-framework classification — retrieved 2026-12-19

| Source ID | Publisher / title | Document date | URL | Page / section | Finding | Status |
|---|---|---|---|---|---|---|
| MCA-DATA-FRAMEWORK-20261120 | MCA Corporate Data Management Portal, Data Framework Datasets for upload | PDF filename dated 2026-11-20; retrieved 2026-12-19 | https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf | p.1, dataset rows 1–3 | The document classifies Corporate Entity and Compliance Master (IEPF-2), Financial Transaction and Remittance Details (IEPF-1), and Share Transaction Details (IEPF-4) as Restricted Access (CAT-3). The IEPF-4 dataset description includes investor-wise names, addresses, PAN/Aadhaar/passport details, folio/DP identifiers and accrued benefits. | verified for the published dataset catalogue's classification; does not grant access or establish that a particular filing/row is obtainable |

### Access and privacy consequence

- Do not design public scraping, indexing or search around investor-wise IEPF-4 rows or restricted IEPF transaction datasets.
- Public VARTA research may retain issuer-level filing metadata and publicly disclosed aggregate information where lawfully accessible, with source and vintage limitations.
- Any investor-level material supplied by a claimant or lawfully accessed for an authorised case must remain in an independently secured private environment, with purpose limitation, access controls, audit and retention policy. The public Git repository is not that environment.
- Treat CAT-3 as a source-access classification in the MCA catalogue, not as a claim that VARTA has access or that all historical filings are unavailable publicly.

## Additional current IEPF workflow reference

MCA's claimant FAQ for IEPF-5 describes online filing, SRN generation, communication to the company/bank, dispatch of physical documents and subsequent postal-receipt entry in the claimant dashboard. Record this as the current published workflow reference, but re-check the relevant instruction kit and current portal before any client action: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html (retrieved 2026-12-19; no separate publication date displayed).
