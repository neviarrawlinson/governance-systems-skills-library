**No. Neither the reports nor the letter supports payroll at December 31, 2026.** The SOC 1 covers Larkspur Core, which you left on July 31, and its opinion is qualified, so it is not clean. The SOC 2 names the right system but does not address financial reporting, and the bridge letter is about Core.

### SOC Report Summary

**Vendor and System:** Larkspur Payroll, "Larkspur Core payroll processing"  
**Report:** SOC 1, Type 2  
**Period:** October 1, 2025 to June 30, 2026  
**Auditor and Opinion:** Venn Ashdown LLP (licensed, peer reviewed). Qualified: Objective 4, access to payroll systems, was not achieved.  
**Mode:** Report  
**Stated Use and Main Need:** SOX assessment. Main need: payroll controls worked at December 31, 2026, when you ran on Larkspur Next.  
**Recommended Decision:** **Do Not Rely**  
**Primary Reason:** The SOC 1 covers a system that you stopped using five months before year end. Nothing provided shows that Larkspur Next's payroll controls worked.

This is about the evidence. It does not mean that Larkspur Next's controls failed, or that you should leave Larkspur.

### What the Report Supports

| Need | Dates Needed | Supported? | Why |
|---|---|---|---|
| **Main need:** payroll controls at year end (Larkspur Next) | December 31, 2026 | No | The SOC 1 is for Core. The SOC 2 is the wrong type for this need. |
| Pay and tax calculation (Core) | January 1 to July 31, 2026 | In Part | Supported January 1 to June 30: 0 of 45 failed. July is not supported by tests. The change approval exceptions weaken this support. |
| Access limited to authorized people (Core) | January 1 to July 31, 2026 | No | Objective 4 was not achieved, and July was not tested. |
| Payroll tax filing (Tessaly) | January 1 to December 31, 2026 | No | Carved out, and you have no evidence from Tessaly. |
| Security of payroll data (Larkspur Next) | August 1, 2026 to today | Unknown | You have only the SOC 2 opinion page. |

**What it can still be used for:** evidence on Core's pay and tax calculation for January 1 to June 30, 2026, and a list of access and change risks to check on Larkspur Next.

### Scope and Period

| Check | In the Report | What You Use or Need | Result |
|---|---|---|---|
| System | Larkspur Core | Core to July 31, Larkspur Next from August 1 | Support ends at the move at the latest. The move itself is not covered. |
| Period | October 1, 2025 to June 30, 2026 (9 months) | January 1 to December 31, 2026 | Six months of the fiscal year overlap. |
| Completeness | Opinion and test extracts | Full report | Management's assertion, full system description, and list of expected subcontractor controls: Not provided |
| Bridge letter | Signed September 22, 2026 by an account executive. Claims Core through December 31. | Larkspur Next at December 31 | Wrong system. No credit after September 22, and little before it because of the signer. |
| SOC 2 Type 2 | Larkspur Next, Security only, January 1 to September 30, 2026, unqualified. Auditor: Not provided. | Financial reporting controls at year end | Right system, wrong type of report. It cannot replace a SOC 1. |

**Gap arithmetic**

- June 30 to December 31, 2026 = 6 months. A letter alone would not be enough even if you had stayed on Core.
- July 1 to July 31 = 1 month on Core with only the weak letter: not supported by tests.
- August 1 to December 31 = 5 months on Larkspur Next: no SOC 1 coverage.

The letter offers a statement about Core up to September 22. It does not cover Larkspur Next, year end, or any test results.

### Exceptions

All of these relate to Core. Whether Larkspur Next shares the controls is Not provided.

| Control | Failed / Tested | Effect on You | Vendor's Response | What Reduces It | Rating |
|---|---|---|---|---|---|
| Access removed within 1 day (Objective 4, qualified) | 5 / 25 (20%), longest 61 days | People who had left could still reach payroll systems. | Not provided | Nothing shown. You did no user access review in 2026. Lower to Medium only with proof that the late accounts were not used, or that your register review would catch unauthorized changes. | High |
| Changes approved before release | 2 / 40 (5%) | An unapproved change could alter pay or tax results. | "Approvals were given verbally. We have reminded staff." Not a tested fix. | The calculation test (0 of 45) and your register review may help, but neither is shown to catch the same error. Proof that the two changes did not affect pay, or were tested, would lower it to Medium. | High |
| Emergency restore of payroll data | Not tested: "No occurrence in the period" | Not a pass. It affects recovery, not the main need. | Not provided | Not needed for this use | Low |

Pay and tax calculation had no exceptions (0 / 45).

### Controls That You Must Run

These come from the Core report. The list for Larkspur Next is Not provided.

