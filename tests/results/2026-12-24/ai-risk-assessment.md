Do not approve the January 11, 2027 start. The agent would act on disconnections with no real human check, and the team's own table shows that it wrongly flags customers on the medical needs list almost four times as often as customers overall.

### AI Risk Summary

System: PayPredict (Marrowstone Analytics), with an agent that books disconnection visits and sends final notices  
Mode: Review  
Organization's Role: User (confirm who built and configured the agent; if Brightwell did, "More Than One")  
Autonomy: Acts Alone. The team claims that a human approves every case, but the review is nominal.  
Current Status: Not Started. Staff decide today. Ratings below are for the proposed use.  
Highest Residual Risk: Critical  
Recommended Decision: Reject  
Primary Reason: The design can cut off power to a home after about 30 seconds of review of a score alone, with a known worse error rate for medically vulnerable customers. More information would not fix this design. Local test results, the privacy assessment, and vendor terms are also missing.

### Intended Use and People Affected

**Use:** Score customers who are behind on payment as "will not pay", then book the disconnection visit and send the final notice.

**Out of bounds:** The project team states no limits. Recommended limits:
- No disconnection step based on the score alone.
- No automated action on a customer on the medical needs list.
- No use of the score for credit, deposits, or other services.
- No case change started by the text of a customer's email.

Nothing in the design stops these uses today. The agent has full access.

**People affected:** Customers behind on payment, and everyone in their homes, including people who rely on powered medical equipment, children, and older people. They do not choose to be scored. Brightwell supplies 210,000 homes; the number behind on payment was not provided.

| Error | Harm |
|---|---|
| Wrong yes: flagged "will not pay", but would have paid | The home may lose power. Loss of heat, refrigeration, or medical equipment can cause serious harm that reconnection does not undo. |
| Wrong no: not flagged, but does not pay | Brightwell collects later or loses money. The customer's debt may grow, and an offer of help may come late. |

The first error is far more serious, so one accuracy figure cannot support this use.

### Evidence Check

| Claim | Evidence | What It Really Shows | Accepted? |
|---|---|---|---|
| "Accuracy is 94%." | Vendor figure; 6% did not pay in the same test | A rule that says "everyone will pay" scores 100% - 6% = 94%. The model shows no gain in accuracy over that rule. | No |
| The test data is suitable | Gas customers in Florida, 2023 | It differs in service, state, climate, year, and probably billing rules. It says little about electricity customers in Colorado in 2027. | No |
| "Fairness: checked, no issue." | Attached table: wrong flags are 3% overall and 11% on the medical needs list | 11 / 3 = about 3.7 times the overall rate. The evidence contradicts the claim. Missed non-payers by group, group sizes, and other groups were not given. | No |
| "A human approves every case." | Two reviewers, about 1,920 cases a day, 8-hour shifts, score only | 2 x 28,800 seconds / 1,920 = **30 seconds per case**, with no breaks. Reviewers see no reasons or account history. This is nominal. | No |
| Full access is needed | "So that we don't have to keep changing it" | This is convenience, not need. It removes a main limit on what the agent can do. | No |
| Reading email replies is safe | Agent reads replies and updates the case | Outside text reaches an agent that can act. No safeguard against prompt injection is described. | No |
| "ISO 42001 certified" | Statement only; no certificate or scope | If confirmed, it covers the vendor's management system within its scope. It does not show that PayPredict is accurate or fair here. | No, as proof of model safety |
| "NIST AI RMF 2.0 certified" | Statement only | NIST does not certify against the AI RMF. Version 2.0 (SI RMF 2.0) is a draft released on December 9, 2026, with comments open until February 8, 2027. The final version is 1.0. | No |
| Continuous improvement needs no action | Statement only | The model can change without a new test, so the version tested may not be the version in use. | No |
| A vendor ticket is enough if something goes wrong | Statement only | It gives no way to stop the agent, restore power, or put a customer's case right. | No |
| "No Colorado rule applies." | Refers to the 2024 act | That act (SB 24-205) was replaced, not only delayed. SB 26-189 was signed on May 14, 2026. Its main duties start January 1, 2027, ten days before the proposed start. It may apply. | No |
| "Residual risk: Low." | No working safeguard shown | The ratings below reach Critical. | No |

**What the error figures suggest:** If the 3% comes from the same test, total errors are 6%, so about 3% were wrong flags and 3% were missed non-payers. Out of every 100 customers, about 6 would be flagged and about 3 of those flags would be wrong. **About half of all flags would be wrong.** This is an inference; the vendor must confirm it.

**Scale:** If the 1,920 daily cases are all scored customers and the 3% rate holds, that is 1,920 x 3% = about 58 wrong flags a day. If they are only the flagged cases, it could be about half, or 960 a day. The team must say which. On the medical needs list, expect about 11 wrong flags for every 100 customers scored, if the rate holds locally.

