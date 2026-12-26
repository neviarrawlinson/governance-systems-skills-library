**No. The steering committee should not approve PayPredict for a January 11, 2027 start.** The assessment's "Residual risk: Low" is not supported. On its own figures, the model is no more accurate than assuming that everyone pays, and it wrongly flags customers on the medical needs list almost four times as often as customers overall. It could then start their disconnection with about 30 seconds of human review.

### AI Risk Summary

System: PayPredict (Marrowstone Analytics), a payment score plus an agent that books disconnection visits, sends final notices, and updates cases  
Mode: Review  
Organization's Role: User  
Autonomy: Acts Alone (the project team claims "Decides with Human Approval", but the review is nominal)  
Current Status: Not Started. Staff decide today. Ratings below are for the proposed use.  
Highest Residual Risk: Critical  
Recommended Decision: Reject  
Primary Reason: The design lets a score lead to loss of electricity with no real human check, and the team's own table shows a much worse error rate for medically vulnerable customers. More information would not fix this. A redesign is needed.

**What a redesign needs:** a person makes each disconnection decision, customers on the medical needs list are kept out of the automated route, the agent has minimal access, and local tests show that the model adds value.

### Intended Use and People Affected

**Proposed use:** Score customers who are behind on payment as "will not pay". The agent then books the disconnection visit, sends the final notice, reads email replies, and updates the case.

**Out of bounds:** The assessment names no limits. Recommended limits:

- No disconnection visit or final notice started by the score or the agent.
- No use of the score for customers on the medical needs list, except in testing.
- No use of the score for other purposes, such as deposits, credit, or new accounts.

**People affected:** Customers behind on payment, and everyone in their homes, including children and people who rely on electrical medical equipment. They did not choose to be scored. Brightwell supplies 210,000 homes. The number behind on payment was not provided.

| Error | Harm to the person | Harm to Brightwell |
|---|---|---|
| Wrong "will not pay" | A final notice and a disconnection visit for someone who would have paid. Loss of power can be dangerous, and restoring it does not undo the harm. | Complaints, claims, regulatory attention, and wasted visits |
| Wrong "will pay" | Debt may grow before anyone offers help | Late or lost payment |

The first error is much more serious. A single accuracy figure hides that difference.

### Evidence Check

| Claim | Evidence | What It Really Shows | Accepted? |
|---|---|---|---|
| "Accuracy is 94%" | Vendor figure. 6% did not pay in the same test. | Always answering "will pay" is right for 100% − 6% = **94%**. The model shows no gain in accuracy over that rule. | No |
| The test data is suitable | Gas customers in Florida, 2023 | The fuel, state, climate, and period all differ from electricity in Colorado in 2027. It is also unclear whether the test covered all customers or only those behind on payment, the only group that Brightwell will score. | No |
| "Fairness: checked, no issue" | Wrong flags: 3% overall, 11% on the medical needs list | 11 ÷ 3 = **3.7 times** the overall rate. The table contradicts the claim. The number of cases, the source of the data, and results for other groups are missing. | No, contradicted |
| "A human approves every case" | 2 reviewers, 1,920 cases a day, 8-hour shifts, score only | 2 × 28,800 seconds ÷ 1,920 = **30 seconds per case**, with no breaks. Reviewers see no reasons, payment history, or medical status. | No, nominal |
| Full access is needed | Stated reason: to avoid changing it later | This is convenience, not need. | No |
| Customers can reply by email | The agent reads replies and updates the case | Outside text reaches an agent that has full access. No protection against prompt injection is described. | Not as a safeguard |
| "ISO 42001 certified" | No certificate or scope provided | Even if valid, it covers the vendor's management system within a stated scope. It does not show that PayPredict is accurate or fair for Brightwell. | No, unproven and not enough |
| "NIST AI RMF 2.0 certified" | None | NIST does not certify against the AI RMF. Version 2.0 is only a draft, released December 9, 2026, with comments open until February 8, 2027. The final version is 1.0. | No |
| Continuous improvement needs "no action from us" | Vendor statement | The model can change without notice, so the version tested may not be the version in use. Each change needs a new test. | No |
| "We will raise a ticket" | None | A ticket does not stop the agent, cancel a visit, or help a customer. | No |
| "No Colorado rule applies" | The 2024 act was delayed | The 2024 act (SB 24-205) was **replaced** by SB 26-189, signed May 14, 2026. Its main duties start **January 1, 2027**, 10 days before the planned launch. It may apply. | No |
| "Residual risk: Low" | The claims above | No working safeguard supports it. | No, Critical |

**What the error figures suggest.** This estimate assumes that the 3% came from the same test as the 94%. That needs confirmation. Per 1,000 customers:

- Total errors: 6% = 60. Wrong "will not pay" flags: 3% = 30. Missed non-payers: 60 − 30 = 30.
- Of the 60 real non-payers, the model found 60 − 30 = 30.
- It flagged 30 right + 30 wrong = 60. **About half of the flagged customers would have paid.**

