# Severity Guide

Checked in December 2026. Definitions are paraphrased. Use the source text in a formal evaluation.

## SOX Definitions

| Term | Meaning | Source |
|---|---|---|
| Deficiency | The design or operation of a control does not allow people, in their normal work, to prevent or detect misstatements in time. In design, a control is missing, or would not work even if performed. In operation, it was not performed as designed, or the person lacked authority or skill. | PCAOB AS 2201, A3 |
| Significant deficiency | One or more deficiencies, less severe than a material weakness, but important enough to merit the attention of those who oversee financial reporting | SEC Rule 12b-2, and AS 2201, A11 |
| Material weakness | One or more deficiencies that leave a reasonable possibility that a material misstatement of the annual or interim statements will not be prevented or detected in time | SEC Rule 12b-2, and AS 2201, A7 |

"Reasonable possibility" covers both "reasonably possible" and "probable" in accounting terms.

## Steps

1. Describe the failure, the period, and what depended on the control.
2. Set aside the question of whether an error happened. Severity does not depend on it (AS 2201.64).
3. Judge the likelihood. Consider the type of account, exposure to loss or fraud, judgment involved, links to other controls, links to other deficiencies, and future effects (AS 2201.65).
4. Judge the size. Consider the amounts and the volume of transactions exposed (AS 2201.66).
5. Test each compensating control. It must operate precisely enough to prevent or detect a material misstatement (AS 2201.68).
6. Combine deficiencies that affect the same account, disclosure, assertion, or part of internal control (AS 2201.65).
7. Check the warning signs (AS 2201.69).
8. Ask whether a careful official would be satisfied with this level of assurance. If not, treat it as a sign of a material weakness (AS 2201.70).

AS 2201 is written for auditors. Management uses the SEC's rules and guidance, which use the same definitions.

## Precision of a Compensating Review

| Review | Problem |
|---|---|
| Looks only at variances above a limit that is larger than materiality | A material error can pass |
| Compares with a budget or forecast that has the same error | The error looks normal |
| Uses a report from the failed system | The report may be wrong too |
| Has no record of what was investigated | It cannot be tested |
| Happens after the statements are issued | Too late |

## IT General Controls

| Failure | Ask |
|---|---|
| Developers can change production | Which automated controls and reports could they change? Is there a complete log from outside their control, and did someone review it? |
| Changes without approval or testing | Which financial programs changed? Can the changes be tested now? |
| Excess or late-removed access | What could the account do? Was it used? |
| Failed or unmonitored jobs | Which interfaces feed the ledger? Were the totals reconciled? |

An ITGC failure can be less severe when every dependent control was tested directly, or when a full review of the actual changes found nothing improper. That work must be done, not planned.

## Fixes and Timing

- Management's assessment is as of the fiscal year end. A fix counts only if it was in place by then, for long enough to be tested.
- A fix after year end belongs in the remediation plan.

## Who Must Be Told

| Classification | Communication |
|---|---|
| Control deficiency | Management who own the area. The external auditor usually asks for the full list. |
| Significant deficiency | The audit committee and the external auditor. The CEO and CFO certify in periodic reports that they have disclosed these. |
| Material weakness | The same, and disclosure in the annual report. Management cannot conclude that internal control is effective. Counsel advises on earlier disclosure. |

A material change in internal control during a quarter may also need disclosure. Counsel decides.

In 2026 the SEC proposed to reduce the number of companies that need an auditor's attestation. It was still a proposal in late 2026. It would not remove management's own assessment.

## SOC 2

SOC 2 does not use the SOX terms. For each exception, ask:

1. Which criterion does the control support?
2. Which other controls support the same criterion, and did they pass for the whole period?
3. Did the failure cover the whole period or part of it?
4. Does the system description claim something that is not true because of the failure?
5. Does the exception affect a promise made to customers?

An exception can appear in the report without a qualified opinion. Management may add a response, which must be factual.

## Control References

| Source | Reference |
|---|---|
| COSO 2013 | Principle 16 evaluations, Principle 17 communicates deficiencies |
| SOC 2 | CC4.1, CC4.2 |
| COBIT 2019 | MEA02 |
| ISO 27001:2022 | Clause 10.2. ISO uses major and minor nonconformity, which are decided by the certification body. |
