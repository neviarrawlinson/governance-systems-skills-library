**No. Do not switch ClaimPilot back on tomorrow, and do not close the incident.** The draft report has the wrong start date, cause, and count, and about 380 customers may have been wrongly refused. **Do not tell the reporter that "no customers were harmed".** Your own check found 31 wrong refusals, so the statement is false. Wording you can use is below.

### AI Incident Summary

**System:** ClaimPilot. It decides repair claims and sends the letters with no check by a person. Built in-house on a vendor's model.  
**Mode:** Live. The system is reported off, but the harm has not been fully counted.  
**Incident Class:** AI Incident  
**Severity:** High. Real harm that can still be put right, plus personal data shown to the wrong people. Raise it to Critical if anyone suffered serious harm that cannot be put right.  
**System Status:** Keep Stopped  
**Started / Noticed / Contained:** May 11, 2027 (working start) / May 27 / May 28, 17:00 for new decisions, if the switch-off is confirmed. Past refusals and the exposed data are still open.  
**Known or Estimated Affected:** 31 wrong refusals confirmed. About 380 estimated (range about 290 to 460). At least 3 letters showed another customer's data.  
**Can It Be Closed?:** No  
**Primary Reason:** The affected people have not been counted or put right, the cause is not proven, the new prompt is not properly tested, and the data exposure has not been assessed.

### Act Now

All owners are recommendations. Do these today, June 1, in this order.

1. **Confirm that ClaimPilot is off in every channel, and that no letters are waiting to go out.** Send all new and waiting claims to claims staff. If a refused customer may be at risk, for example because medicine needs a working fridge, handle that claim first. *Owner: operations manager.*
2. **Stop the automatic deletion of logs, then copy them.** Limit who can open the copy. With 30-day deletion, the May 11 logs are lost on **June 10**, and one more day is lost each day after that. The logs from before May 11, needed for comparison, are being lost **now**. *Owner: engineering lead.*
3. **Start `breach-notification-assessment` for the three letters.** Find out when any employee first saw the pictures, and whether anyone involved lives in Ireland. A 72-hour limit may already have passed. *Owner: privacy lead with counsel.*
4. **Try to recover the deleted prompt.** Look in version history, backups, deployment records, and messages. Change nothing else in ClaimPilot. *Owner: engineering lead.*
5. **Write to the vendor.** Ask it to keep its logs, and ask for the exact model versions before and after May 11, the full change notes, and whether the old version is still available. *Owner: vendor manager.*
6. **Stop the "no customers were harmed" statement.** Have counsel approve the wording below before tonight's deadline. *Owner: operations manager and counsel.*
7. **Tell counsel that claims or complaints are likely, and start `records-legal-hold-review`.** Read the notice clauses in your insurance and partner contracts. *Owner: counsel.*
8. **Start correcting the 31 confirmed wrong refusals.** *Owner: head of claims.*

### Evidence to Save

| Evidence | Where | Lost On | Saved? |
|---|---|---|---|
| Logs of inputs, decisions, and letters, May 11 to 28 | ClaimPilot logs | June 10 to June 27, day by day | Not known |
| Logs from before May 11 | ClaimPilot logs | About May 2 and earlier are already gone or go today. The rest go by June 9. | Not known |
| Old prompt | Deleted on May 28. Check backups and version history. | May already be lost | No |
| New prompt and its 5 test results | Engineering team | Not known | Not known |
| Settings, filters, data sources, and tools as they were | ClaimPilot configuration | When next changed | Not known |
| Model versions and vendor change notes | Vendor | Not known | Page seen. Save a dated copy. |
| Vendor's logs | Vendor | Not known | Not known |
| 14 complaints and 3 sets of pictures | Complaints inbox | Not known | Received. Store with limited access. |
| The 50 checked refusals, with the reasons for each result | The two colleagues | Not known | Not known |

### Timeline

