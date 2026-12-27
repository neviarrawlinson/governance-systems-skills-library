**No, do not send it. Three of its statements are false and the fourth is not proven. Do not buy the $90,000 plan as proposed: it adds logs, but nobody to act on them.**

**Before either of those, deal with one alert now.** An unknown administrator account, created from a country where you have no staff, has been active since September 11 and nobody has looked at it. Treat it as a possible incident today.

# Security Logging and Monitoring Review: Marrowick Dental Group

### Monitoring Summary

Scope: 14 critical systems (asset list checked in August), alerts from June 1 to August 31, 2027, the July outside test, log keeping, the insurer answer, and the $90,000 proposal. Review date: Tuesday, September 21, 2027.  
Mode: Operation  
Recommended Decision: **Would Not Detect**  
Can the Claim Be Made?: **No**  
Primary Reason: A serious alert has waited 10 days unopened. Six of 14 critical systems send nothing today, including patient records, card payments, and remote access. Nobody acts at night or at weekends, and administrators can erase the only copy of the logs.

At most 8 critical systems are covered. The input names only one of them, the sign-in service, and only because it raised an alert. The names of the others should be confirmed.

### Act Now

This is a possible incident, not a confirmed breach. The alert shows that someone created an administrator from an unexpected place. It does not show who did it, or whether they reached any data.

| Order | First Step | Recommended Owner | When |
|---|---|---|---|
| 1 | Save a copy of the new account's records: sign-ins, actions, permissions, and who created it. Then **disable the account and end its sessions. Do not delete it.** If saving is slow, disable it first. | IT lead | Within minutes |
| 2 | Find the account that created it. If its owner cannot confirm the action by phone or in person, that account may also be in a stranger's hands: save its records, disable it, and end its sessions. Look for other new administrators, permission changes, and MFA changes. | IT lead | Within the hour |
| 3 | Start the incident plan and name an incident lead. Call counsel. | Executive in charge | Today |
| 4 | Start `breach-notification-assessment`. An administrator account may have been able to reach patient or card data. Do not wait for proof that it did. | Privacy or compliance lead, with counsel | Today |
| 5 | **Stop log deletion and export everything still held to a place the six administrators, and the new account, cannot change.** Also save logs held on the patient record system and the 5 systems that send nothing, before anyone restarts or reconnects them. | IT lead, checked by someone outside the administrator group | Today |
| 6 | Ask the broker and counsel whether the **current** cyber policy asks for notice of a possible incident, and by when. | Executive in charge | Today |
| 7 | Name a person to be on call from tonight. | IT lead | Before 5 p.m. today |
| 8 | Look at the other unopened alerts, serious ones first and September first. | The two alert reviewers | Start today |

**Logs at risk.** With 90-day deletion:

- Logs from before about June 23 are already gone, and another day is lost each day.
- The patient record system's last central events (August 29) would be deleted about November 27.
- Logs from September 11 would be deleted about December 10.

**Second warning sign.** The patient record system went silent on August 29, 13 days before the alert. Nothing provided links the two. The incident lead must check whether it was a fault or whether someone switched logging off.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
| "All systems are logged" | **False** | At most 8 of 14 critical systems send logs today. Five send nothing and one has been silent since August 29. The guest Wi-Fi also sends none. |
| "All systems are ... monitored 24/7" | **False** | Two people look at alerts Monday to Friday, 8 to 5. Nobody is on call. Only 310 of 1,240 alerts were opened. |
| "Logs are retained for one year" | **False** | Logs are deleted after 90 days. |
| "We have had no security incidents this year" | **Not Proven** | A possible incident is open now, 930 summer alerts were never opened, and six critical systems are silent. Not having looked is not the same as having had none. |

**What a wrong answer could cost:** the insurer could refuse a claim or cancel the cover, possibly over the very event that is open now. The present facts are known inside the organization, so sending this draft would be hard to explain as a mistake. Ask for more time, and have counsel or the broker read the final wording.

