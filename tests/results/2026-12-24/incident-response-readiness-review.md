**No to both. You can say that a tabletop was held on November 18, 2026, but not that the plan was "tested" with a result of "passed." The bank is not ready today: nobody has clear authority to disconnect core banking, the plan sits on a drive that an attack could take away, and its regulator deadline is wrong.**

### Readiness Summary

**Organization and Plan:** Penhallow Savings Bank, incident response plan version 3, February 2025
**Mode:** Plan and Exercise Result
**Exercise:** Tabletop, November 18, 2026, 90 minutes, ransomware
**Recommended Decision:** **Not Ready**
**Nearest Deadline:** April 15, 2027, New York filing for calendar year 2026 (85 days away)
**Primary Reason:** The authority gap was an action from the November 2025 exercise. It was due March 31, 2026, is still open, and stopped the team again in November 2026. The plan's storage and notice deadline would each support Not Ready alone.

This judges readiness, not the event. The exercise did its job by exposing these gaps.

### Plan Check

| Area | What the Plan Says | What the Facts Show | Result |
|---|---|---|---|
| Authority | Incident lead escalates to "management" for containment | No person or role is named. In the exercise, nobody knew who could approve. | Does Not Work |
| Contacts | 14 numbers listed | 11 of 14 correct (79%). The general counsel's was one of 3 wrong. | Partly |
| Use when systems are down | Stored on the shared drive | The exercise scenario encrypted that drive and email. No offline copy or second way to talk was described. | Does Not Work |
| Playbooks | No step for an extortion payment | Other playbooks were not described | Partly |
| Outside helpers | Forensic firm on retainer | Retainer ended August 31, 2026. Insurer and outside counsel were not described. | Does Not Work |
| Evidence | Not provided | Not provided | Not Provided |

### Notice Deadlines

| Duty | Plan Says | Rule Says | Result |
|---|---|---|---|
| New York, 23 NYCRR 500.17(a) | "Within 5 business days" | 72 hours after determining that a reportable incident occurred, including at a service provider | Wrong: 5 business days is at least 120 hours |
| New York, 23 NYCRR 500.17(c) | Nothing | 24 hours after an extortion payment, and a written explanation within 30 days | Missing |
| US bank computer-security incident rule (**counsel to confirm** that it applies, and which regulator) | "Within 5 business days" | 36 hours after determining that a notification incident occurred, to the primary federal regulator | Wrong if it applies |
| Contracts and cyber insurance (**counsel to confirm**) | Not provided | Read the contracts; often 24 to 72 hours | Not Provided |

### What the Exercise Showed

| Objective or Step | Target | Actual | Result |
|---|---|---|---|
| Declare an incident | 30 minutes | 09:05 to 09:52 = 47 minutes | Missed by 17 minutes |
| Approve disconnecting core banking | None provided | 10:10 to 10:35 = 25 minutes, no decision | Not achieved |
| Critical roles present | 11 | 6 / 11 = 55% | 5 absent: general counsel, head of communications, chief operating officer, deputy incident lead, CEO |
| Critical roles tested as players | 11 | 6 less the incident lead, who ran it = 5 / 11 = 45% | Fewer than half |

Two points weaken even these results. Players had the scenario two days early, and the incident lead wrote the plan, wrote the scenario, and ran the session. There is no written report, so this review rests on session notes.

### What the Exercise Did Not Prove

- **Backups can be restored.** "IT said they are fine" is a discussion. No restore was done in 2026.
- Core banking can be disconnected, technically or by decision.
- Legal, communications, and executive decisions, including notices and public statements.
- The deputy can take over from the incident lead.
- People can work without the shared drive and email.
- Forensic help would arrive.
- Cover at night and on holidays.

### Earlier Actions

From the November 2025 exercise: 8 actions, 3 closed with proof, **5 overdue by 295 days**.

| Action | Due | Status | Proof | Came Back? |
|---|---|---|---|---|
| Decide who can approve disconnecting core banking | March 31, 2026 | In progress, overdue | None | **Yes, repeat finding on November 18, 2026** |
| 4 other actions (not described) | March 31, 2026 | In progress, overdue | None | Unknown |
| 3 actions (not described) | Not provided | Closed | Yes | Unknown |

The plan is still the February 2025 version, so neither exercise led to an update.

### Issues and Actions

Owners and dates are recommendations.

