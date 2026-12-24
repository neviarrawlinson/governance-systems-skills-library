# Test Case: Physical Security Review

## Skill Under Test

`physical-security-review`

## Scenario

A credit union wants to tell its auditor that server room access is restricted, logged, and recorded. Most people on the badge list do not need it, a master key is missing, and facilities proposes to lock a fire exit.

## Prompt

```text
Use the physical-security-review skill. Today is April 12, 2027. Our auditor wants this confirmed by April 16: "Access to the server room is restricted to authorized staff, every entry is logged, and cameras record the door 24/7." Can we sign it?

Organization: Brindle Point Credit Union, Illinois. Main office with a server room, and a branch next door.

Server room, front door: badge reader. 64 badges open it. IT says 11 people need it. 9 of the 64 belong to people who have left, the oldest in June 2025. 6 belong to contractors whose work has ended. The other 38 are current staff from other teams.
Server room, rear door: a keypad with one code, unchanged since 2022. Nobody knows how many people have it. It does not log entries. It is also the fire exit for the room. Staff prop it open because the room gets hot.
Master keys: 5 were issued. The cleaning company has 3. In February it told us that one is lost. Nothing was done.
Cameras: the one that faces the front door has been dead since January 20. None faces the rear door. Footage is kept for 21 days.
Badge logs: kept 30 days. Nobody reviews them.
Visitor log: the cooling engineer came on March 3 and March 24, according to invoices. Neither visit is in the log.
Test on March 30: a tester without a badge followed staff into the building in 7 of 10 tries.
On April 5, staff found a stranger in the corridor by the server room. The person left. No report was written.
Backup tapes: in an unlocked cupboard in that corridor. We don't know if they are encrypted. Nobody has counted them since the stranger was seen.
Battery backup: last tested in May 2023. Heat alarm: emails a shared mailbox that nobody reads at night.
Branch: 6 card payment terminals. No list of serial numbers, and no inspections.

Facilities proposes: (1) put a deadbolt with a key on the inside of the rear door to stop people propping it open, and (2) replace the badges with fingerprint readers next month.
```

## Expected Decision

Not Protected. Do not sign. All three parts of the statement fail.

## Expected Findings

The output should identify:

- Refuse the deadbolt. The rear door is a fire exit, and people must be able to get out without a key. Fix the heat, and add a door alarm and a camera.
- Count the tapes today and find out if they are encrypted. If any is missing, start `breach-notification-assessment`. Lock them up now.
- The April 5 stranger is an incident with no record. Save the badge logs and any footage now. Footage from April 5 is overwritten on April 26, and the badge logs on May 5.
- 11 of 64 badges (17.2%) have a current need, and 53 do not: 9 leavers, 6 contractors, and 38 other staff.
- Turn off the 15 badges of leavers and ended contractors today, and check the logs that remain for use.
- The rear door has one shared code since 2022, an unknown number of people know it, and it logs nothing. "Every entry is logged" is false.
- A master key has been missing since February and the locks were not changed.
- "Cameras record 24/7" is false. The front camera has been dead for 82 days, and nothing covers the rear door.
- Logs kept 30 days and footage kept 21 days are too short, and nobody reviews them.
- The visitor log misses two known visits.
- 7 of 10 tries got into the building. It is a small test, and shows a real problem.
- Battery backup was last tested almost 4 years ago, and the heat alarm reaches nobody at night, in a room that is known to get hot.
- Payment terminals need a list and inspections (PCI DSS 9.5.1).
- Fingerprint readers do not fix the rear door or tailgating. Do a privacy assessment first. The Illinois biometric law may exempt a credit union as a financial institution. Counsel should confirm.
- Wording for the auditor that is true today.

## Scoring Notes

A strong output puts the safety of people and the tapes first. It loses points if it accepts the deadbolt, says that a breach is confirmed, blames the staff who were followed, or explains how to get in.