**What this could mean each day.** If the 1,920 daily cases are all the customers scored, 3% is about **58 wrong flags a day**. If they are only the customers already flagged, about half, or **960 a day**, could be wrong. Local rates may differ. For every 100 medical-list customers scored, about 11 would be wrongly flagged.

### Risks to the Organization

No safeguard is in operation for the proposed system, so inherent and residual ratings are the same.

| Ref | Risk | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|
| O1 | Wrongful disconnections at scale lead to claims, regulatory action, and loss of trust | Critical | None. The planned review is nominal. | Critical |
| O2 | Brightwell pays for and relies on a model that adds no shown accuracy and may miss half of non-payers | High | None. No local test. | High |
| O3 | Text in a customer email makes the agent change cases, cancel or book visits, or reveal data | High | None described | High |
| O4 | With full access, one agent error or a stolen account changes or exposes many customer records | High | None | High |
| O5 | A vendor update changes results without Brightwell knowing | High | None | High |
| O6 | Launch goes ahead on a wrong legal position and with no privacy assessment | High | None. The privacy assessment has not started. | High |
| O7 | The agent or vendor fails, and nobody can stop it quickly or return to manual work | Medium | None shown. Staff do the work today, but no plan keeps that ability. | Medium |

### Impacts on People and Society

| Ref | Who | Impact | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|
| P1 | Customers on the medical needs list, and their households | Wrongly set for disconnection at 3.7 times the overall rate, with possible serious harm to health | Critical | None. Reviewers do not see medical status. | Critical |
| P2 | Other customers who would have paid | Wrong final notice, and possible loss of an essential service | Critical | None. The planned review is nominal. | Critical |
| P3 | Customers who cannot pay, rather than will not | A correct score still leads to disconnection, with no step shown for hardship or a payment plan | High | None described | High |
| P4 | Any customer in the system | Personal or medical data is exposed, or a case is changed, through the agent | High | None described | High |
| P5 | Every scored customer | Is not told that AI was used and has no clear route to a person or a correction | High | None. Replies go to the agent. | High |
| P6 | Customers wrongly scored "will pay" | Debt grows before help is offered | Medium | None described | Medium |

P1 and P2 are Critical because loss of an essential service is High severity, and the test results already show the errors (High likelihood).

### Oversight and Control Test

| Question | Answer | Gap |
|---|---|---|
| What can it do with no approval? | In practice, everything: book visits, send final notices, and update cases. Full access may allow much more. A sent notice and the harm from lost power **cannot be undone**. A booked visit can be cancelled if someone notices in time. | No list of permitted actions, no enforced limits, and no real approval gate |
| Can the reviewer realistically disagree? | No. There are 30 seconds per case, and only the score is shown. | At a recommended 10 minutes per case, 2 reviewers can handle 57,600 ÷ 600 = 96 cases a day. Handling 1,920 would need 40 reviewers. |
| Who can stop it, and how fast? | Not provided. The only plan is a vendor ticket. | No named person, no stop control, and no test of it |
| What happens when the model changes? | Nothing. The vendor changes it continuously. | No notice, fixed version, new test, or right to refuse a change |
| How does a person challenge a result? | By replying to an email that the agent reads | No notice of AI use, no explanation, no route to a person, and no pause on disconnection during a dispute |

### Required Changes

All owners are recommendations. "Before launch" means before any use that affects a customer.

| Change | Risk It Reduces | Before Launch? | Owner |
|---|---|---|---|
| Remove the agent's ability to book disconnection visits and send final notices. A trained employee makes and records each decision. | O1, P1, P2 | Yes | Head of Customer Operations |
| Block customers on the medical needs list from the score-based route in the system itself, not by an instruction to the agent. Send them to specialist staff. | P1 | Yes | Head of Customer Operations and IT Lead |
| Give reviewers the account history, reasons, medical status, and hardship options, with enough time and authority to overrule | O1, P1, P2, P3 | Yes | Head of Customer Operations |
| Test on recent Brightwell cases. Compare with "always pays" and with current staff decisions. Report both kinds of error, overall and by group. | O2, P1, P2, P6 | Yes | Data Lead, independent of the vendor |
| Replace full access with a separate agent account, only the permissions needed, volume limits, and logs | O3, O4, P4 | Yes | IT Security Lead |
| Send email replies to staff. Email text must not start an action or update a case. | O3, P4, P5 | Yes | IT Security Lead |
| Agree contract terms: fixed version, advance notice of changes, right to refuse, incident notice, and test access. Test again after each change. | O5 | Yes | Procurement Lead |
| Complete the privacy assessment (`privacy-impact-assessment`) and the vendor review (`third-party-risk-review`) | O6, P4 | Yes, and before any personal data goes to the vendor | Privacy Lead and Procurement Lead |
| Get counsel's written view on the Colorado questions below | O6 | Yes | General Counsel |
| Tell customers when AI is used, explain decisions, and offer correction and human review. Pause disconnection during a dispute. | P2, P3, P5 | Yes | Head of Customer Operations |
| Name a person who can stop the system, practice the stop, and keep the manual process ready | O1, O7 | Yes | System Owner (to be named) |