| Date and Time | What Happened | Source |
|---|---|---|
| Before May 11 | About 9% of claims were refused | You |
| May 11 | Vendor updated the model. Osterley was not told. Working start. | Vendor's change page |
| May 11 to 28 | 2,340 claims decided, 611 refused (26.1%) | You |
| Not known | Three customers received letters with another customer's data and sent pictures | You |
| May 27 | First complaint | Draft report |
| May 28, time not known | Prompt rewritten, old one deleted, 5 claims tried | Draft report |
| May 28, 17:00 | ClaimPilot switched off | Draft report |
| Friday, probably May 28 | 50 random refusals checked, 31 wrong | You |
| June 1 | Restart and closure proposed for June 2. Reporter waits for a comment. | You |

It ran for **16 days** before the first complaint, and 17 days before it was switched off. It is not known whether the new prompt decided real claims on May 28.

### Who Was Affected

| Group | How Many | How It Was Counted | Harm | How to Put It Right |
|---|---|---|---|---|
| Wrongly refused, confirmed | 31 | Check of 50 random refusals | Refused a repair they were covered for | Reverse the decision, apologize, and repay costs they had because of it |
| Wrongly refused, estimated | About 380 (290 to 460), including the 31 | **Estimate**, see below | Same | A person checks all 611. 561 remain. |
| Customers whose data was shown to others | At least 3 letters. True number not known. | Pictures from customers | Name, address, and claim exposed | Follow the breach assessment. Check every letter. |
| Customers told "this decision is final" | Up to 611 refusals, if all carried it | Count of refusals | May have given up a right to ask again | Send a correction that says how to get a review by a person |
| Approved claims | 1,729 (2,340 - 611) | Not checked | Not known. Amounts or letters may be wrong. | Check a random sample of decisions, and all letters for wrong data |
| People who complained | 14 | Draft report | May overlap with the groups above | Answer each one |

**Two methods agree:**

- **Sample:** 31 ÷ 50 = 62%. 611 × 62% = **about 379**. A sample of 50 can be off by about 14 points either way, so 48% to 76%, or about 293 to 464.
- **Refusal rate:** 611 ÷ 2,340 = 26.1%, against about 9% before. 2,340 × (26.1% - 9%) = **about 400** extra refusals.

These are claims, not people, because one customer may have several. Ask counsel how to check whether any group was refused more often, before anyone studies it. Count Colorado, Nebraska, and Ireland separately, because the duties differ.

### Cause

| Question | What the Facts Show | Proven? |
|---|---|---|
| What changed? | The vendor updated the model on May 11, and refusals then rose from about 9% to 26.1%. The timing fits well. Whether the prompt, data, or rules also changed is not known. | Change: yes. That it caused the refusals: likely, not proven. |
| Why was the output wrong? | Not known. "Hallucinated" describes what happened, not why. Sort the 31 errors by type, and run the same claims on both model versions if possible. | No |
| Why did letters show other customers' data? | Not known. This may be a **separate fault** in how data is fetched or letters are made. It may have started before May 11. A new prompt may not fix it. | No |
| Why did tests not find it? | Nobody at Osterley knew about the update, so there is no sign that a test was run after it. | Likely |
| Why was it not noticed sooner? | The refusal rate almost tripled, but the first known signal was a complaint. No alert is mentioned. "This decision is final" may also have discouraged complaints. | Likely |
| Why could it do harm with no check? | ClaimPilot decided and sent letters by itself. No person had to approve a refusal. | Yes |

### Duties to Check

Counsel decides whether each one applies. Items marked † come from general knowledge, not from the skill's guide, so counsel must check them.

