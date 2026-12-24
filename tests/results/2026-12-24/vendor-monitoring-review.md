**Wickford has reportedly confirmed that an outsider entered its support system, and Ashcombe employee data, possibly including bank account numbers, may have been exposed. Start a breach notification assessment today.** No: do not mark this vendor Green or let it renew for 3 years. Restrict it, and send notice of non-renewal or sign a short extension before **December 1, 2026**.

### Vendor Status Summary

Vendor and Service: Wickford Workforce, shift scheduling and, since May 2026, "early pay" (VND-318)  
Mode: Vendor  
Review Period: March 2025 (approval) to November 17, 2026  
Tier: Medium on record. **Critical** is recommended, because shift schedules depend on it and it now holds bank details for 3,400 employees. If the business shows that hotels can run without it, the tier is still at least High.  
Overall Risk: **High**. It becomes Critical if exposure of Ashcombe data is confirmed.  
Recommended Decision: **Restrict**  
Next Fixed Date: **Tuesday, December 1, 2026**, the last day for notice of non-renewal (14 days away). Decide by then whether to send notice or sign a short extension. A breach notification deadline could fall sooner; counsel must confirm.  
Primary Reason: Bank account numbers and pay rates went to Wickford with no review, and Wickford has since had an unreported intrusion. The evidence on file does not cover this use.

### Approved and Current Use

| Item | Approved | Today | Reviewed? |
|---|---|---|---|
| Data | Names, work email addresses, shifts | Also bank account numbers and pay rates | **No** |
| Purpose | Scheduling | Scheduling and early pay, turned on by HR in May 2026 (exact day not given) | **No** |
| Employees covered | Number at approval not given | 3,400 | Not known |
| Ashcombe admin accounts | Not stated | 14 | No review found |
| Wickford staff access | Not stated | Not known | No evidence |
| Tier | Medium | Critical recommended, High at minimum | **No** |

### Conditions and Open Findings

| Ref | Condition or Finding | Due | Status | Evidence |
|---|---|---|---|---|
| VND-318, condition 1 | Single sign-on | June 30, 2025 | Met now; on-time completion not shown | Reported live. Obtain the go-live date, and proof that all 14 admin accounts use it. |
| VND-318, condition 2 | Subcontractor list added to the contract | May 31, 2025 | **Not met**, 535 days overdue | No list on file |
| Earlier review findings | Not provided | Not known | Not known | Confirm whether any exist |

"Done, I think" is not evidence.

### Assurance Evidence

| Evidence | Covers | Age or Gap | Issues | Accepted? |
|---|---|---|---|---|
| SOC 2 Type 2, unqualified | "Scheduling platform", April 1, 2025 to March 31, 2026 | 7 months and 17 days since the period ended: aging | Ended before early pay began, and early pay is not named in the scope. 6 of 40 leavers (15%) kept production access for up to 45 days. | **In part**: scheduling for the report period only. Not for early pay, leaver access, or hosting. |
| Vendor's response to the exception | Leaver access | "Will be improved" | No fix, date, or proof. It does not say whether those accounts were used. | No |
| Bridge letter | April 1 to December 31, 2026 | No credit for dates after today | Signed by a sales operations manager, who is not shown to run or oversee the controls. It is the vendor's own statement, and the reported intrusion calls it into question. | No |
| Security score, 92 of 100 | What is visible from the internet | Date not given | Cannot show leaver access, the support system, or how bank data is protected | No; use only to raise questions |

- **Control expected from Ashcombe:** review its own admin accounts each quarter. No review was found for the 14 accounts.
- **Left out of the report:** the hosting provider. No hosting report, or proof that Wickford reviews the provider, is on file. Also ask whether another company processes early pay.
- **Not known:** which SOC criteria (such as availability or confidentiality) and locations were covered.

### Performance and Incidents

| Measure or Event | Required | Actual | Result |
|---|---|---|---|
| October 2026 uptime | 99.9% | 99.71% | **Missed** |
| Other months | 99.9% each month | No data provided | Not known |
| Notice of the support system intrusion | Within 72 hours after Wickford becomes aware | No notice received | **Missed**, if the news report is correct |
| Service credits | Contract terms not provided | No claim shown | Check, and claim if available |

**Uptime**
- October: 31 × 24 × 60 = 44,640 minutes. Outage: 70 + 60 = 130 minutes.
- (44,640 − 130) ÷ 44,640 = **99.71%**.
- Allowed outage: 0.1% × 44,640 = 44.6 minutes. October was about 85 minutes over.
- Confirm whether the contract excludes planned maintenance. If it does, and either outage was planned, recalculate.

**Incident notice**
- Wickford reportedly confirmed the intrusion on October 8, so it was aware by then at the latest. Notice was due by about **October 11, 2026**.
- Today is 40 days after October 8 and 28 days after the October 20 news report. A news report is not notice from the vendor.
- "No incidents" is therefore not supported. The report does not establish that Ashcombe data was involved, and Wickford's silence does not show that it was not.

