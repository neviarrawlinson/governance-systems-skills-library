**Do not send the draft as written.** Only 78.5% of the people who should have been trained finished, and 71.4% finished on time. The phishing tests cannot be compared, so "our training works" is not supported. Do not publish names or cut bonuses. A replacement statement is at the end of the Claim Check.

### Training Review Summary

**Program and Period:** Thornbury Dental Group, security awareness training, calendar year 2026 (reviewed January 20, 2027)  
**Mode:** Review  
**Completion Reported:** 98% (412 of the 420 people assigned)  
**Completion Recalculated:** Finished: 412 / 525 = **78.5%**. Finished on time: 375 / 525 = **71.4%**, against a policy target of 95% on time.  
**Recommended Decision:** **Not Effective**  
**Can the Report Be Used As Written?:** No  
**Primary Reason:** 105 people with accounts were never assigned the course: 45 new employees and 60 contractors. HIPAA appears to require training for both groups; counsel must confirm.

Three Not Effective conditions are met, and any one is enough:

1. **A group that must be trained was left out.** See the primary reason above.
2. **A high-risk role had no training for a risk that has already caused an incident.** Payroll had no training on bank-detail fraud, which cost $38,000 in INC-2207.
3. **Fewer than 80% finished by the review date.** The figure is 78.5%, including late finishers.

The fourth condition, worsening behavior, is not claimed because the two phishing tests are not comparable.

### Who Was Covered

| Group | Should Be Trained | Assigned | Finished | On Time | Gap (not finished) |
|---|---|---|---|---|---|
| Employees assigned the course | 420 | 420 | 412 | 375 | 8 |
| Employees hired since July 1 | 45 | 0 | 0 | 0 | 45 |
| Contractors at the front desks | 60 | 0 | 0 | 0 | 60 |
| **Total** | **525** | **420** | **412** | **375** | **113** |
| *of which* billing system administrators known to be unfinished | 3 | 3 | 0 | 0 | 3 |
| *of which* payroll and finance | 14 | Not provided | Not provided | Not provided | Not provided |

**Arithmetic**

- People who should be trained: 465 employees + 60 contractors = 525. No one is on both lists.
- Employees: 465 on the HR list − 45 never assigned = 420, which matches the number in the training tool.
- On time: 412 finished − 37 finished in January 2027 = 375.
- Not finished: 8 + 45 + 60 = 113. Not finished on time: 525 − 375 = 150.
- Even among assigned people only, on-time completion was 375 / 420 = 89.3%, below the 95% target.

**New employees.** The policy's training period for new staff was not provided, so I used December 31, 2026 for all 45. If the policy gives them longer, some may not be due yet. If none of the 45 were due, the figures would be 412 / 480 = 85.8% finished and 375 / 480 = 78.1% on time. Condition 3 would then no longer apply, but the decision would stay the same because of conditions 1 and 2.

### Roles and Content

The course is the same video used since 2023. It covers passwords, tailgating, and email links. No training by role exists.

| Role or Risk | Training Provided | Related Incident | Enough? | Change Needed |
|---|---|---|---|---|
| Payroll and finance (14 people) | General course only; it does not cover bank-detail changes | INC-2207, September 2026, $38,000 lost | No | Fake requests, bank-detail changes, imitation by voice or video, and call-back checks. A second-person approval is also needed (see Issues). |
| Billing system administrators | General course only; 3 have not finished it | None provided | No | Finish the course. Add separate admin accounts, strong MFA, safe remote access, and logging. |
| Front-desk contractors (60) | None | None provided | No | General course, plus handling of patient information and incident reporting |
| New employees with patient-record access (45) | None | None provided | No | The same, completed before access is given in future |
| All staff who handle patient information | General course; the listed topics do not include patient information | None provided | No, unless separate privacy training exists | Allowed use, sharing, disposal, and incident reporting |
| Executives and directors | Not provided | None provided | Cannot tell | Confirm they are on the list. Add targeted fraud and oversight duties. |

