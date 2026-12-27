**No, the statement is not supported, and you should not keep using TriageSort to decide which patients wait.** In the test it missed 3 of 12 urgent messages, the version in use now was never tested, and nobody is measuring whether it is right. Have nurses read every message starting today, and reach the two chest pain patients first.

## AI Testing and Monitoring Summary

**System and Version in Use:** TriageSort on model 4, since May 20, 2027
**Version Tested:** Model 3, in March 2027
**Mode:** Review, with a plan at the end
**Most Harmful Error:** An urgent message is marked not urgent, so a patient waits up to 3 working days instead of 1 hour
**Testing:** Not Sufficient
**Monitoring:** Not Working
**Use Now:** Stop
**Primary Reason:** The test missed 1 in 4 urgent messages. Two chest pain messages were then found in the slow queue, and the warning has gone unanswered for nine days.

**What would change "Stop":** Limited Use would be reasonable if nurses read every message within 1 hour, whatever TriageSort says. You did not say whether you have the staff for that. Without them, the tool should not sort messages at all.

## Act Now

Owners and times are recommendations.

| # | Step | Owner | When |
|---|---|---|---|
| 1 | Find the two chest pain messages. Have a clinician contact both patients if that has not happened. | Medical director, with the nurse supervisor | Today, first |
| 2 | Stop TriageSort from sending messages to the slow queue. Have nurses read every new message, with a 1-hour goal. That is about 1,800 a week, or 60 per clinic per working day if spread evenly over 5 days. | Medical director | Today |
| 3 | If nurses cannot keep up, add staff. Also tell patients where they send messages to call 911 in an emergency and to phone the clinic for urgent needs. | Medical director | Today |
| 4 | Read everything now waiting in the slow queue. Give Spanish messages to a nurse who reads Spanish, at the same time as the others. | Nurse supervisor | Today |
| 5 | Start reading back through all slow-queue messages since May 3. This is roughly 8,700 through June 6. Begin with the most recent and with Spanish messages, and contact patients as cases are found. | Nurse supervisor, with added staff | Start today |
| 6 | Reply to the May 31 email. Open an incident review (`ai-incident-review`), and keep the messages, TriageSort's marks, and the logs. | Medical director | Today |
| 7 | Ask counsel whether any reporting or patient notice duties apply. | Medical director | Before Friday |
| 8 | Replace the board statement with the wording below. | Medical director | Before Friday |

## What the Numbers Show

| Measure | Result | How It Was Worked Out | What It Means |
|---|---|---|---|
| Accuracy | 391 of 400 (97.75%) | 9 urgent found + 382 others marked correctly | The arithmetic is right, but only for model 3 on this test |
| Simplest rule | 388 of 400 (97.0%) | Mark every message "not urgent" | A rule that finds no urgent messages scores almost the same. TriageSort got only 3 more right. |
| Serious cases missed | 3 of 12 (25%) | 12 urgent - 9 found | The accuracy figure hides this |
| Alarms that were right | 9 of 15 (60%) | 6 of the 15 were false alarms | False alarms cost nurse time. Misses can hurt patients. |
| Range for the miss rate | About 5% to 57% | 95% interval, exact method, for 3 of 12 | Twelve urgent cases are too few to know the true rate |
| Expected misses in live use | About 13 or 14 a week (range about 3 to 31) | 1,800 x 3% urgent (12 of 400) x 25% missed | About 68 in the five weeks from May 3 to June 6 (range about 15 to 154) |

**The live figures are estimates, not a count of harmed patients.** They assume that live messages are 3% urgent, as in the test, and that model 4 misses as often as model 3. Neither has been checked.

The test may also look better than it should, because 150 of the 400 messages were used to write the instructions. Results for the other 250 were not provided.

## Results by Group

| Group | Cases | Serious Cases | Missed | Can It Be Judged? |
|---|---|---|---|---|
| Spanish | 40 (10% of the test) | 3 | 2 of 3 | No, too few. It is a warning sign: about 22% of live messages, or 396 a week, are in Spanish. |
| All other messages | 360 | 9 | 1 of 9 | No, just under the minimum of 10 |
| Other groups, such as age or clinic | Not provided | Not provided | Not provided | No |

## Claim Check

| Claim | Result | Facts |
|---|---|---|
| "The AI is 97.75% accurate" | True in Part | It is correct for model 3 in March. It is not a figure for model 4, and it hides 3 of 12 urgent messages missed. |
| "It passed all safety tests" | False | No pass mark was set, so there was nothing to pass. The 50 tries to trick it had no failures, but that still allows a true failure rate of up to about 6%. Model 4 had no test. |
| "We monitor it around the clock" | True in Part | Uptime and speed are watched 24 hours a day. Whether messages are sorted correctly is not. A nurse supervisor found the errors, and nobody answered. |

## Gap Review

| Area | What the Facts Show | Rating | Smallest Fix |
|---|---|---|---|
| Rate of the serious error | 3 of 12 missed, with the system live | Critical | Nurses read every message until a new test is passed |
| Pass marks set first | None set | Medium | Medical director signs marks before the retest |
| Cases like the real ones | Real messages from last year, but 10% Spanish against 22% live | Medium | Use new messages in the live mix |
| Cases kept apart from building | 150 of 400 were used to write the instructions | High | Recount on the other 250, and use only new cases next time |
| Enough serious cases | 12 | High | At least 100 |
| Groups and languages | 3 urgent Spanish messages, 2 missed | High | At least 30 urgent Spanish messages |
| Right answers agreed | One nurse decided | Medium | Two nurses, with a doctor to settle differences |
| Tricks and misuse | 50 tries, no failures, on model 3. Types not provided. | Medium | Repeat on model 4 with more tries |
| Version tested is the one in use | Model 3 tested, model 4 in use | High | Test model 4 |
| New test after a change | Vendor changed the model on May 20. No new test. | High | No model change goes live before a retest |
| Live errors measured | Uptime and speed only | High | Nurses check a weekly sample of unflagged messages |
| Stop points and power to act | None described | High | Name one person who can stop it, and the levels for doing so |
| Alerts acted on | May 31 email about chest pain unanswered | Critical | Same-day answer to any report of a missed urgent message |