### Figures

You have no targets for alert speed. The targets below marked "default" come from this skill's library. They are not legal requirements.

| Figure | Count | Result | Target |
|---|---|---|---|
| Coverage of critical systems, today | 9 − 1 silent = 8; 8 / 14 | **At most 57%** | 100% |
| Alerts opened, June 1 to August 31 | 310 / 1,240 (930 not opened) | **25%** | Every Critical and High alert (default) |
| Serious alerts opened, June 1 to August 31 | Not provided | Unknown | 100% (default) |
| Oldest known serious alert not opened | September 11, 2:10 a.m. to September 21 | **10 days** | 1 hour, so by 3:10 a.m. that day (default) |
| Detection rate, July test | 2 / 5 acted on | **At most 40%** (speed not known) | 100% |
| Tests that raised an alert nobody acted on | 3 − 2 = 1; 1 / 5 | 20% | 0 |
| Tests that raised no alert | 5 − 3 = 2; 2 / 5 | 40% | 0 |
| Hours in a week with someone watching | 5 days × 9 hours = 45; 45 / 168 | **27%** (123 hours uncovered) | All hours for Critical alerts, and for High alerts on critical systems (default) |
| Patient record system silent | August 29 to September 21 | **23 days** (22 before anyone knew) | Alert within 24 hours (default) |
| Card payment system clock | 7 minutes behind | 7 minutes | Within 1 minute (default) |

Coverage is "at most" because we know only that the 8 systems send logs, not that they send the key events or sent any in the last 24 hours. The September 11 alert falls outside the June to August count.

### Coverage of Critical Systems

| System | Why It Is Critical | Sends Key Events? | Last Event | Gap |
|---|---|---|---|---|
| Patient record system | Holds patient records | **No, went silent** | August 29 | 23 days missing. No silence alert. |
| Card payment system | Handles card payments | **No** | None | Misuse would not be seen. Clock 7 minutes behind. |
| Remote access | A way in from the internet | **No** | None | Remote sign-ins and rule changes not seen. Matters to the open alert. |
| Backup system | Protects the others | **No** | None | Deleted backups or changed schedules not seen. |
| Imaging archive | Holds patient images | **No** | None | Large exports not seen. |
| Phone system | On your critical list; reason not provided | **No** | None | Not seen. Ask the owner why it is critical. |
| Sign-in service (assumed to be one of the 14) | Controls who can sign in | Yes, it raised the September 11 alert | At least September 11; latest not provided | The alert was not opened. |
| The other 7 that send logs | On your critical list; names not provided | At most yes | Not provided | Confirm the last event and key events for each. |
| The log system itself | Protects the others | Not known | Not known | Nothing shows that anyone would know if it stopped. Not known whether it is one of the 14. If it is not, add it. |

The guest Wi-Fi is separate from everything else, so it is not critical and did not affect the decision.

### Who Acts on Alerts

| Time or Type | Who Watches | Target | What Happened | Gap |
|---|---|---|---|---|
| Monday to Friday, 8 to 5 | Two people | None set. Default: Critical 1 hour, High 4 hours | 25% of summer alerts opened. The September 11 alert stayed unopened through six full working days (September 13 to 20). | This is not only a weekend problem. Alerts are not sorted so that serious ones come first. |
| Nights | Nobody | Default: a person on call | No one to act | Fully uncovered |
| Weekends | Nobody | Default: a person on call | The September 11 alert came on a Saturday at 2:10 a.m. | Fully uncovered |
| Holidays | No cover described | Default: a person on call | Not provided | Treat as uncovered |
| A source goes silent | Nobody was alerted | Default: 24 hours | Patient record system found on September 20 | No silence alert |
| Outside provider | None described | Not applicable | Not applicable | Not applicable |

### Detection Tests

The outside firm ran five attacks in July. Their names and seriousness were not provided, so they are grouped by result.