### Behavior Measures

| Measure | Earlier (March 2026) | Latest (October 2026) | Comparable? | What It Shows |
|---|---|---|---|---|
| Click rate | 72 / 400 = 18.0% | 37 / 410 = 9.0% | No | Nothing about improvement |
| Report rate | 40 / 400 = 10.0% | 29 / 410 = 7.1% | No | No trend can be drawn, but the draft should not leave it out |
| Repeat clickers | – | 11 people clicked both times | Not a trend | 11 people who would benefit from support |
| Minutes to first report | Not provided | Not provided | – | Worth tracking from the next test |
| Real incidents | – | INC-2207 in September 2026 | – | A deceptive email caused a real loss between the two tests |

**Why the tests are not comparable**

- **Difficulty:** A bonus message that seems to come from HR is hard to spot. A misspelled lottery prize is easy.
- **Timing:** All staff were warned the week before the October test. No warning before the March test was mentioned.
- **Group:** We do not know whether the same people or roles received both messages.

Either of the first two differences could lower the click rate without any change in behavior.

### Claim Check

| Claim | Supported? | Why | Wording That Can Be Used |
|---|---|---|---|
| "98% of staff completed training." | No | 98% is the share of *assigned* people. It leaves out 105 people and counts 37 who finished late. | "Of the 525 people who should have been trained, 412 (78.5%) have finished and 375 (71.4%) finished on time. Our target is 95% on time." |
| "The phishing click rate was cut in half." | The arithmetic is right; the message is misleading | 18.0% to 9.0% is half, but the second message was easier and staff were warned. The report rate is left out. | "Click rates were 18.0% in March and 9.0% in October. Report rates were 10.0% and 7.1%. The tests differed in difficulty and warning, so they do not show a trend." |
| "Our training works." | No | Attendance does not show changed behavior, the tests are not comparable, and payroll was not trained for the fraud that caused a loss. | "We do not yet have evidence that training has changed behavior. We will use comparable tests in 2027." |
| "We will publish the names of repeat clickers and reduce their bonus." | **Do not go ahead** | People who fear punishment may stop reporting mistakes, and early reports limit losses. No legal or HR review was mentioned. | "People who clicked in both tests will receive private support and extra practice." |

#### Statement that can be sent to the audit committee

This assumes that management accepts the actions below. Remove any that it does not accept.

> In 2026, 525 people should have completed security awareness training. As of January 20, 2027, 412 (78.5%) had finished, and 375 (71.4%) had finished by the December 31 due date. Our target is 95% on time, and we did not meet it. The main cause is that 105 people with accounts were never assigned the course: 45 employees hired since July 1 and 60 contractors. Three billing system administrators also have not finished.
>
> We ran two phishing tests. Click rates were 18.0% in March and 9.0% in October. Report rates were 10.0% and 7.1%. The October message was easier to spot and staff were told that a test was coming, so the results do not show whether behavior improved.
>
> In September 2026, a deceptive email led to a change in an employee's bank details and a loss of $38,000. One person could make that change alone, and our training did not cover this type of fraud.
>
> We rate the 2026 program Not Effective. We plan to require a second approval and a call-back for bank-detail changes, train everyone who was missed, add training for high-risk roles, and use comparable phishing tests in 2027. People who clicked in both tests will receive private support.

### Issues

