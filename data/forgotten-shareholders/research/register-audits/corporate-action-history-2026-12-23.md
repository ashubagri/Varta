# Individual register audit — corporate-action-history.csv

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `b7f3184c96d6f42491dea8b731ac0307962273e5`  
**Register:** `data/forgotten-shareholders/corporate-action-history.csv`  
**Scope:** eight issuer/security event rows; not investor-level entitlements.

## Structural and key-integrity results

- 8 data rows; 8 populated source-title fields; 8 source_url cells; 13 distinct URL targets after splitting semicolon-separated references; 7 issuer-name labels; 0 exact duplicate full rows.
- A critical duplicate key was found: `CA-0003` identified both the India Glycols proposed split and the Radico Khaitan historical reverse-merger/name event.
- Reassigned only the Radico event to `CA-0008`; India Glycols retains `CA-0003`. Added a regression test requiring all 8 action IDs to be nonblank and unique and asserting the Radico row uses `CA-0008`.
- The `CAH-0004` prefix on the Charms event is retained as an existing identifier; it remains unique. No event dates or quantities were changed in this key correction.

## Source-access pass

All 13 distinct source URL targets were attempted on 23-Dec-2026. Six returned readable content; seven returned access errors. A reader error is not proof that a URL is dead. No login/CAPTCHA bypass was attempted.

Readable sources included:
- BSE Limited's NSE-hosted 12-May-2025 bonus record-date filing: issuer/CIN, ISIN, 2:1 ratio, 23-May-2025 record date and 26-May-2025 deemed allotment are directly stated.
- Interactive Financial Services' BSE-filed 13-Jan-2025 board outcome: issuer CIN/ISIN, 13:10 rights issue, ₹30 issue price, 17-Jan-2025 record date, opening/closing dates and aggregate issue terms are stated. The individual shareholder's application/allotment is not established by this aggregate notice.
- Jullundur Motor Agency's NSE 11-Dec-2026 buyback extinguishment filing: confirms 12,59,754 shares extinguished, payment completion on 08-Dec-2026, 12,57,654 demat and 2,100 physical shares; the filing includes CDSL and RTA annexures.
- JMA's issuer buyback page lists the 2026 buyback documents.
- JMA's NSE 12-Nov-2026 board outcome and 31-Jul-2026 record-date filing were readable; the latter states the 18-Aug-2026 dividend record date and payment deadline on or before 23-Sep-2026.

The following source targets were not readable in this pass: Vesuvius BSE filing, India Glycols BSE filing, Charms annual report, IFSL issuer Letter of Offer and annual report, JMA RTA physical extinguishment certificate, and Radico issuer MOA/AOA and FY2023-24 annual report. Their source claims remain subject to direct source verification; the error is not interpreted as evidence of a dead link.

## Event-by-event limitations retained

1. **Vesuvius India (CA-0001):** 1:10 split is recorded; pre-action/old ISIN still missing. Do not claim full security continuity.
2. **BSE Limited (CA-0002):** NSE filing directly confirms 2:1 bonus ratio, 23-May-2025 record date and 26-May-2025 deemed allotment. Holder eligibility still depends on record-date position.
3. **India Glycols (CA-0003):** proposed 1:2 face-value split only; no record date/effective date in the cited board-approval source. Exclude from completed-event calculations.
4. **Charms Industries (CAH-0004):** issuer annual report is the cited basis for NCLT/ROC and BSE listing chronology, but direct retrieval failed in this pass. Corporate-action execution/depository credit after listing approval remains to be independently checked. Keep share-count preservation statement tied to the scheme/issuer disclosure, not a depository confirmation.
5. **Interactive Financial Services (CA-0005):** BSE-filed board outcome confirms rights-issue terms and aggregate size; issuer Letter of Offer and annual report were reader-inaccessible in this pass. Individual application, renunciation, payment, allotment and credited quantity remain unproven. The unresolved SEBI-directory ISIN INE395601011 must not be merged with INE064T01018.
6. **Jullundur Motor Agency buyback (CA-0006):** NSE filing directly confirms aggregate extinguishment and payment completion. The RTA certificate link was not readable, though the issuer buyback page lists the buyback document set. No individual tender allocation/payment is inferred.
7. **JMA dividend (CA-0007):** record-date filing and Q2 outcome support aggregate approval/payment during September 2026; exact payment date and any holder-level unpaid residual remain unresolved.
8. **Radico Khaitan historical reverse merger (CA-0008):** issuer-published ROC/BIFR document remains the recorded source but was not readable in this pass. This is a legal-identity event, not a share multiplier. Individual pre/post-merger certificate mapping and holder allotment remain unverified.

## Audit conclusion

The register's duplicate event-key defect is fixed and regression-tested. The 13 source targets have been individually attempted; 6 are readable and 7 remain reader-inaccessible. The register is therefore **individually source-access audited with outstanding source-retrieval and event-specific evidence gaps**, not fully primary-verified. A proposed split, legal-identity event, completed corporate action and aggregate dividend payment must remain distinct. No investor-level ownership, entitlement, payment or depository credit is inferred.