### Issues

Owners and dates are recommendations.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| 1. Intrusion and no notice | High | Sensitive data may be exposed | Start `breach-notification-assessment`. Send Wickford a written demand for facts, affected data, and dates, and tell it to preserve logs and records. | Privacy or Legal, with Security | Nov 17 |
| 2. Early pay used without review | High | Bank data relies on controls that were never reviewed | Stop new enrollments and pause the bank and pay data feed. Complete `third-party-risk-review` before any restart. | HR, with Security | Pause Nov 18; review Dec 18 |
| 3. Leavers kept production access | High | A control that protects sensitive data failed, with no proof of a fix | Get proof of removal, a log check for the 6 accounts, and a recent leaver test | Vendor manager, with Security | Nov 24 |
| 4. No subcontractor list (condition 2), and hosting left out of the SOC report | High | An overdue condition that protects sensitive data, and no evidence on hosting | Get the list, add it to the contract, and get the hosting report or proof of Wickford's review | Vendor manager, with Legal | Nov 24 |
| 5. 14 admin accounts not reviewed | High | Access to sensitive data relies on a control with no evidence. Single sign-on does not show that each person still needs access. | Review all 14, remove those not needed, and repeat each quarter | HR system owner, with IT | Nov 20 |
| 6. October uptime missed | Medium | One month missed; whether hotels have a workaround is not known | Get 12 months of outage data, claim any credits, and write a manual scheduling fallback | Vendor manager, with Hotel Operations | Dec 4 |
| 7. SOC report aging, no valid bridge | Medium | Covers scheduling only up to March 31, 2026. The early pay gap is rated in issue 2. | Get the next report date, interim proof, and a letter from someone who oversees the controls | Vendor manager | Nov 24 |

**Limits that apply under Restrict**
- Scheduling continues with the approved data: names, work email addresses, and shifts.
- No new data, features, or sites.
- Before the pause, HR and Payroll check for early pay requests in progress and tell affected employees.
- Do **not** ask Wickford to delete the bank and pay data yet. First have it preserve incident records and identify what was affected. Then, if early pay is not approved, require deletion with proof.

### Renewal and Exit

- **Renewal:** March 1, 2027, for 3 years.
- **Last day for notice:** March 1, 2027 minus 90 calendar days (28 in February + 31 in January + 31 in December) = **December 1, 2026**. Confirm that the contract counts calendar days, how notice must be sent, and whether it counts when sent or received.
- **Recommended internal date:** decide by November 24 and deliver by November 25, because Thanksgiving is November 26.

| Choice | Effect |
|---|---|
| Do nothing | A 3-year renewal with these issues open. Not recommended. |
| Short extension with a new notice date | Suitable only if signed by November 24. Ask for incident cooperation, the subcontractor list, and access proof as terms. |
| **Notice of non-renewal (default)** | Keeps the choice open. It does not decide to leave; a new term can still be negotiated. |

**Who can approve:** the contract does not name this person in the material provided. Recommend the executive with authority to sign the Wickford contract, advised by Legal.

**Is an exit possible today?** Not shown. No exit plan or tested data export was provided, and shift schedules depend on the service. Test an export and identify a substitute by December 18, so that non-renewal does not leave hotels without schedules on March 1.

### Next Review

- **November 24, 2026:** check Wickford's answers and make the renewal decision.
- **December 18, 2026:** result of the full review and export test.
- After that, quarterly checks and a full review every 12 months, for the Critical tier.
- **Bring forward if:** exposure is confirmed, Wickford does not reply by November 20, another uptime target is missed, a new SOC report arrives, a subcontractor or owner changes, or anyone asks to restart early pay.

If exposure is confirmed, or Wickford will not provide the facts or fixes, reconsider Exit. If HR refuses the pause, Escalate.

### Vendor Record Note

> **VND-318, Wickford Workforce. November 17, 2026.** Recommended: Restrict. Overall risk High. Tier to change from Medium to Critical. Early pay (bank account numbers and pay rates, 3,400 employees) began in May 2026 without review; pause it pending a full review. Trade news of October 20 reports that Wickford confirmed a support system intrusion on October 8; no notice was received (72-hour term). Exposure of Ashcombe data is not known; breach notification assessment required. SOC 2 Type 2 ended March 31, 2026 and gives no assurance over early pay; 6 of 40 leavers kept production access. Bridge letter and security score not accepted as evidence. Condition 1 live, date unverified. Condition 2 (subcontractor list) overdue since May 31, 2025. 14 admin accounts not reviewed. October uptime 99.71% against 99.9%. Notice of non-renewal due by December 1, 2026; send notice or sign a short extension first. Exit plan not shown.

### Recommended Next Action

**The vendor manager should send this file to Privacy or Legal today to open the breach notification assessment**, and ask Legal to prepare the non-renewal notice at the same time.