Owners and dates are recommendations, not facts. Ratings use the skill's default guide.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| One person can change bank details alone | High | The $38,000 loss can happen again. Training cannot replace this control. | Require a second approver and a call-back to a number already on file. Add the risk to the register with `risk-register-builder`. | CFO | January 22, 2027 |
| Payroll and finance have no training on payment fraud | High | High-risk role untrained for a risk that has caused a loss | Train all 14 people, using INC-2207 as an example without naming the clerk | Payroll or finance manager, with security lead | February 5, 2027 |
| 60 contractors never assigned | High | They work under direct supervision, so HIPAA appears to count them as workforce | Assign and complete the course and patient-information training | Privacy officer, with front-desk managers | February 12, 2027 |
| 45 new employees never assigned | High | All can reach patient records without training | Assign and complete the same training | HR lead, with privacy officer | February 12, 2027 |
| No control links new accounts to training | High | This allowed both required groups to be missed | Before giving access, check training. Reconcile HR, contractor, and account lists monthly. Add to the risk register. | HR lead and IT lead | February 26, 2027 |
| 3 billing system administrators unfinished; 5 others unfinished; 37 finished late | Medium | Administrators have wide access, and on-time completion missed the target | Finish the 8. Escalate the 3 administrators first. | IT lead and line managers | January 29, 2027 |
| Course unchanged since 2023 and does not list patient information | Medium; High if no separate HIPAA privacy training exists | Old content misses current fraud and a main duty of most staff | Confirm what privacy training exists. Update the course and add role modules. | Security lead and privacy officer | Confirm January 27; update March 31, 2027 |
| Leaders rely on a click rate that cannot be compared | Medium | The committee could wrongly believe that risk has fallen | Use tests of similar difficulty, the same or random groups, and no warning. Show click and report rates together. | Security lead | Before the next test, by March 31, 2027 |
| Plan to publish names and cut bonuses | Medium | It may stop people from reporting | Withdraw it. Give the 11 people private support. Consult legal and HR before using results about any person. | HR lead | Before the report is sent |
| Training records not shown for each person | Low | Only totals were provided | Export the person, course version, date, and result, including leavers | Training tool administrator | February 12, 2027 |

### Rules That May Apply

Counsel must confirm which rules apply and what they require.

| Rule | What It Asks | Why the Facts Point to It |
|---|---|---|
| HIPAA Security Rule, 45 CFR 164.308(a)(5) | A security awareness program for all workforce members, including management. It sets no fixed interval. | 105 people with accounts were not trained. "Workforce" includes contractors under the organization's direct control. |
| HIPAA Privacy Rule, 45 CFR 164.530(b) | Train the workforce for their functions, train new members within a reasonable time, and document it | New employees have had no assigned training, some possibly since July. The course does not list patient information. |

A final HIPAA Privacy Rule change published November 19, 2026 needs compliance by July 19, 2027. Ask counsel whether Thornbury's policies must change; if they do, the people affected will need training.

### Missing Information

None of these items would change the Not Effective decision by itself. Each could change a figure, a rating, or an action.

- **Policy period for new staff, and the 45 hire dates.** If 10 or more are not yet due, completion reaches 80% or more.
- **Other training.** Any separate HIPAA privacy training, or training given to contractors by their agency, could change the content and contractor ratings.
- **Bank-detail process since September.** If a second approval has been added, that issue is lower.
- **Payroll and finance completion** for the 14 people.
- **Executives and directors.** Are all those with accounts on the lists? If not, the total and the gap are larger.
- **Match by name.** The employee count matches, but names were not compared. Leavers among the 412 would lower completion.

### Training Record Note

> **January 20, 2027: Review of 2026 security awareness training, Thornbury Dental Group.** Decision: Not Effective. People who should be trained: 525 (465 employees and 60 contractors). Finished: 412 (78.5%). On time by December 31, 2026: 375 (71.4%), against a 95% target. Never assigned: 105 (45 employees hired since July 1 and 60 contractors). Three billing system administrators are unfinished. Course unchanged since 2023; no training by role. Phishing tests in March (18.0% clicked, 10.0% reported) and October (9.0% clicked, 7.1% reported) are not comparable because of difficulty and advance warning. INC-2207 ($38,000) involved a risk not covered by training and a change that one person can make alone. The draft statement to the audit committee was not supported and should be replaced. The new-staff period and any separate privacy training remain to be confirmed. HIPAA points are for counsel to confirm.

### Recommended Next Action

The CFO should require a second approver and a call-back for every bank-detail change by January 22, 2027. Until the draft is replaced with the statement above, whoever is preparing the committee report should hold it.