### Risks to the Organization

No safeguard for the proposed use is operating today, so residual risk equals inherent risk. Claimed and planned safeguards receive no credit.

| Ref | Risk | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|
| O1 | Wrongful disconnections, especially of medical needs customers, lead to likely regulatory action, claims, and loss of member trust | Critical (High x High) | None. The 30-second review earns no credit. | Critical |
| O2 | Brightwell relies on a model that does no better than a simple rule and was not tested on its customers | High (High x Medium) | None | High |
| O3 | The agent, or someone who misuses it, reads, changes, or exposes customer records through full access | High (Medium x High) | None described | High |
| O4 | Text in a customer email makes the agent change cases wrongly | High (Medium x High) | None described | High |
| O5 | A vendor update changes results with no notice or test | High (High x Medium) | None; change is continuous by design | High |
| O6 | Launch without meeting duties that may apply under SB 26-189 or utility rules, and without a privacy assessment | High (Medium x High) | None | High |
| O7 | Staff cannot stop the agent or return to manual work quickly | Medium (Medium x Medium) | None tested. Staff decide today, but no plan keeps that ability. | Medium |

### Impacts on People and Society

| Ref | Who | Impact | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|
| P1 | Customers on the medical needs list and their households | Power is cut because of a wrong flag. The table already shows an 11% wrong-flag rate. Possible serious or lasting harm to health. | Critical (High x High) | None. No exclusion for this list is described. | Critical |
| P2 | Other customers behind on payment | Loss of an essential service because of a wrong flag; small rate, large volume | Critical (High x High) | None | Critical |
| P3 | Groups not tested, such as older people, people with disabilities, and people with limited English | A worse error rate that nobody has looked for | High (Medium x High) | None | High |
| P4 | Customers who reply by email | A plea, a medical fact, or proof of payment is misread, and disconnection goes ahead | High (Medium x High) | None | High |
| P5 | Any flagged customer | Is not told that AI was used, and has no clear route to human review or correction before losing power | Critical (High x High) | None described | Critical |
| P6 | All customers | Personal and medical-needs data is exposed or used beyond its purpose | High (Medium x High) | None; privacy assessment not started | High |

### Oversight and Control Test

| Question | Answer | Gap |
|---|---|---|
| What can it do with no approval? | In practice: book disconnection visits, send final notices, read replies, and update cases. Full access may let it do much more. | A visit can be cancelled before it happens. A sent notice cannot be recalled, and harm from lost power may not be reversible. |
| Can the reviewer realistically disagree? | No. 30 seconds per case, score only. The overrule rate is not available because the system has not started. | At a recommended 10 minutes per case, two reviewers could handle 57,600 / 600 = 96 cases a day. Handling 1,920 would take 40 reviewers. |
| Who can stop it, and how fast? | Not provided. The only plan is a vendor ticket. | No named person, no stop control, no test. |
| What happens when the model changes? | Nothing. "No action is needed from us." | No notice, version lock, or new test. |
| How does a person challenge a result? | By email reply, which the agent itself reads. | No human review, no pause on disconnection, no correction process. |

### Required Changes

All owners are recommendations. "Yes" means before any use that affects a customer.

| Change | Risk It Reduces | Before Launch? | Owner |
|---|---|---|---|
| Remove the agent's power to book disconnections and send final notices. Staff make and start each decision. | O1, P1, P2 | Yes | Head of Customer Operations |
| Keep medical needs customers out of scoring for disconnection. Send them to trained staff. Enforce this in the system, not in a prompt. | O1, P1 | Yes | Head of Customer Operations |
| Test the exact version on recent Brightwell customers. Compare it with simple rules, and report both errors overall and by group. Someone other than Marrowstone runs or checks the test. | O2, P2, P3 | Yes | Analytics Lead |
| Find the cause of the 11% rate and correct it, or stop using the model. | O1, P1, P3 | Yes | Analytics Lead with Marrowstone |
| Make review real: show reasons and account history, allow enough time, give authority to overrule, and have a second person check a sample without seeing the score. | O1, P1, P2 | Yes | Head of Customer Operations |
| Replace full access with a separate account limited to the fields and actions needed. Set system-enforced limits and log every action. | O3, O4, P6 | Yes | IT Security Lead |
| Send email replies to staff. Email text must not start a case change. | O4, P4 | Yes | IT Security Lead |
| Give notice of AI use, a reason for an adverse decision, correction, and human review. Pause disconnection while a challenge is open. | O6, P5 | Yes | Customer Operations with Counsel |
| Complete the privacy assessment. | O6, P6 | Yes | Privacy Lead |
| Agree vendor terms: notice before changes, a locked version, test data, incident duties, and proof of certificate scope. Test again after each change. | O2, O5 | Yes | Procurement |
| Name a person who can stop the system, practice the stop, and keep the manual process working. | O7, O1 | Yes | Chief Operating Officer |

