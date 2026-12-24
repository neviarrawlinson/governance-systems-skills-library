# Sample Output: Security Questionnaire Response

### Response Summary

Requester and Purpose: Pinecrest Logistics, sales due diligence  
Product or Service in Scope: ShiftBoard  
Mode: Draft  
Due: October 16, 2026  
Answer Count: Supported 2 / Qualified 0 / Gap 0 / Commitment 1 / Not Applicable 0 / Needs Owner 1 (total 4)  
Release Decision: Hold  
Primary Reason: Backup encryption is not confirmed, and the 10-day deletion request goes beyond the standard contract.

### Answers

| # | Question | Proposed Answer | Status | Draft Check | Evidence | Reason |
|---|---|---|---|---|---|---|
| 1 | Current SOC 2 Type II report? | Yes. Our SOC 2 Type II report covers October 1, 2025 to September 30, 2026, for the Security and Availability criteria. ShiftBoard is in scope. We can share it under our confidentiality agreement. | Supported | - | SOC 2 Type II report | The period ended less than a month ago, and the product is covered |
| 2 | MFA for all employee access to customer data? | Yes. MFA is enforced for all employee and contractor accounts that can reach ShiftBoard's administration tools and database. | Supported | - | Sign-in settings report, October 5, 2026 | The report shows no exceptions |
| 3 | Encryption at rest, including backups? | [Awaiting confirmation from the cloud platform owner] | Needs Owner | - | Cloud settings report, October 5, 2026 | The database uses 256-bit AES, but the report does not cover backups. A plain Yes would not be supported. |
| 4 | Deletion within 10 days of contract end? | Our standard agreement provides for deletion within 30 days of contract end. We can discuss a different period as part of the contract. | Commitment | - | Standard contract | Ten days is a new promise. Legal and Engineering must agree to it first. |

### Internal Only: Issues to Fix

| Issue | Questions Affected | Required Action | Owner / Reviewer |
|---|---|---|---|
| No evidence for backup encryption | 3 | Provide the backup encryption setting for ShiftBoard | Recommended: cloud platform owner |
| Request for faster deletion | 4 | Decide whether 10 days is possible, including backups | Recommended: Legal and Engineering |

### Approvals Needed

- Legal: the wording of answer 4, before it is sent.
- Security: release of the SOC 2 report.

### Documents to Share

| Document | Share? | Condition |
|---|---|---|
| SOC 2 Type II report | Yes, after Security approves | Under the signed confidentiality agreement, by the approved method |
| Sign-in and cloud settings reports | No | Internal evidence. The answers describe the result. |

### Cover Note

> Thank you for your questions about ShiftBoard. Our answers are attached. We are confirming the details for question 3 and will send that answer separately. On question 4, our standard agreement provides for deletion within 30 days, and our team is happy to discuss your needs.

### Recommended Next Action

The account owner should ask the cloud platform owner for the ShiftBoard backup encryption setting today, because it is the only fact still missing.