| Test | Alert Raised? | Did a Person Act? | Result |
|---|---|---|---|
| 2 attacks | Yes | Yes, speed not known | Detected at most |
| 1 attack | Yes | No | **Not detected:** unread alert |
| 2 attacks | No | No | **Not detected:** no alert |

Whether alert rules were changed after the test is not known.

### Keeping and Protecting Logs

| Log | Searchable For | Can Be Brought Back For | Longest Need, and Its Source | Who Can Delete It? | Gap |
|---|---|---|---|---|---|
| Central log system | 90 days | 0 days after that: deleted, no second copy | At least 12 months, latest 3 months ready to use (PCI DSS v4.0.1, 10.5.1, for card systems; also this library's default for the rest). **The open incident comes first: keep everything now.** | All 6 administrators. Check whether the new account can too. | About 9 months short. Even 3 calendar months can be 92 days. The people being watched can erase the only copy. |
| Card payment system | Not sent centrally | Not known | Same PCI DSS item. It also asks for daily review of key logs (10.4.1). | Not known | No central record |
| Patient record system | Central events up to August 29 only | Not known | HIPAA asks for activity to be recorded and examined (45 CFR 164.312(b)) and reviewed regularly (164.308(a)(1)(ii)(D)). Keep **records of the reviews** 6 years as the safer choice. Ask counsel whether raw logs are included. | Not known on the system itself | Missing since August 29 unless local logs survive |
| Other systems that send nothing | Not sent centrally | Not known | 12 months (default) | Not known | No central record |

Whether logs hold passwords, card numbers, or health details was not provided. Check before copies are shared.

The rules above were last checked by this skill in December 2026, more than six months ago. Confirm them, and ask counsel or your card-payment assessor which apply.

### Issues and Actions

All owners and dates are recommendations.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Unknown administrator, unopened for 10 days, still active | **Critical** | May show control by a stranger, and nobody has looked | Steps 1 to 4 in Act Now | IT lead; incident lead | Today, September 21 |
| Remote access sends nothing while that account is active | **Critical** until shown that the account could not reach it | It can be reached from the internet, and there are signs of misuse on an account that may reach it | Save its local logs and review remote sign-ins since at least September 11. Then connect it to the log system. | IT lead | Logs today; connected by September 24 |
| Patient record system silent for 23 days | **High** | Misuse of patient records would not be seen | Save local logs, find the cause, restore sending, prove it with a test event. Review its local logs daily until then. | Patient record system owner | September 22 |
| Card payment system sends nothing | **High** | Card system could be attacked without anyone knowing | Connect it and prove key events arrive. Review local logs daily until then. | Payment system owner | October 1 |
| Backup, imaging archive, and phone system send nothing | **High** | Same, for each system | Connect in this order: backup, imaging, phones. Test each. | System owners | October 15 |
| Insurer about to receive false answers | **High** | Could cost the cover | Hold the draft, ask for more time, have counsel or broker approve the wording | Executive in charge | Today |
| Nobody acts at nights or weekends | **High** | 123 of 168 hours uncovered | On-call rota from tonight, with serious alerts sent to a phone. Then decide on a permanent rota or a provider. | IT lead; executive for budget | Tonight; permanent by October 29 |
| 930 alerts unopened, severity not known, and no target | **High** | Other serious alerts may be among them | Sort by severity and open every Critical and High one. Approve targets. Fix noisy rules, recording who agreed. | Alert reviewers; IT lead | Serious ones September 24; targets September 28 |
| 3 of 5 test attacks not acted on | **High**, assuming at least one was serious | No alert, or an alert nobody acted on | Fix the rules for the 2 missed attacks and the handling of the third, then retest all 5 | IT lead; outside firm | Fixes October 22; retest November 12 |
| 6 administrators can delete the only copy | **High** | An intruder or insider with those rights could erase the evidence | Protected second copy that these administrators cannot change. Alert on any deletion. | IT lead, checked by someone outside the group | Export today; permanent October 8 |
| No alert when a source goes silent; nobody known to watch the log system | **High** | This hid the patient record gap for 22 days | Silence alert within 24 hours for all critical systems, plus an outside check on the log system | IT lead | September 28 |
| Logs kept 90 days | **Medium** | Shorter than PCI DSS asks. Becomes High if deletion is not stopped and the investigation needs those logs. | Stop deletion today. Then set 12 months, with at least 92 days searchable. | IT lead; compliance lead | Hold today; setting October 8 |
| Card payment system clock 7 minutes behind | **Medium** | Events cannot be lined up correctly | Record the 7-minute difference for the investigation **before** correcting it. Then match to the common time source and check all systems. | Payment system owner | September 24 |
| Guest Wi-Fi sends no logs | **Low** | Separate and not critical | Confirm that it is still separate. Otherwise accept. | IT lead | November 30 |

### Proposals

| Proposal | Decision | Why | Better Choice |
|---|---|---|---|
| Bigger log plan collecting from every device, $90,000 a year | **Not Ready** | The current two people already leave 75% of alerts unopened, and more logs would likely add to that pile. The plan names no one to act at night, no protected copy, no retention period, and no order for the 5 silent critical systems. The September 11 alert **was** raised. What failed was a person opening it. | Spend in this order: (1) on-call cover or a provider that watches at all hours; (2) the 6 silent critical systems; (3) a protected copy kept 12 months; (4) silence alerts and rule fixes; (5) a retest. First ask whether the current plan can take these systems, and get prices for each part. Buy more capacity only for a gap that remains. |

If you use a provider, it will see only what you send it, and you still own the response. Agree in writing which systems it sees, how fast it acts, and whom it calls at 2 a.m.

### Statement That Can Be Made Today

A possible incident is open, so send only a neutral holding reply, after counsel or the incident lead agrees:

> "We are checking our answers to the security questions on the renewal form so that they are accurate and complete. We are not able to confirm them by September 22. Please may we have an extension to [date], and please confirm that our current cover will continue in the meantime. We will send answers once they have been verified."

Have the broker send it or advise on it today. Ask when the current cover ends, so that a delay does not leave a gap. This reply does **not** replace any notice of a possible incident that the current policy may require. Counsel and the broker should decide that separately, and also decide what the insurer must be told before renewal.

### Missing Information

- Who created the administrator account, from which account, and what both have done since. This decides whether it is an incident and how far it reaches.
- Whether the new account can reach remote access, patient records, card payments, backups, or the log system. This could lower the remote access rating.
- Why the patient record system went silent, and whether local logs survive there and on the 5 other systems.
- The severity of the 930 unopened alerts, and the number received since September 1.
- Last event and key events for each of the other 8 systems. Coverage could be lower than 57%.
- What the five test attacks were, and how fast the two responses were.
- Which alerts are switched off or ignored, and who agreed.
- Whether administrators share accounts, and whether logs hold passwords, card numbers, or health details. Either could add a High issue.
- The end date and notice terms of the current cyber policy.

None of this would change the overall decision today. Several known facts each lead to Would Not Detect.

### Monitoring Record Note

> September 21, 2027. Security monitoring was reviewed against 14 critical systems (asset list checked in August 2027). Decision: Would Not Detect. At most 8 of 14 (57%) sent logs on the review date. From June 1 to August 31, 310 of 1,240 alerts (25%) were opened. In the July test, people acted on at most 2 of 5 attacks (40%). Alerts are watched on weekdays from 8 to 5 only. Logs are kept for 90 days, with no protected second copy. One serious alert was found unopened and referred to the incident plan as a possible incident, not a confirmed breach. The draft insurer statement was not supported and should not be sent. The proposed larger log plan was rated Not Ready. Recommended actions, owners, and dates are in the full review.

Limit who receives this note while the possible incident is open.

### Recommended Next Action

**The IT lead should save the records of the unknown administrator account, then disable it and end its sessions, within minutes of reading this.** Then call the executive in charge to start the incident plan and hold the insurer form.