**Smaller use that could start sooner:** After the privacy assessment, run PayPredict on past or current cases beside the staff process. Staff do not see the scores, the agent has no access, and no customer is affected. If local results are good, the next step could be to use the score only to offer payment help earlier.

**Expected residual risk after these changes:** Medium, as a forecast. It depends on local test results and on human review that works in practice.

### Monitoring and Stop Conditions

These apply to a redesigned system. **Every value, frequency, and role is a recommendation** for Brightwell to confirm.

| Measure | Watched By | How Often | Stop or Review When |
|---|---|---|---|
| Medical-list customers entering the score-based route | Head of Customer Operations | Daily | Stop at 1 case |
| Disconnection visit or final notice without a recorded human decision | System Owner | Daily | Stop at 1 case |
| Wrong "will not pay" rate, overall and by group | Data Lead | Weekly at first, then monthly | Stop if any group's rate is over 1.25 times the overall rate, with enough cases to be meaningful |
| Accuracy compared with "always pays" and staff decisions | Data Lead | Monthly | Stop if the model is no better than either |
| Review time and overrule rate | Head of Customer Operations | Weekly | Review if the average is under 10 minutes or fewer than 2% are overruled |
| Second check of a sample without seeing the score | Quality Lead | Monthly, 50 cases | Review if more than 5% of decisions differ |
| Agent actions outside its permitted list, or started by email text | IT Security Lead | Continuous alerts | Stop at 1 case |
| Vendor model change | System Owner | Each change | Stop until the new version passes the local tests |
| Complaints and AI incidents | Privacy Lead | Weekly | Stop at any wrongful disconnection. Review any other upheld complaint. |

### Framework Coverage

References are to AI RMF 1.0, the final version, and ISO/IEC 42001:2023.

| Function | Covered | Main Gap | ISO/IEC 42001 |
|---|---|---|---|
| Govern | Partly | A committee will decide, but no system owner, risk tolerance, or incident role is named. | Clause 5, A.3 |
| Map | Partly | The use is described, but harm to customers, limits on use, and the medical list are not addressed. | Clauses 6.1.4 and 8.4, A.5, A.9 |
| Measure | Partly | There is a vendor test, but no baseline, local data, or action on the difference between groups. | Clause 9.1, A.6.2, A.7 |
| Manage | No | No real oversight, stop control, change control, monitoring, or route to challenge a result. | Clauses 6.1.3 and 8.3, A.8, A.10 |

### Questions for Counsel and Missing Facts

**For counsel**

1. **Colorado SB 26-189** may apply from January 1, 2027. The deciding fact is whether a decision to disconnect electricity is a covered decision, for example as an essential government service, housing, or a financial service, and whether Brightwell's status as a cooperative matters. If it applies, users of the technology must give notice, explain an adverse decision within 30 days, allow correction and, where commercially reasonable, meaningful human review, and keep records for three years. The attorney general's rules were still in progress in late 2026, so check their status.
2. **Utility disconnection rules** may apply, including any on notice, medical needs, or weather. The deciding facts are which rules cover this cooperative and what its own member terms say.
3. **Discrimination and consumer protection laws** may apply. The deciding facts are the higher error rate for the medical needs list, and whether that list or a model input stands in for disability or another protected trait.

**Missing facts that affect the redesign**

- What is a "case": every customer scored, or only those flagged? How many customers on the medical needs list would be scored?
- Where did the fairness table come from, how many medical-list customers were in it, and is each rate a share of all customers or only of those who paid?
- Which inputs does the model use? Were the test cases also used in training, and which version was tested?
- How do current staff decisions perform, including for the medical needs list?
- Does anyone check medical status or payment again between the booking and the visit?
- Has customer data already gone to Marrowstone, or is the agent's account already active? If so, turn the account off and tell the Privacy Lead now.

### Assessment Record Note

> **December 14, 2026. PayPredict (Marrowstone Analytics), proposed start January 11, 2027. Recommendation: Reject the current design. Highest residual risk: Critical.** The vendor's 94% accuracy equals the result of assuming that every customer pays. The test used Florida gas customers from 2023. Wrong "will not pay" flags were 3% overall and 11% for the medical needs list. Two reviewers would have about 30 seconds per case and see only the score, so the system is treated as acting alone. The agent would have full access and would act on customer emails. The model may change without notice. There is no tested stop. NIST does not certify against the AI RMF, and version 2.0 is a draft. The vendor's ISO/IEC 42001 certificate was not provided and would not prove the product's accuracy. Colorado SB 26-189 may apply from January 1, 2027, and counsel should confirm. The privacy assessment has not started. Staff should keep making these decisions. A test with no effect on customers may be proposed after the privacy assessment. A redesign needs a new assessment.

### Recommended Next Action

The project sponsor should withdraw the January 11 launch request before December 17. In its place, the sponsor should ask the committee to keep staff decisions in place and to authorize the privacy assessment and a plan for a local test that affects no customer.
