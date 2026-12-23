# Control Testing Guide

## Test Methods

| Method | What It Is | Strength |
|---|---|---|
| Inquiry | Asking people how the control works | Weakest. Not enough alone. |
| Observation | Watching the control being performed | Shows one point in time. |
| Inspection | Examining records, settings, or reports | Good, if the record is reliable. |
| Reperformance | Repeating the control independently | Strongest. |

## Sample Size Starting Points

The organization's or external auditor's methodology always takes priority. These ranges are common starting points, not requirements, so label them as such in the workpaper.

| Control Frequency | Approximate Population | Starting Range |
|---|---:|---:|
| Annual | 1 | 1 |
| Quarterly | 4 | 2 |
| Monthly | 12 | 2 to 5 |
| Weekly | 52 | 5 to 15 |
| Daily | 250 to 365 | 20 to 40 |
| Many times per day | More than 365 | 25 to 60 |

- Use the higher end for higher risk, manual work, new controls, or past failures.
- For controls that run as events occur, such as changes, choose the row by the number of events in the period.
- Test every item in very small populations.
- An automated control may need one test of each scenario, but only if its configuration did not change in the period and changes to it are controlled.

## Population Checks

| Population | Compare With |
|---|---|
| Change tickets | Deployment or release logs |
| New access requests | Accounts created, from the system itself |
| Leavers | HR termination list, including contractors from the vendor or procurement list |
| Incidents | Monitoring alerts and service desk tickets |
| Vendors | Accounts payable vendor list |

## Example Attributes

| Control | Attributes |
|---|---|
| Change approval | Ticket exists. Approver is authorized and is not the developer. Approval is dated before deployment. Testing is recorded before deployment. |
| Leaver access removal | Account was disabled within the required time after the termination date. All in-scope systems are covered. |
| Access review | All accounts are included. The reviewer did not review their own access. Removals were completed. |
| Backup | Job completed, or the failure was followed up. A restore test was performed in the period. |

## Evaluating Exceptions

1. Confirm the facts with the control owner, and record the evidence.
2. Find the cause. "Human error" is not a cause until you know why it was possible.
3. Decide whether the same cause could affect untested items.
4. Extend testing only as the methodology allows, and decide the extension before looking at more items. Do not test more items simply to lower the exception rate.
5. Report every exception, even when the conclusion stays Effective with Exceptions.

One exception in a sample of 25 is 4 percent of the sample. It does not show that only 4 percent of the population failed.