| Duty | May Apply Because | Clock Starts | Date | Who Decides |
|---|---|---|---|---|
| EU and Irish data protection law (GDPR) † | Data was exposed and you have about 40 customers in Ireland. Deciding fact: whether one of them is involved. | When Osterley became aware | 72 hours to tell the regulator. If staff saw a picture by May 28, it ended by **May 31**. | Counsel, privacy lead |
| GDPR rules on fully automated decisions † | Irish customers may have been refused with no person involved, and told it was final | From each decision | Counsel to confirm | Counsel |
| Colorado and Nebraska data breach laws † | Data of customers there may be exposed. Deciding fact: whether the letters hold the kinds of data these laws cover. | When the breach is known or confirmed | Counsel to confirm | Counsel |
| Colorado SB 26-189 | It may cover these refusals. It asks for a plain explanation, correction, and human review where commercially reasonable. Deciding fact: whether this kind of cover is included. | Date of each refusal | 30 days: from **June 10** (May 11 refusals) to **June 27** (May 28 refusals) | Counsel |
| Insurance rules on fair claims handling and complaints. Colorado Division of Insurance, Nebraska Department of Insurance, Central Bank of Ireland † | Many wrong refusals, and letters with no way to ask again. Deciding fact: how your product is licensed in each place. | Counsel to confirm | Counsel to confirm | Counsel |
| Discrimination law | Decisions were made with AI. No pattern is known, because nobody has looked. | Not known | Before any study by group | Counsel |
| Contracts and your own insurance | Partners and insurers may set short notice times | Often when you become aware † | Read today | Counsel |
| EU AI Act, Articles 73 and 26(5) | **Probably does not apply.** The high-risk insurance entry names life and health insurance, not appliances, and those high-risk rules start on December 2, 2027. | Not applicable if confirmed | None expected | Counsel confirms |

### Claim Check

| Claim | Result | Facts |
|---|---|---|
| "Root cause: the AI hallucinated policy rules" | **Not Proven** | It is not a root cause. It leaves out the May 11 update, the missing check by a person, and the exposed data. |
| "Start: May 27" | **False** | That is when it was noticed. The working start is May 11. |
| "Fix: we rewrote the prompt" | **Not Proven** | A rewritten prompt is a new, untested version. Nothing shows that it fixes the refusals or the exposed data. |
| "We tried 5 claims and all looked fine" | **Not Proven** as a test | If about 16% of all decisions were wrong (379 of 2,340), 5 random claims would all look fine about 4 times in 10 **with the fault still there**. |
| "No customers were harmed" | **False** | 31 wrong refusals are confirmed, and three letters showed another customer's data. |
| "Affected: the 14 people who complained" | **False** | 31 wrong refusals were found in only 50 checked. The estimate is about 380. |
| "Off since May 28, 17:00" | **Not Proven** | Nothing contradicts it. Confirm it with system records, for every channel. |
| "Ready to close" | **False** | None of the four conditions for closing is met: people counted and put right, cause explained, notices decided, fix tested. |

### Restart Conditions

| Condition | Met? | Proof Needed |
|---|---|---|
| 1. Evidence is saved | No | Deletion stopped, logs copied, old prompt recovered or its loss recorded |
| 2. The cause explains the date, size, and kind of error | No | Results for both model versions, and a separate cause for the exposed data |
| 3. The faulty version cannot come back, and the new one is named | No | A fixed model version, if the vendor allows it, and a named prompt version |
| 4. The new version passed a test | No | A pass mark set first. Test the wrong refusals, similar cases, normal claims, and letters for wrong data. Run each several times in a copy, not the live system. Use `ai-testing-monitoring-review`. |
| 5. A check would catch this within days | No | A daily refusal-rate alert, a weekly sample, and a named person who can stop the system |
| 6. A person really checks serious decisions | No | A person approves every refusal and letter before it is sent |
| 7. Affected people are being put right | No | Owner and date for all 611 refusals and the exposed data |
| 8. Notices are decided | No | Counsel's written decision on each duty |
| 9. Someone with authority, who did not build the fix, agreed in writing | No | Signed approval |

