**No. Do not mark Wickford Green, and do not let the contract renew by default.** An outsider entered Wickford's support system, and Wickford now holds bank account numbers and pay rates that nobody reviewed. The last day to give notice of non-renewal is **Tuesday, December 1, 2026, 14 days from today**.

**First, the incident.** Employee data may have been exposed. This is not confirmed: we do not know what was in the support system. Start `breach-notification-assessment` with counsel today, because legal deadlines may already be running. Do not wait for Wickford to reply.

# Vendor Monitoring Review: Wickford Workforce

### Vendor Status Summary

**Vendor and Service:** Wickford Workforce, employee scheduling and early pay (VND-318)  
**Mode:** Vendor  
**Review Period:** March 2025 (approval) to November 17, 2026  
**Tier:** Medium today. It should be **Critical**: shift schedules depend on it, and it holds bank data. If a tested fallback for scheduling exists, it is still at least High.  
**Overall Risk:** High. It becomes Critical if exposure of Ashcombe's sensitive data is confirmed.  
**Recommended Decision:** **Restrict.** Keep scheduling running. Pause early pay and its data feed, and allow no new users, data, or features until the gaps close.  
**Next Fixed Date:** December 1, 2026. By then, Ashcombe must send a notice of non-renewal or have a signed short extension. A breach notification deadline could fall sooner; counsel must confirm.  
**Primary Reason:** Current use goes beyond the approval with sensitive data, while a reported incident is unexplained and current assurance is weak.

### Approved and Current Use

| Item | Approved (March 2025) | Today | Reviewed? |
|---|---|---|---|
| Data | Names, work email addresses, shifts | The same, plus bank account numbers and pay rates since May 2026 | **No** |
| Purpose | Scheduling | Scheduling and early pay | **No** |
| People | Number not stated in the approval notes | 3,400 employees | Unknown |
| Ashcombe admin accounts | Not stated | 14 | No review found |
| Wickford staff access | Not stated | Unknown | No |
| Subcontractors | List to be added to the contract | No list on file. Unknown whether early pay added a payment provider. | **No** |

### Conditions and Open Findings

| Ref | Condition or Finding | Due | Status | Evidence |
|---|---|---|---|---|
| Condition 1 | Single sign-on | June 30, 2025 | Live. Whether it was on time is unknown. | Vendor manager's note only. Need the go-live record, and proof that password logins are off. |
| Condition 2 | Subcontractor list added to the contract | May 31, 2025 | **Not met. 535 days overdue** (over 17 months). | No list on file |
| Earlier findings | None supplied | N/A | Unknown | No review since approval was supplied |

"Done, I think" is not evidence. No record shows that anyone accepted the missed condition.

### Assurance Evidence

| Evidence | Covers | Age or Gap | Issues | Accepted? |
|---|---|---|---|---|
| SOC 2 Type 2, unqualified opinion | "Scheduling platform", April 1, 2025 to March 31, 2026 | Ended about 7.5 months ago: **aging** | Not clean: 6 of 40 leavers (15%) kept production access for up to 45 days. "Will be improved" gives no fix, date, or proof. | **In part.** Evidence for scheduling in that period only |
| The same report, for early pay | Early pay began in May 2026, after the period ended | No coverage | Also unclear whether the support system was in scope | **No** |
| Bridge letter | Claims April 1 to December 31, 2026 | Its last six weeks have not happened yet. The past part is too long for a letter to cover. | Vendor's own statement, signed by sales operations, which does not run or oversee the controls as far as the notes show | **No** |
| Security score, 92 of 100 | What is visible from the internet | Date not given | Does not show internal access, the support system, or the incident | **No.** Use for questions only |

**Control expected from Ashcombe:** Review its own admin accounts each quarter. No review was found for the 14 accounts. This is Ashcombe's gap, not Wickford's.

**Subcontractor left out:** The hosting provider is carved out, so this report says nothing about its controls. No follow-up is on file. Ask for its name and its own SOC 2 report, or proof of how Wickford reviews it.

### Performance and Incidents

| Measure or Event | Required | Actual | Result |
|---|---|---|---|
| October 2026 uptime | 99.9% | 99.71% | **Missed** |
| Outage minutes, October | About 44.6 at most | 130 | About 85 over |
| Other months | 99.9% each month | No figures supplied | Unknown |
| Incident notice to Ashcombe | Within 72 hours after Wickford is aware | None, 40 days after October 8 | **Contract breach**, if the news report is right |
| Service credits | Contract terms not supplied | No claim on file | Check the terms and any claim deadline |

**Uptime:** 31 days = 44,640 minutes. 70 + 60 = 130 outage minutes. (44,640 - 130) / 44,640 = 99.71%. Each outage alone was longer than the monthly allowance. If the contract excludes planned maintenance, check whether either outage qualifies.

**Notice:** Wickford reportedly confirmed the entry on October 8. Adding 72 hours gives October 11, which was **37 days ago**. It may have been aware even earlier. The news story of October 20 is not notice from Wickford, and Wickford's silence does not show that Ashcombe is unaffected. The source is a trade news site, so get written confirmation of the facts.

### Issues

Owners and dates below are recommendations. The notes do not name owners.

| # | Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|---|
| 1 | Reported entry to the support system, with no notice | High | Sensitive data may be exposed | Start the notification assessment. Send Wickford the questions below, with a demand to preserve records. | Security lead and counsel | Nov 17 |
| 2 | Early pay runs with no review | High | Bank and pay data went beyond the approval | Pause the feature and feed. Complete `third-party-risk-review` before it restarts. | HR lead | Pause by Nov 20 |
| 3 | Leavers kept production access, with no proof of a fix | High | A control that protects sensitive data failed | Get proof that all 6 accounts are closed, results for leavers since April 1, 2026, and the next report date | Vendor manager | Nov 24 |
| 4 | Subcontractors unknown, and hosting never followed up (Condition 2) | High | An overdue condition that protects sensitive data | Get the full list, including any early pay provider. Add it to the contract. | Vendor manager and counsel | Nov 24 for the list |
| 5 | 14 admin accounts with no review | High | Sensitive data relies on a control with no evidence | Remove accounts that are not needed, confirm MFA and single sign-on, and record the review. Repeat quarterly. | HR system owner | Nov 20 |
| 6 | No exit plan, export test, or scheduling fallback supplied | High | A critical service has no proven way out | Test an export. Write a manual scheduling procedure and an exit plan. | Hotel operations and IT | Export Nov 24, plan Dec 15 |
| 7 | October uptime missed | Medium | One month missed, and service came back. Earlier months are unknown. | Get outage causes and monthly figures since approval. Claim any credits. | Vendor manager | Nov 24 |
| 8 | Tier is wrong | Medium | Medium allows 24 months between reviews. Critical requires 12, so a full review was due by March 2026. | Change the tier to Critical | Vendor risk lead | Nov 20 |
| 9 | No dated proof for single sign-on (Condition 1) | Low | It is live, so this is mainly a records gap | File the go-live record | IT | Nov 24 |

**How to pause early pay safely**

- Scheduling does not need to stop. Confirm with Wickford that the feature can be turned off alone.
- Settle any advances and repayments in progress, and tell employees before the pause. Some may be counting on this money.
- Stop the feed first. **Do not ask Wickford to delete bank or pay data yet.** It must first preserve logs and confirm what was affected, and counsel must agree. Then ask for deletion, with written proof.

**Questions for Wickford: ask for written answers by November 20**

1. When did you become aware, when did the entry begin and end, and is the outsider locked out?
2. Was any Ashcombe data in the support system, including tickets, attachments, screenshots, or exports? Which people and fields?
3. Could the support system, or any credentials in it, reach production or the early pay data?
4. Were any of the 6 leaver accounts, or other accounts of former staff, used?
5. Why did you not notify us within 72 hours?
6. Will you preserve all logs, tickets, and investigation records, and share the investigator's findings?

Until Wickford answers, rotate any Ashcombe keys or passwords that it holds or that were shared in support tickets, and check admin login records since at least September.

### Renewal and Exit

- **Renewal date:** March 1, 2027, for 3 years.
- **Last day to give notice:** March 1, 2027 minus 90 calendar days (28 in February, 31 in January, 31 in December) = **December 1, 2026**.
- **Target:** Send by **Tuesday, November 24**, before the Thanksgiving holiday. Counsel should confirm the delivery method, whether notice counts when sent or received, and that days are calendar days.

| Choice | Effect | View |
|---|---|---|
| Signed short extension, such as 6 months, that replaces the 3-year renewal | Keeps schedules running and leaves time to close the gaps | **Best result, if signed by November 24** |
| Notice of non-renewal | Stops the 3-year renewal. Talks can continue. | **Send it on November 24 if no extension is signed** |
| Let it renew | Commits Ashcombe for 3 years with these gaps open | Not recommended |

A notice of non-renewal is not a decision to leave. It does start a real countdown: service could end around March 1, 2027, 104 days from today, unless a new term is signed. Agree on an extension or a replacement by mid-January.

**Who can approve:** The notes do not say. It should be the executive with authority to sign this contract, with advice from counsel. The vendor manager should confirm the name today.

**Is an exit possible today?** Not safely, on the evidence supplied. Schedules depend on Wickford, and no exit plan, tested export, or substitute is on file.

**Before any new term,** use `vendor-contract-security-review` to cover the subcontractor list, incident notice, early pay data, proof of fixes, and a right to leave if they are not delivered.

### Next Review

- **December 15, 2026 (recommended):** Check every open issue, and decide whether the restriction stays.
- **Mid-January 2027 (recommended):** Decide on the longer term or replacement.
- **After that:** Quarterly checks and a full review every 12 months, as the Critical tier requires.

Review sooner if Wickford confirms exposure, misses the November 20 reply date, issues a new SOC report, changes owner or a subcontractor, or misses uptime again this quarter. Without a new report, the current one is out of date after March 31, 2027.

### Vendor Record Note

> **VND-318, Wickford Workforce. November 17, 2026.** Recommended decision: **Restrict**. Overall risk: High. Recommended tier: Critical (was Medium). Early pay has sent bank account numbers and pay rates of 3,400 employees since May 2026 with no review. A trade news site reported that Wickford confirmed on October 8 that an outsider entered its support system. No notice was received, though the contract requires it within 72 hours. Exposure of Ashcombe data is not confirmed, and a notification assessment is recommended. SOC 2 Type 2 ended March 31, 2026, with an exception for 6 of 40 leavers. It gives no coverage of early pay. Bridge letter not accepted. Condition 2 is overdue since May 31, 2025. Condition 1 is live, with dated evidence missing. No review of 14 admin accounts was found. October uptime was 99.71% against 99.9%. Recommended: pause early pay by November 20, and send notice of non-renewal or sign a short extension by November 24. Last day for notice: December 1, 2026. Approver: to be confirmed.

### Recommended Next Action

**The vendor manager should bring the security lead, counsel, HR, and the contract signatory together today** to open the notification assessment, send Wickford the questions, and approve two dates: early pay paused by November 20, and a signed extension or notice of non-renewal by November 24.
