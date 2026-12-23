# Segregation of Duties Conflict Matrix

Use the organization's own conflict rules when they are provided. These are common starting points.

## Technology

| Duty A | Duty B | What Could Go Wrong | Possible Compensating Control |
|---|---|---|---|
| Develop code | Deploy to production | Untested or unauthorized code reaches production | Pipeline that blocks unreviewed code, plus an independent review of deployments |
| Request a change | Approve the same change | Changes avoid scrutiny | System rule that blocks self-approval |
| Request access | Approve or grant the same access | People give themselves access | Independent review of new access |
| Administer a system | Administer or delete its logs | Activity can be hidden | Logs sent to a store that the administrator cannot change |
| Administer a database | Post business transactions | Records can be changed outside the application | Monitoring of direct data changes, reviewed by someone else |
| Operate a control | Test the same control | Failures go unreported | Independent tester |

## Finance and Operations

| Duty A | Duty B | What Could Go Wrong | Possible Compensating Control |
|---|---|---|---|
| Create or edit vendors | Enter or approve payments | Payments to false vendors | Independent review of vendor changes before each payment run |
| Enter invoices | Approve payments | False or duplicate payments | Second approver, plus payment sampling |
| Create a journal entry | Approve or post the same entry | Misstated accounts | Independent review of posted entries |
| Approve purchases | Receive goods | Payment for goods that never arrived | Independent receiving check |
| Maintain employee records | Run or approve payroll | Payments to false employees | Independent review of payroll changes |
| Receive cash or payments | Reconcile the account | Missing money is not detected | Reconciliation by someone else |
| Issue customer refunds or credits | Change customer accounts | False refunds | Review of refunds above a set amount |

## Judging a Compensating Control

It must meet every point:

- It is performed by someone who does not have the conflicting access.
- It uses a report that the person with the conflict cannot change.
- It would detect the specific misuse, soon enough to act.
- It leaves a record, and it is being performed now.

"We trust the employee", "the team is small", and "activity is logged" are not compensating controls. Logs count only when someone independent reviews them.

## Small Teams

When duties cannot be split, prefer these in order: remove one side of the conflict, use temporary access that needs approval each time, add a system rule, then add an independent review. Record what remains as an exception with an end date.