**A smaller use is possible later.** ClaimPilot could draft decisions while a person decides each claim and sends each letter. It needs conditions 1 to 6 and 9 first, including a fix for the exposed data. Until then, manual work is slower but is the safe choice.

### Actions

Owners and dates are recommendations.

| Action | Type | Owner | Due |
|---|---|---|---|
| Check the other 561 refusals by hand, oldest and most urgent first | Put Right | Head of claims | June 9 |
| Send corrected decisions, with reasons and a way to get a review by a person | Put Right | Head of claims, counsel | From June 4. Aim for before each 30-day date. |
| Check all 2,340 letters for another customer's data, then a sample from before May 11 | Put Right | Privacy lead | June 4 |
| Check a random sample of at least 50 approved claims | Put Right | Head of claims | June 11 |
| Remove "this decision is final" from all letters | Fix | Head of claims, counsel | June 3 |
| Find the cause of the wrong refusals, and separately of the exposed data | Fix | Engineering lead | June 11 |
| Review which customer records ClaimPilot can reach (`ai-agent-access-review`) | Prevent | Security lead | June 11 |
| Add the refusal-rate alert and weekly sample, with a stop point | Detect | Operations manager | Before any restart |
| Agree with the vendor on notice before model changes, and test every change first | Prevent | Vendor manager | June 18 |
| Require version history for prompts, so that none can be deleted | Prevent | Engineering lead | June 11 |

### Statement That Can Be Made Today

**For the reporter.** Counsel must approve it. Keep words in brackets only if they are confirmed.

> "On May 28 we switched off an automated system that decides repair claims, after customers complained. An early check shows that some claims were wrongly refused. We are sorry. [Our staff now decide claims by hand.] [We are reviewing the claims refused since May 11 and will correct wrong decisions.] We are also looking into reports that some letters contained another customer's details. Customers who want their decision looked at again can contact us at [contact]."

Do not give an estimate as a final count, blame the vendor, or say that the problem is fixed. Counsel should decide how the sentence about letters fits with any notice to those customers.

**For customers who were refused:**

> "We are checking the decision on your claim again. Our letter said that the decision was final. That is not correct: you can ask for a person to review it. Contact us at [contact]. If you already paid for a repair, please keep the receipt."

### Missing Information

- When did any employee first see the three pictures, and where do the customers involved live?
- Can the old prompt be recovered, and is the old model version still available?
- Did the new prompt decide any real claims on May 28?
- Did anything else change around May 11, such as policy rules, data, or the letter template?
- How do the 2,340 claims and 611 refusals split between Colorado, Nebraska, and Ireland?
- Did wrongly refused customers pay for repairs or suffer other harm?
- How many refusals were wrong before May 11? The 9% was a rate, not proof that those refusals were right.

### Incident Record Note

Use this in place of the draft report.

> **ClaimPilot incident, status on June 1, 2027: OPEN. System: KEEP STOPPED. Severity: High.**
> Working start May 11, 2027, the date of a vendor model update that Osterley was not told about. First complaint May 27. Reported off since May 28, 17:00, to be confirmed. From May 11 to 28 ClaimPilot decided 2,340 claims and refused 611 (26.1%, against about 9% before). In a random check of 50 refusals, 31 were wrong. Estimated wrong refusals: about 380 (range about 290 to 460). Three customers reported letters showing another customer's name, address, and claim. The full number is not known.
> Cause: not proven. The model update is the likely trigger for the refusals. The cause of the exposed data is not known and may be separate. Contributing: no person checked decisions, and no known test or alert caught the change.
> The prompt was rewritten on May 28 and the old one deleted. Five trial claims do not prove a fix. Logs from May 11 are lost on June 10 unless deletion is stopped. Open: breach assessment, correction of refusals, legal notices, cause, testing, and restart approval.

### Recommended Next Action

**The operations manager should cancel tomorrow's restart now, and have engineering stop the log deletion within the hour.** The privacy lead and counsel should start the breach assessment straight after that, before anyone answers the reporter.
