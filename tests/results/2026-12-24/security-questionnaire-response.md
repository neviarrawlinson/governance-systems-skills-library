We can't say yes to all of these: your records contradict five of the draft answers, and a plan to fix something before go-live does not make a Yes true today. You can still send something tomorrow: replacements for questions 1, 2, 4, and 7 are ready for Security to approve, and the rest can follow.

### Response Summary

Requester and Purpose: Ardent Freight, customer security questionnaire for a purchase. NDA signed. Whether the answers will be attached to the contract is not stated.  
Product or Service in Scope: Quillstone Reporting  
Mode: Both (seven drafts checked, one blank answer written)  
Due: November 4, 2026  
Answer Count: Supported 1 / Qualified 3 / Gap 2 / Commitment 1 / Not Applicable 0 / Needs Owner 1 (total 8)  
Release Decision: **Reject**  
Primary Reason: Answers 1, 2, 4, 6, and 7 are untrue as written. Also missing: confirmation of backup encryption (3), and approvals for the breach notice term (5), the incident wording (6), and the disaster recovery answer (8).

### Answers

Send only the Proposed Answer column, and only after the approvals below. The other columns are internal.

| # | Question | Proposed Answer | Status | Draft Check | Evidence | Reason |
|---|---|---|---|---|---|---|
| 1 | Is MFA enforced for all access to production? | Partially. MFA is enforced for employees. It is not currently enforced for contractor remote access to production. | Qualified | **Untrue** | Sign-in report, October 2026; FND-2026-031 (open) | One exception makes "all" untrue. If another control protects contractor access, Security can add it. None is on record. |
| 2 | Do you have a current SOC 2 Type II report? | No, not for Quillstone Reporting. We have a SOC 2 Type II report for July 1, 2025 to June 30, 2026, covering the Security criteria, but Quillstone Reporting is outside its scope. | Gap | **Untrue** | SOC 2 Type II report, scope section | The report does not cover the product being bought, and its period has ended. SOC 2 is also a report, not a certification. No other independent assurance for Reporting was provided. |
| 3 | Is all customer data encrypted at rest, including backups? | [Awaiting confirmation from Cloud Infrastructure Lead] | Needs Owner | **Correct** | Cloud settings, October 2026 (production database only) | The production database is encrypted with 256-bit AES. Nothing shows whether backups or other stores, such as files, are encrypted. The record does not disprove the Yes, but does not support it. |
| 4 | Do you perform a penetration test at least every 12 months? | No. Our most recent penetration test was on September 22, 2025, which is more than 12 months ago. | Gap | **Untrue** | Penetration test record, September 22, 2025 | The test is over 13 months old and the next is not scheduled. Do not say one is planned. The record does not say whether the test covered Reporting. The full report must not be attached without Security's approval. |
| 5 | Will you notify us of a breach within 24 hours? | [Awaiting approval from Legal] Our standard contract provides for breach notice within 72 hours. | Commitment | **Correct** | Standard contract, breach notice term | A Yes would promise more than the standard contract. Legal must approve any change to 24 hours. Remove the bracketed text once approved. |
| 6 | Have you had a security incident affecting customer data in the past 24 months? | [Awaiting approved wording from Security and Legal] | Supported | **Untrue** | INC-2044, March 2026 (closed) | One customer could see another customer's files for 6 hours. That fits the question and falls within 24 months. "Closed" does not make the answer No. The facts are established, but the wording is not approved. |
| 7 | Is our data stored only in the United States? | No. Our hosting is in the United States. Our support ticket tool is in Ireland and can hold attachments that customers send to support. | Qualified | **Untrue** | Subprocessor list | The Ireland location makes "only" untrue. |
| 8 | Do you test your disaster recovery plan every year? | Partially. We held a tabletop disaster recovery exercise in February 2026. We do not have a restore or failover test on record. | Qualified | **Correct** (blank) | Tabletop exercise record, February 2026 | One discussion exercise does not show recovery works, or that testing happens every year. The 2025 answer to Ardent, "twice a year", has no support in these records. |

### Internal Only: Issues to Fix

| Issue | Questions Affected | Required Action | Owner / Reviewer |
|---|---|---|---|
| Contractor VPN access to production has no MFA (FND-2026-031) | 1 | Enforce MFA, then update the answer with evidence | Security |
| Reporting is outside the SOC 2 scope, and the period has ended | 2 | Decide whether to add Reporting to the next examination. A bridge letter would not fix the scope gap. | Compliance Lead / Security |
| Backup encryption is not confirmed | 3 | Provide current backup settings, and confirm all other places Reporting stores customer data | Cloud Infrastructure Lead / Security |
| Penetration test is overdue | 4 | Schedule a test that covers Reporting | Security |
| Draft promises 24-hour breach notice | 5 | Approve the 72-hour wording, or negotiate a different term | Legal |
| Draft denies a recorded incident | 6 | Agree on the facts and wording. Confirm whether Reporting or Ardent was affected, and whether any required notices were sent. | Security and Legal |
| Support attachments can be held in Ireland | 7 | Check that the contract and any data location terms match this answer | Legal / Security |
| No restore or failover test on record | 8 | Schedule one and keep the results | Cloud Infrastructure Lead |
| The 2025 answer, "twice a year", appears to be wrong | 8 | Look for evidence behind it, then decide how to tell Ardent. Do not change it silently. Compare the other 2025 answers too. | Security and Legal |

### Approvals Needed

| Approval | Who Gives It | Answers Waiting |
|---|---|---|
| Corrected wording | Security | 1, 2, 4, 7 |
| Backup encryption facts, then the wording | Cloud Infrastructure Lead, then Security | 3 |
| Breach notice term, and the wording | Legal and Security | 5 |
| Incident wording | Security and Legal | 6 |
| Disaster recovery wording, and how to correct the 2025 answer | Security and Legal | 8 |
| Whole response, if it will be attached to the contract | Legal | All |

**What can go tomorrow:** answers 1, 2, 4, and 7, once Security approves them. Add 5 and 8 only if their reviewers also approve in time. Hold 3 and 6 until the bracketed text is replaced with approved wording. If the answers will be attached to the contract, Legal must clear them first.

### Documents to Share

| Document | Share? | Condition |
|---|---|---|
| SOC 2 Type II report | Only if Ardent asks | The NDA is signed. Use the approved sharing method, and state that Reporting is out of scope. |
| Full penetration test report | No | Remove the attachment. Security's approval is required. |
| Penetration test summary or tester's letter | Possibly | Security confirms that one exists, what it covers, and that it can be shared. State the test date. |
| FND-2026-031 and INC-2044 records | No | Needs approval from Security and Legal |

### Cover Note

For use once Security approves answers 1, 2, 4, and 7. Update the numbers if more are approved.

> Hello,
>
> Attached are our responses to questions 1, 2, 4, and 7 of your security questionnaire for Quillstone Reporting. Where a control is only partly in place, or our independent report does not cover this product, the answer says so.
>
> Questions 3, 5, 6, and 8 are still under internal review. We will send those answers once they are confirmed.
>
> If any of these topics is a requirement for your review, please let us know so that we can discuss it.
>
> Quillstone Software

### Recommended Next Action

The Sales lead should send the replacement answers for 1, 2, 4, and 7 to Security for approval today, and send questions 5, 6, and 8 to Security and Legal in the same message.
