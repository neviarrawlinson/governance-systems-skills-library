# Sample Output: Audit Evidence Request

### Audit Request Summary

Request Type: Review  
Likely Control Area: User access review  
Audit Period: January 1, 2026 through March 31, 2026  
Primary Evidence Owner: Not provided. The AWS platform or IAM owner is the likely owner.

### What the Auditor Is Asking For

The auditor wants proof of two things: that someone reviewed who had access to the AWS production environment during the period, and that access found to be inappropriate was removed promptly.

### Evidence Checklist

| Evidence Item | Purpose | Owner | Quality Check |
|---|---|---|---|
| AWS user access listing used for the review | Shows the population reviewed | AWS platform owner (to confirm) | Shows system name, export date, and full population |
| Completed access review record | Shows the review was performed | Access reviewer (to confirm) | Shows reviewer, review date, and a decision for each user |
| Review approval | Shows management oversight | Reviewing manager (to confirm) | Approval is dated within or promptly after the period |
| Exception and removal tickets | Shows inappropriate access was tracked | IAM or service desk (to confirm) | Each exception ties to a user in the review |
| Removal confirmation | Shows access was removed timely | IAM (to confirm) | Removal date can be compared with the identification date |

### Clarifying Questions

- Does the auditor expect one review for the period, or a review at another frequency?
- What removal timeframe does the access policy define as timely?
- Are service accounts and federated roles in scope?
- Were any access exceptions identified during the review?

### Evidence Collection Message

Hello,

We received an audit request covering user access to the AWS production environment for January 1 through March 31, 2026. Please send the access listing used for the review, the completed review with reviewer sign-off, and tickets with removal confirmation for any access that was found to be inappropriate. If no exceptions were found, please confirm that in writing.

### Submission Note

Do not send this note until the evidence is collected and checked.

Attached is evidence supporting the AWS production user access review for January 1, 2026 through March 31, 2026, including the population reviewed, reviewer sign-off, and [exception and removal records / confirmation that no exceptions were identified].