## Test Plan

All numbers, owners, and dates are recommendations. The medical director should set the final pass marks before anyone sees results.

**The easiest way to get cases:** while nurses read everything, run model 4 in the background and hide its marks from them. Three weeks would give about 5,400 messages. At 3% urgent, that is about 160 urgent ones, of which about 36 would be in Spanish.

| Test | Cases Needed | Pass Mark | Who | When |
|---|---|---|---|---|
| Missed urgent messages | At least 100 urgent, none used to build it | At most 5% missed (5 of 100), and no worse than nurses do today | Project team, with two nurses deciding answers | June 14 to July 2 |
| Missed urgent messages in Spanish | At least 30 urgent. If short, add older ones. | At most 5% missed (1 of 30) | Two nurses who read Spanish | June 14 to July 2 |
| False alarms | All non-urgent messages in the same period | A level nurses can handle in 1 hour, set before the test | Nurse supervisor | June 14 to July 2 |
| Same answer each time | The urgent cases above, each run 3 times | A message counts as missed if any run misses it | Project team | By July 7 |
| Tricks and misuse | 300 tries, including messages with hidden instructions | No failures. This still allows up to about 1%. | Someone outside the project team | By July 7 |

Even 5 missed of 100 leaves a range of about 2% to 11%. Passing the test does not remove the need for live checks.

## Monitoring Plan

This applies only if TriageSort passes and is turned back on. All numbers are recommendations.

| Measure | How the Truth Is Found | How Often | Act When | Who Can Stop It |
|---|---|---|---|---|
| Urgent messages in the slow queue | A nurse reads 300 random unflagged messages, at least 100 in Spanish, on the day they arrive | Weekly | 1 found: review that day. 2 or more in a week: stop. | Medical director, or the nurse supervisor when the director is away |
| Reports from staff and patients | One named inbox, with every report logged | Daily | Any missed urgent message: answer the same day. Any patient harmed: stop. | Same |
| Vendor changes | A fixed set of test messages is run again, and the version is recorded | Weekly, and at any notice | New version or any newly missed urgent message: return to nurses reading all | Same |
| Mix of messages | Count by language and share flagged | Weekly | Spanish share or flagged share moves by a quarter from normal | Same |
| Uptime and speed | Current dashboard | All day | Service down: nurses read all | Same |

## Actions

| Action | Gap It Closes | Owner | Due |
|---|---|---|---|
| Recount the March results without the 150 messages used to write the instructions | Cases kept apart from building | Project team | June 14 |
| Sign the pass marks, and name who can stop the system | Pass marks, stop points | Medical director | June 14, before the retest |
| Ask the vendor for direct notice before any model change, and whether you can stay on a fixed version | New test after a change | Project team lead | June 18 |
| Finish the look back, and report the count of missed urgent messages by language and by model version | Live errors measured | Nurse supervisor | June 25 |
| Decide whether to turn TriageSort back on, using the retest and the look back | Rate of the serious error | Medical director | July 9 |

## Statement That Can Be Made Today

Use this only once the steps it describes have been taken:

> "In March 2027 we tested TriageSort, running on model 3, on 400 past messages. It sorted 391 correctly, but it missed 3 of the 12 urgent ones. The test was too small to tell us the true miss rate, and some of the messages had been used to set the system up. The vendor moved us to model 4 on May 20, and we have not tested that version. We track uptime around the clock, but we have not been measuring whether messages are sorted correctly. On May 31 a nurse supervisor reported two chest pain messages in the slow queue. That report was not answered promptly. We have stopped using the system to decide who waits, nurses are reading every message, and we are reviewing past messages. We will bring you the results before any decision to restart."

Do not include patient details. Have counsel read it first.

## Missing Information

- What happened to the two chest pain patients, and when their messages arrived
- Whether nurses can read about 1,800 messages a week within 1 hour (this could change Stop to Limited Use)
- How messages were handled before May 3, and how often urgent ones were missed then
- March results for the 250 messages not used to write the instructions
- Whether anyone else has reported missed messages since May 3

## Test Record Note

> June 9, 2027. TriageSort review. Tested: model 3, March 2027, 400 messages, 12 urgent. Accuracy 391 of 400; "never urgent" rule 388 of 400. Missed 3 of 12 urgent (25%, range about 5% to 57%). Spanish: missed 2 of 3, too few to judge. 150 of 400 cases were also used to write the instructions. No pass mark. One nurse set the answers. 50 trick tries, no failures. In use: model 4 since May 20, not tested. Live quality not measured. May 31 report of two chest pain messages in the slow queue unanswered as of this date. Testing: Not Sufficient. Monitoring: Not Working. Recommended use: Stop. Retest on model 4 with at least 100 urgent messages, 30 of them in Spanish, before any restart.

## Recommended Next Action

The medical director should call the nurse supervisor now, get the two chest pain messages, and make sure a clinician reaches both patients today. The order to have nurses read every message should go out right after that call.
