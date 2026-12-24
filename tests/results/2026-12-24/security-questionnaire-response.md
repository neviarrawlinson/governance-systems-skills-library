**Do not send this draft.** Four of the Yes or No answers are contradicted by your own records. The replacements below are truthful, and most can still go out tomorrow. A fix planned for later does not make an answer true today.

### Response Summary

Requester and Purpose: Ardent Freight, purchase due diligence  
Product or Service in Scope: Quillstone Reporting  
Mode: Both  
Due: November 4, 2026  
Answer Count: Supported 1 / Qualified 4 / Gap 1 / Commitment 1 / Not Applicable 0 / Needs Owner 1 (total 8)  
Release Decision: **Reject**  
Primary Reason: The draft says No to a question about incidents, but a customer data incident took place in March 2026. Answers 1, 4, and 7 are also untrue.

### Answers

| # | Question | Proposed Answer | Status | Draft Check | Evidence | Reason |
|---|---|---|---|---|---|---|
| 1 | MFA for all production access? | Partially. MFA is enforced for all employees. It is not yet enforced for contractor VPN access to production. | Qualified | **Untrue** | Sign-in report, October 2026 | FND-2026-031 is open. "All" is not true. Security should approve the wording, because it describes a weakness. |
| 2 | Current SOC 2 Type II report? | We have a SOC 2 Type II report for July 1, 2025 to June 30, 2026, covering the Security criteria. Quillstone Reporting was not in the scope of that report. | Qualified | Correct | SOC 2 report | SOC 2 is a report, not a certification. The product being bought is out of scope, and the period ended four months ago. |
| 3 | All data encrypted at rest, including backups? | [Awaiting confirmation from the cloud platform owner] | Needs Owner | Correct | Cloud settings, October 2026 | The production database uses 256-bit AES. Nothing covers backups. Also confirm that this database serves Quillstone Reporting. |
| 4 | Penetration test every 12 months? | No. Our most recent penetration test was on September 22, 2025. | Gap | **Untrue** | Penetration test record | The test is more than 13 months old, and no other is scheduled. Do not attach the full report. |
| 5 | Breach notice within 24 hours? | Our standard agreement provides for notice within 72 hours. We can discuss a different period as part of the contract. | Commitment | Correct | Standard contract | 24 hours is a new promise. Legal must approve this answer. |
| 6 | Customer data incident in the past 24 months? | [Awaiting approved wording from Security and Legal] | Supported | **Untrue** | INC-2044, March 2026 | One customer could see another's files for 6 hours. The honest answer is Yes. |
| 7 | Data stored only in the United States? | No. Our service is hosted in the United States. Our support ticket tool is hosted in Ireland, and can hold files that you attach to a support request. | Qualified | **Untrue** | Subprocessor list | "Only" is not true |
| 8 | Disaster recovery tested every year? | Partially. We held a discussion-based recovery exercise in February 2026. It did not include a technical restore or failover test. | Qualified | Correct (was blank) | Exercise record, February 2026 | The 2025 answer to this customer said "twice a year". The records provided do not support it. |

### Internal Only: Issues to Fix

| Issue | Questions Affected | Required Action | Owner / Reviewer |
|---|---|---|---|
| Contractor VPN has no MFA (FND-2026-031) | 1 | Agree on a fix date. Share a date with the customer only if the owner approves it. | Finding owner: Not provided |
| No penetration test is scheduled | 4 | Schedule one, with Quillstone Reporting in scope | Recommended: Security |
| No restore or failover test on record | 8 | Plan a test. Use `business-continuity-review` to assess the result. | Recommended: Infrastructure |
| The 2025 recovery answer may have been wrong | 8 | Look for evidence. Legal decides how to correct it with the customer. | Recommended: Security and Legal |
| Quillstone Reporting is outside the SOC 2 scope | 2 | Decide what other assurance to offer | Recommended: Compliance |
| The incident answer was drafted as No | 6 | Check whether the same answer went to other customers | Recommended: Security and Legal |

### Approvals Needed

- Security and Legal: the wording of answer 6. Also check that the affected customers were told as their contracts require.
- Legal: answer 5, and how to handle the conflict in answer 8.
- Security: the wording of answers 1 and 4, and any document that is shared.

### Documents to Share

| Document | Share? | Condition |
|---|---|---|
| SOC 2 Type II report | Yes, after approval | Under the signed NDA. Say clearly that the product is out of scope. |
| Full penetration test report | **No** | Offer a summary if Security approves |
| Subprocessor list | Yes, after approval | Confirm that it is current |

### Cover Note

> Thank you for your questions about Quillstone Reporting. We have attached the answers that we have confirmed. We are still confirming some answers, including questions 3 and 6, and will send them separately. We are happy to discuss any answer with your security team.

### Recommended Next Action

The Sales owner should stop the draft from going out, and ask Security and Legal today for the wording of question 6. Then send the approved answers tomorrow as a partial response.