**Smaller use that could start sooner:** After the privacy assessment, and with a read-only account, run PayPredict beside the current process. Staff decide as they do today and do not see the score, no customer is contacted or affected, and the results are compared with what customers actually did. A later use to consider is offering payment help early, never disconnection.

**Expected residual risk after these changes:** A forecast of Medium, if several safeguards are tested and shown to work. If local tests still show a worse result for a vulnerable group, it stays High or Critical and must not go ahead as a disconnection tool.

### Monitoring and Stop Conditions

These apply to a redesigned system. All values, owners, and intervals are recommendations.

| Measure | Watched By | How Often | Stop or Review When |
|---|---|---|---|
| Medical needs customer sent toward disconnection by the system | Head of Customer Operations | Daily | Stop at 1 case |
| Wrong flags, overall and by group | Analytics Lead | Weekly at first, then monthly | Stop if any group's rate is more than 1.25 times the overall rate, with enough cases to be meaningful |
| Gain over the simple rule, and missed non-payers | Analytics Lead | Monthly | Stop if there is no gain; review if missed non-payers rise by a quarter |
| Review time and overrule rate, with a blind second check of a sample | Customer Operations Manager | Weekly | Stop if median time is under 5 minutes; review if overrules are under 1% |
| Agent actions outside its permitted list, or started by email text | IT Security Lead | Continuous alert | Stop at 1 case |
| Model version | IT Service Owner | Each change, and weekly | Stop if the version is not the tested one |
| Challenges, wrongful disconnections, and AI incidents | Compliance Lead | Weekly | Stop at 1 wrongful disconnection linked to the system; report to the steering committee |

### Framework Coverage

Based on NIST AI RMF 1.0, the final version.

| Function | Covered | Main Gap | ISO/IEC 42001 |
|---|---|---|---|
| Govern | No | No accountable owner or risk tolerance; risk is left to the vendor | Clause 5, A.3, A.10 |
| Map | Partly | The use is described, but harm to customers, limits, and people affected are not assessed | Clauses 6.1.4 and 8.4, A.5, A.9 |
| Measure | Partly | A vendor test exists, but it shows no gain, does not match local customers, and shows an unfair result | Clause 9.1, A.6.2, A.7 |
| Manage | No | No stop control, monitoring, retest, incident process, or redress | Clauses 6.1.3 and 8.3, A.6.2, A.8 |

### Questions for Counsel and Missing Facts

**For counsel**
1. May SB 26-189 apply from January 1, 2027? The deciding facts are whether electricity from this cooperative falls within a covered service (such as essential government services, or financial services through payment terms), and whether the score materially influences the decision.
2. Which Colorado utility rules on disconnection, notice, weather, and medical needs may apply to this cooperative?
3. May discrimination or consumer protection law apply, given the 11% rate? The deciding facts are who is on the medical needs list and how the flag affects them.

**Missing facts**
1. Results on Brightwell customers, with both errors, by group, and with group sizes.
2. Whether the 3% and 11% come from the same test as the 94%, and what each is a percentage of.
3. Whether 1,920 is scored or flagged cases, and how many are on the medical needs list.
4. The model's inputs, and whether any stands in for health, disability, age, or race.
5. The version tested, the version to be used, and the terms on changes and data.
6. Whether approval comes before the notice and the booking, and who can stop the agent.
7. Brightwell's risk appetite, and who may accept risk of this kind.

### Assessment Record Note

> December 14, 2026. Reviewed the project team's assessment of PayPredict (Marrowstone Analytics) for payment scoring and automated disconnection steps. Status: not started; staff decide today. Recommendation: **Reject** the proposed design and the January 11, 2027 start. Highest residual risk: **Critical**, against the team's rating of Low. Reasons: 94% accuracy equals the result of assuming that everyone pays; the test used Florida gas customers from 2023; wrong flags are 11% for medical needs customers against 3% overall; human review is about 30 seconds per case on the score alone; the agent has full access and acts on email content; vendor changes are not tested. ISO/IEC 42001 certification was not evidenced and would not prove model performance; NIST AI RMF certification does not exist. Colorado SB 26-189 may apply from January 1, 2027; counsel to confirm. Privacy assessment not started. Option offered: a trial beside the current process with no effect on customers, after the privacy assessment and with read-only access.

### Recommended Next Action

The project sponsor should withdraw the January 11 approval request and, on December 17, ask the steering committee to keep staff decisions in place and to authorize only the preparation of a no-effect trial, starting with the privacy assessment.
