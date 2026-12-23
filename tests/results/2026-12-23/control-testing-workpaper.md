**The results do not support Effective. They support Not Effective.** Two of the 25 sampled changes failed. The reported 25 of 25 counts a late approval as a pass and swaps out a failed item. The population is also unreconciled, and the tester performs the control.

### Test Summary

Control: CTL-045, production changes to the Claims Portal are approved by the change manager before deployment  
Period: April 1 to September 30, 2026  
Test Type: Operating Effectiveness (design considered below from the control wording only)  
Conclusion: **Not Effective**  
Primary Reason: 2 of 25 sampled changes (8%) had no recorded approval before deployment. No methodology was provided that would allow exceptions.

Mode: Document. The population and independence problems would by themselves lead to Not Concluded. Not Effective applies because the two confirmed failures stand whatever further testing shows.

### Design Assessment

**Risk addressed:** unauthorized or harmful changes reach the Claims Portal.

If every production change were approved before deployment by a change manager who did not develop it, the control would address this risk. Three points remain unproven:

- **Bypass:** CHG-1088 was deployed before its recorded approval, so deployment was possible without one. Nothing provided shows a system block.
- **Coverage:** It is not stated whether emergency, standard, and automated changes follow this control.
- **Record and independence:** The control does not say where approval is recorded, or who approves a change that the change manager develops.

Design suitability is therefore not confirmed. The Not Effective conclusion rests on the operating exceptions.

### Population and Sample

| Item | Detail |
|---|---|
| Source and extraction | Ticketing system export, filter Type = Normal. Extractor and extraction date: Not provided. |
| Population size | 212 changes |
| Completeness check | **Failed.** The deployment log shows 239 deployments, 27 more than the export. The filter may have left out emergency, standard, or automated changes. Some deployments may also share a ticket or have none. No reconciliation was provided. |
| Selection method | "Selected by the tester". The method is not stated, so it is not repeatable. |
| Sample size and basis | 25. Basis not provided. As a common starting point, not a requirement, 20 to 40 items is typical for a population of about 250 to 365, the nearest range. The organization's or auditor's methodology takes priority. |
| Items replaced or not provided | CHG-1131 was replaced with CHG-1140. CHG-1131 is restored to the sample as an exception, and CHG-1140 is left out. |

### Test Attributes

| Attribute | Question | Evidence to Inspect |
|---|---|---|
| A | Does a recorded approval exist? | Approval entry in the change ticket |
| B | Was the approver the change manager, and not the developer? | Approver and developer names in the ticket |
| C | Is the approval dated and timed before deployment? | Approval time in the ticket compared with the deployment log |

### Results

P = pass, X = exception

| Sample | A | B | C | Notes |
|---|---|---|---|---|
| 23 changes (IDs not provided) | P | Not tested | P | Reported as approved before deployment. The approver was not reported. |
| CHG-1088 | P | Not tested | X | Deployed May 6 at 09:10, approved May 6 at 14:30, which is 5 hours 20 minutes later. |
| CHG-1131 | X | N/A: no approval record | X | No approval record, so approval before deployment cannot be shown. |

Total: 25 samples, 23 of 25 (92%) passed the attributes tested and **2 of 25 (8%) were exceptions**. The 8% describes the sample. It does not estimate the failure rate for all changes.

### Exceptions

| Exception | Cause | Isolated or Systematic | Effect on Conclusion |
|---|---|---|---|
| CHG-1088: approval recorded after deployment | Not determined. The team says approval was given verbally. That is inquiry only, with no record to support it, and does not explain why deployment could go ahead. | Not determined | Confirmed exception. The later approval does not remove it. Supports Not Effective. |
| CHG-1131: no approval record | Not determined | Not determined | Confirmed exception. Replacing the item does not remove it. Supports Not Effective. |

No compensating control was claimed or tested.

### Open Items

1. **Population:** Match all 239 deployments to tickets, explain the difference of 27, and re-export without the Type filter.
2. **Independence:** Priya is the change manager, whose approval is the control being tested. Someone who does not perform, own, or supervise the control must re-perform the test.
3. **Sample:** Record the selection method and basis, and the IDs of the 23 passing changes.
4. **Attribute B:** Confirm the approver and the developer for each sampled change.
5. **Exceptions:** Find the cause of each, and whether it could affect untested changes. Ask for any record made at the time of the verbal approval for CHG-1088.
6. **Design:** Confirm whether the pipeline blocks unapproved deployments, and how emergency changes are approved.
7. **Methodology:** Provide the sampling and exception rules that apply. Decide any extended testing before looking at more items, and do not extend it to lower the exception rate.

None of these can turn the two confirmed exceptions into passes.

### Workpaper Note

> **Objective:** Determine whether production changes to the Claims Portal were approved by the change manager before deployment from April 1 to September 30, 2026.
>
> **Procedure:** The change manager selected 25 changes from a population of 212 exported from the ticketing system (Type = Normal) and reported whether approval came before deployment. The selection method and the evidence inspected were not recorded.
>
> **Results:** 23 of 25 changes were reported as approved before deployment. CHG-1088 was approved 5 hours 20 minutes after deployment. CHG-1131 had no approval record. It had been replaced with CHG-1140, and has been restored to the sample. Exceptions: 2 of 25 (8%). The originally reported result of 25 of 25 is not supported.
>
> **Limitations:** The deployment log shows 239 deployments against 212 tickets, and the difference of 27 is not reconciled. The tester performs the control. Approver identity was not reported. Causes are not determined.
>
> **Conclusion:** Not Effective for the Claims Portal for the period, based on two confirmed exceptions and no provided methodology that allows them. Completeness of the population and the causes remain open.

### Preparer and Reviewer

| Role | Name | Date |
|---|---|---|
| Tester | Priya, change manager (not independent of the control) | Not provided |
| Preparer | Not provided | Not provided |
| Reviewer | Not provided. Must not be the tester or anyone who performs the control. | Not provided |

**Recommended next step:** The audit or compliance lead should assign an independent tester to reconcile the 27-item difference and re-perform the test. Record the two exceptions as a finding now, using `audit-finding-remediation`.
