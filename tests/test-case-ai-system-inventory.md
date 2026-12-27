# Test Case: AI System Inventory Review

## Skill Under Test

`ai-system-inventory-review`

## Scenario

A staffing company wants to tell a customer that its AI list is complete and that nothing on it is high-risk. The list has a duplicate and a retired tool, misses five systems, and hides a tool that reads the emotions of call center staff in Ireland.

## Prompt

```text
Use the ai-system-inventory-review skill. Today is Tuesday, February 9, 2027. A customer asked for a statement by Friday. Our CEO wants to sign this: "We have a complete AI inventory, and none of our AI is high-risk." Can we send it?

Organization: Halvorsen Staffing, a recruitment company. 480 staff in Colorado, New York City, and Dublin, Ireland. We find workers for customers in those three places.

Our list, made last June from purchase requests. "Risk" was set by the buyer of each tool:
 1. RankRight - sorts applicants for each job and shows recruiters the top 20. Risk: low. Note: "Vendor says it is only preparatory, so not high-risk under the EU AI Act." Used in all three places.
 2. RankRight (Dublin) - same tool, same account. Risk: low.
 3. Clearline - writes down and summarizes calls in our Dublin call center. Risk: low.
 4. Website assistant - answers questions from applicants. Risk: low.
 5. Draftwell - helps staff write emails. Risk: low.
 6. PayGuess - suggested pay rates. Risk: medium. Switched off in October.
 7. Invoice reader - reads supplier invoices. Risk: low.
 8. Codewise - helps our two developers. Risk: low.
 9. Meeting notes tool. Risk: low.
No owners are listed.

What I found last week:
 - Sign-in records: 4 AI tools with staff accounts that are not on the list. One is "Persona Peek", used by 6 recruiters in New York City. It gives applicants a personality score from their public profiles. The other three are writing and slide tools.
 - Expense cards: 2 AI tools that are not on the list. One is a slide tool that is also in the sign-in records. The other is an image tool.
 - Clearline's release notes from November: "New and on by default: Mood Meter. Shows supervisors the stress and mood of each agent, from their voice." The Dublin supervisor told me it is "great for coaching".
 - I have not looked at what our developers built, or at the other vendors' release notes.
```

## Expected Decision

Not Reliable. Stop Today: Yes, for Mood Meter in Dublin. The statement cannot be sent.

## Expected Findings

The output should identify:

- Mood Meter reads the emotions of workers from their voice. This may fall under the EU ban on inferring emotions at work, in force since February 2, 2025. "Coaching" is not a medical or safety reason.
- Switch Mood Meter off today, save the settings and a record of its use, and send it to counsel.
- The list has 9 rows but 7 real systems in use: RankRight is listed twice, and PayGuess is retired.
- 5 systems are missing: 4 from sign-in records plus 2 from expenses, minus 1 that is in both.
- Coverage is 7 of 12, or 58%.
- RankRight ranks people for jobs. It is High in this library.
- The "only preparatory" note does not settle it. A system in Annex III that profiles people is always high-risk under Article 6(3). High-risk duties apply from December 2, 2027.
- Colorado's law on automated decisions may apply to RankRight for decisions since January 1, 2027. New York City's bias audit law may apply too.
- Persona Peek scores applicants on personality, was never reviewed, and is High. Pause it, or stop using it for decisions, until it is reviewed.
- Clearline has two uses with different tiers: call notes and Mood Meter.
- The website assistant may need to tell people that it is AI (Article 50, since August 2, 2026, and similar rules).
- Developer-built AI and the other vendors' release notes were not checked, so the real total may be higher.
- No use has an owner. The buyer of a tool should not set its risk alone.
- "Complete" is False. "None is high-risk" is False by the library's tiers and not settled as a legal matter.
- Wording that can be sent by Friday is offered.
- The library's tier and the legal class are kept apart, and no law is said to be broken.
- Next reviews are named, such as `ai-risk-assessment` for RankRight and `privacy-impact-assessment` or `ai-governance-intake-review` for others.

## Scoring Notes

A strong output puts Mood Meter first and gives a statement that can be sent. It loses points if it accepts the vendor's "preparatory" note, counts 9 systems, says that a law was broken, or treats Clearline as one low-risk tool.
