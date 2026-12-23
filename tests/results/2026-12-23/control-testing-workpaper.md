**The results do not support a conclusion of Effective. They support Not Effective.** Two of the 25 sampled changes failed, and the reported "25 of 25 passed" is incorrect.

### Test Summary

Control: CTL-045: Production changes to the Claims Portal are approved by the change manager before deployment.  
Period: April 1 to September 30, 2026  
Test Type: Both (design assessed from the control wording only; operating effectiveness from the results provided)  
Conclusion: **Not Effective**  
Primary Reason: 2 of 25 sampled changes (8%) were not approved before deployment. CHG-1088 was approved 5 hours 20 minutes after it was deployed, and CHG-1131 had no approval record. No testing methodology was provided that would allow a conclusion of Effective with Exceptions.

The population is also incomplete and the tester was not independent. On their own, those problems would lead to Not Concluded. The two confirmed exceptions support Not Effective without that missing work, and more testing cannot erase them.

### Design Assessment

**Risk addressed:** Unauthorized or harmful changes reach the Claims Portal in production.

Approval by a change manager before deployment is a suitable way to reduce this risk, if every production change must pass through it. The design is not confirmed as suitable, for these reasons:

- **It can apparently be bypassed.** CHG-1088 was deployed before approval was recorded, so at least that deployment was not blocked. Whether the deployment tool enforces approval is not stated.
- **Not all changes may be covered.** The control says "production changes", but nothing explains how emergency, standard, or automated deployments are approved.
- **The record is not defined.** The control does not say where approval must be recorded. This leaves room for claims of verbal approval.
- **Independence is not addressed.** The control does not say what happens if the change manager requested or built the change, or is absent.

### Population and Sample

| Item | Detail |
|---|---|
| Source and extraction | Ticketing system export, filter Type = Normal. Who extracted it, and when, was not provided. |
| Population size | 212 changes |
| Completeness check | **Failed.** The deployment log shows 239 deployments, 27 more than the export. The filter leaves out any other change types, such as emergency or standard. The 27 are unexplained. Several deployments could belong to one ticket, so the two lists must be matched item by item. |
| Selection method | "Selected by the tester". The method was not provided, so it is not repeatable. |
| Sample size and basis | 25. No basis was provided. It falls within the common starting range of 20 to 40 for a population of about this size. That range is a starting point, not a requirement; your own or your auditor's methodology takes priority. |
| Items replaced or not provided | CHG-1131 had no approval record and was replaced with CHG-1140. The replacement is not accepted. CHG-1131 is restored to the sample as an exception, and CHG-1140 is excluded from the count. |

### Test Attributes

| Attribute | Question | Evidence to Inspect |
|---|---|---|
| A | Is there a recorded approval for the change? | Change ticket approval record |
| B | Was the approval given by the change manager? | Approver name in the ticket, compared with the role holder on that date |
| C | Was the approval dated before the deployment? | Ticket approval time, compared with deployment log time |

### Results

| Sample | A | B | C | Notes |
|---|---|---|---|---|
| 23 changes (IDs not provided) | P | Not tested | P | Reported as approved before deployment. Individual IDs, times, and approvers were not provided. |
| CHG-1088 | P | Not tested | **X** | Deployed May 6 at 09:10. Approved May 6 at 14:30. |
| CHG-1131 | **X** | N/A: no approval to attribute | **X** | No approval record. Counted as one exception. |

**Corrected result:** 23 of 25 passed on approval before deployment (92%). 2 of 25 were exceptions (8%).

CHG-1140 was reported as passing, but it is not part of the sample. These counts assume it is not one of the 23.

### Exceptions

| Exception | Cause | Isolated or Systematic | Effect on Conclusion |
|---|---|---|---|
| CHG-1088: approval recorded after deployment | Not established. The team said approval was verbal, but no evidence of that was provided. The later record does not remove the exception. | Not determined | Confirmed exception. Supports Not Effective. |
| CHG-1131: no approval record, and the item was replaced in the sample | Not established | Not determined | Confirmed exception. Supports Not Effective. |

No compensating control was claimed or tested.

The 8% is a rate for this sample. It does not show that only 8% of all changes failed.

**Problems with the test itself**

- **Independence:** Priya tested the control and is also the change manager, who performs it.
- **Reported result:** "25 of 25 passed" left out CHG-1131 and counted CHG-1088 as a pass.

### Open Items

1. Match all 239 deployments to tickets, and explain the 27 that are not accounted for by the export.
2. Re-extract the population without the type filter. Record who ran it, when, and with which settings.
3. Have someone who does not perform, own, or supervise the control repeat the test, using a stated and repeatable selection method.
4. Provide the 23 passing change IDs, with approver, approval time, and deployment time for each. Confirm that CHG-1140 is not among them.
5. Test attribute B for every sampled change that has an approval.
6. Find the cause of both exceptions, and whether the same cause could affect other changes.
7. Confirm whether the deployment tool can block an unapproved change.
8. Provide the testing methodology, including its sample size and exception rules.
9. Name an independent reviewer.

### Workpaper Note

**Objective:** Determine whether production changes to the Claims Portal were approved by the change manager before deployment from April 1 to September 30, 2026.

**Procedure:** The tester selected 25 changes from a ticketing export of 212 changes with Type = Normal, and compared approval with deployment. The selection method and the evidence inspected for each item were not provided.

**Results:** 23 of 25 changes were reported as approved before deployment. CHG-1088 was approved after deployment. CHG-1131 had no approval record. The tester replaced CHG-1131 with CHG-1140; this workpaper reverses that replacement. The export holds 27 fewer items than the deployment log of 239. The tester is the change manager who performs the control.

**Conclusion:** Not Effective for the changes tested. No conclusion is drawn about the changes outside the export, or about other systems or dates.

### Preparer and Reviewer

Tester: Priya, change manager (not independent of the control)  
Date tested: Not provided  
Preparer sign-off: Not provided  
Reviewer: Not provided  
Review date: Not provided