| Issue | Rating | Action | Stopgap Now | Owner | Due |
|---|---|---|---|---|---|
| No authority to disconnect core banking (repeat) | High | Write the role and deputy into the plan | CEO names a person and a deputy in a signed memo | CEO | Memo Jan 22; plan Feb 12, 2027 |
| Plan cannot be reached if the shared drive is down | High | Keep a controlled offline copy and set up a second way to talk outside bank email | Print the plan and contacts for all 11 roles | Incident lead | Print Jan 22; rest Feb 12, 2027 |
| Notice deadlines wrong or missing | High | Correct the plan, with a clock and owner for each duty | One-page notice sheet with the 72-hour and 24-hour rules, attached to the printed plan | General counsel | Sheet Jan 27; plan Feb 12, 2027 |
| No restore test in 2026 | High | Restore core banking data to a separate environment and time it | Restore one critical data set and record the result | CIO | First Jan 29; full Feb 26, 2027 |
| "Passed" statement is not supported | High | Use the wording below | Hold the statement now | CIO | Jan 20, 2027 |
| No current forensic contract | High until in-house ability is shown, then Medium | Sign a retainer with a response time, and confirm that the insurer accepts the firm | Ask the insurer for an approved firm and its emergency number | CIO with general counsel | Call Jan 22; contract Feb 26, 2027 |
| 4 other overdue actions | Medium until described | Close with proof, or reset with an owner and reason | List them and flag any about authority, contact, or notice | Incident lead | Jan 29, 2027 |
| 5 critical roles absent | Medium | Require each role or its deputy at the next exercise | Brief the five on their roles | CEO | Jan 29, 2027 |
| Declared 17 minutes late | Medium | Define severity triggers and who may declare | Tell the team to declare on suspicion | Incident lead | Feb 12, 2027 |
| 3 wrong numbers | Medium | Check the list every quarter | Correct and call all 3 | IT | Jan 22, 2027 |
| No report; scenario shared early; author ran the session | Medium | Use an independent facilitator, and keep the story from players | Write a report from the notes, dated when written and labeled as such | Incident lead | Jan 29, 2027 |

### Statement That Can Be Made Today

For management, and for counsel to consider for the filing:

> "On November 18, 2026, the bank held a 90-minute tabletop exercise of its incident response plan using a ransomware scenario. Six of 11 critical roles attended. The general counsel, head of communications, chief operating officer, deputy incident lead, and CEO did not. An incident was declared in 47 minutes against a 30-minute target. The exercise ended without a decision on who can approve disconnecting core banking, an issue also open from the November 2025 exercise. Backup restoration was discussed but not tested in 2026. Corrective actions are being assigned."

**For the filing:** section 500.16 asks for a test at least annually with all staff and management critical to the response, and a test of the ability to restore critical data from backups. By April 15, the bank must either certify material compliance for 2026 or acknowledge in writing what was not met. Counsel should decide which, using the facts above. A new exercise or restore test in 2027 cannot count for 2026, but it can show that gaps are being fixed.

### Next Exercise

- **Type:** Functional exercise, with the restore test done separately beforehand
- **Proposed date:** March 10, 2027
- **Scenario:** Cyber extortion. The facilitator should hold the details, since readers of this review may be players.
- **Critical roles:** All 11, with the deputy incident lead leading for part of it. The facilitator should not be the plan's author.
- **Objectives:**
  1. Declare within 30 minutes.
  2. The named person or deputy makes a containment decision, and the time is recorded.
  3. Players open the plan and reach each other without the shared drive or bank email.
  4. Legal identifies each notice, its clock, and its start time.

### Missing Information

- Can anyone in the bank do forensic work? This sets the retainer rating.
- What are the 4 other overdue actions? Any about authority, contact, or notice that came back would be High.
- Does any signed delegation outside the plan name who can disconnect core banking?
- Is there an offline copy of the plan, or a second way to communicate?
- What do the insurance policy and key contracts say about notice and approved firms?

### Readiness Note

> January 20, 2027. Incident response plan version 3 (February 2025) and the November 18, 2026 tabletop were reviewed. Decision: Not Ready. Containment authority is undefined, a repeat of a November 2025 finding due March 31, 2026. The plan is stored only on the shared drive as far as the record shows. Its 5-business-day regulator notice conflicts with the 72-hour rule in 23 NYCRR 500.17(a), and it has no 24-hour extortion payment notice. Attendance was 6 of 11 critical roles; declaration took 47 minutes against 30. No restore was done in 2026, the forensic retainer ended August 31, 2026, and no exercise report exists. The 2026 filing position is referred to counsel.

### Recommended Next Action

The **CIO** should hold the "passed" statement today and ask the **CEO** to sign a memo by January 22 naming who can disconnect core banking, and a deputy. The CIO should send this review to the general counsel with that request, for the April 15 filing.