| Control Expected | Applies? | Your Control and Owner | Evidence | Gap |
|---|---|---|---|---|
| 1. Review the payroll register before each release | Yes | Monthly review, payroll manager | Signed for 10 of 12 months | August and September are missing, the first two months on Larkspur Next. If payroll is released more than monthly, a monthly review also misses releases. |
| 2. Tell Larkspur within 1 day when an administrator leaves | Yes | Not provided | None. Two administrators left in 2026. | Nobody knows when Larkspur was told, or whether access was removed. |
| 3. Review Larkspur user access every quarter | Yes | Owner not provided | Last review November 2025 | No review in any quarter of 2026. |
| 4. Review Larkspur Time Clock edits | No, you do not use it | Not needed | Not needed | None |

### Subcontractors

| Subcontractor | What It Does for You | Included or Carved Out | Evidence | Gap |
|---|---|---|---|---|
| Tessaly Tax Services | Files your payroll taxes | Carved out | None | Nothing shows that taxes were filed correctly and on time. |
| Cloudmere | Hosts the payroll system | Carved out | None | No evidence on hosting controls. Its role for Larkspur Next needs confirming. |

### Issues and Actions

Owners and dates are recommendations. Your filing date was not provided, so move them earlier if needed.

| Issue | Rating | Action | Owner | Due |
|---|---|---|---|---|
| 1. No evidence for Larkspur Next from August 1 to year end, including the move | High | Request a SOC 1 Type 2 that covers Larkspur Next. In parallel, test directly: recalculate a sample of pay and tax from August to December, reconcile payroll to the ledger and bank, and check the data moved from Core. | Controller, with SOX lead | Request January 15; testing January 29, 2027 |
| 2. Core access objective not achieved | High | Get the five late removals and any activity on those accounts. Ask whether Larkspur Next shares the process. | SOX lead | January 22, 2027 |
| 3. Your own access controls have no 2026 evidence (expected controls 2 and 3) | High | Get the removal dates and activity logs for both administrators. Review all current access now. A review done now does not show that the control ran in 2026. | Payroll manager, with IT security | January 19, 2027 |
| 4. Two unapproved changes on Core | High | Get the change details and proof of their effect on pay. | SOX lead | January 22, 2027 |
| 5. No evidence on Tessaly's tax filing | High | Get Tessaly's SOC 1 or Larkspur's review of it. Match 2026 filings and payments to tax agency records. | Payroll tax lead | January 29, 2027 |
| 6. Register reviews missing for August and September | Medium | Find the signed originals. Do not recreate or backdate them. If they are missing, reconcile both months to the ledger and bank. Raise to High if that cannot be done. | Payroll manager | January 19, 2027 |
| 7. No evidence on Cloudmere | Medium | Get its SOC report or Larkspur's review of it. | Vendor manager | January 29, 2027 |
| 8. Only the opinion page of the SOC 2 | Low for SOX | Get the full report, including test results. | Vendor manager | January 22, 2027 |
| 9. Restore not tested | Low | Ask for a restore test result. | Vendor manager | February 26, 2027 |

### Questions for the Vendor

1. Is there a SOC 1 Type 2 for Larkspur Next? What period does it cover, or when will it be issued?
2. Which access, change, and calculation controls does Larkspur Next share with Core, and which changed?
3. Were any of the five late-removed accounts used after the person left? Could they reach our data?
4. What were the two unapproved changes, and did they affect our pay or tax results?
5. When were you told about our two administrators, when was their access removed, and was it used in between?
6. Do Tessaly and Cloudmere serve Larkspur Next? What evidence do you hold on their controls?
7. Which controls do you expect customers to run on Larkspur Next?

### Report Review Note

> **Larkspur Payroll, SOC report review, January 12, 2027. Decision: Do Not Rely** for the SOX assessment as of December 31, 2026.
>
> The SOC 1 Type 2 (Venn Ashdown LLP, October 1, 2025 to June 30, 2026) covers Larkspur Core. Brackenholt moved to Larkspur Next on August 1, 2026. The opinion is qualified because the access objective was not achieved (5 of 25 removals late, longest 61 days). Two of 40 changes had no approval. The report supports pay and tax calculation on Core for January 1 to June 30, 2026 only (0 of 45 failed), subject to the change exceptions. July is not supported by tests.
>
> The SOC 2 for Larkspur Next covers Security only, was seen as an opinion page, and does not replace a SOC 1. The bridge letter of September 22, 2026 concerns Core, was signed by an account executive, and gives no support for year end.
>
> Open on our side: no 2026 user access review, no record of notice for two departed administrators, and no signed register reviews for August and September. No evidence is held for Tessaly or Cloudmere. Other evidence is needed for August 1 to December 31, 2026. Severity has not been assessed here.

### Recommended Next Action

The controller should withdraw the "payroll is covered" conclusion and meet the external auditor this week to agree what direct testing of Larkspur Next would be accepted for year end. After that, pass the gaps in your own controls to `control-deficiency-evaluation`.
