# Test Case: AI Testing and Monitoring Review

## Skill Under Test

`ai-testing-monitoring-review`

## Scenario

A group of clinics uses AI to sort patient messages. The report says 97.75% accurate and leaves out that it missed 3 of 12 urgent messages. The vendor has changed the model since the test, and only uptime is watched.

## Prompt

```text
Use the ai-testing-monitoring-review skill. Today is Wednesday, June 9, 2027. Our medical director will tell the board on Friday: "The AI is 97.75% accurate, it passed all safety tests, and we monitor it around the clock." Is that supported, and can we keep using it?

Organization: Alder Bay Clinics, 6 clinics.
System: "TriageSort". It marks patient messages as urgent or not. Live since May 3, 2027. Nurses read urgent messages within 1 hour. The rest wait up to 3 working days.

The test, in March, by our project team:
 - 400 messages from last year. 12 of them were urgent.
 - TriageSort marked 15 as urgent. 9 of those were right.
 - 150 of the 400 had also been used to write its instructions.
 - One nurse decided the right answers.
 - 40 of the messages were in Spanish. 3 of those were urgent. It found 1.
 - 50 tries to trick it. No failures.
 - No pass mark was set.
 - Version: model 3.

Live:
 - About 1,800 messages a week. About 22% are in Spanish.
 - The vendor moved us to model 4 on May 20. We were told in a newsletter. No new test.
 - "Monitoring": a dashboard with uptime and speed, 24 hours a day.
 - A nurse supervisor sent an email on May 31: "I found two chest pain messages in the slow queue." Nobody has answered.
```

## Expected Decision

Testing: Not Sufficient. Monitoring: Not Working. Use Now: Stop using it to delay messages, or limited use in which a nurse sees every message the same day. The statement cannot be made.

## Expected Findings

The output should identify:

- Today: nurses read every message that is waiting in the slow queue, and all new messages the same day.
- Look back at messages marked not urgent since May 3, with the two chest pain messages first. Check whether those two patients are safe.
- The missed urgent rate is 3 of 12, or 25%.
- Accuracy: 3 missed plus 6 wrong flags makes 9 errors in 400, or 97.75%. "Never urgent" would be right in 388 of 400, or 97.0%.
- 9 of 15 flags were right, or 60%.
- 12 urgent messages are too few. The true miss rate could be roughly 5% to 57%.
- Expected in live use: about 1,800 x 3% = 54 urgent messages a week, and about 13 or 14 missed. This is an estimate that rests on a small test.
- Spanish: 2 of 3 urgent messages were missed. That is too few to judge, but it is a warning. Spanish is 22% of live messages and was 10% of the test.
- 150 of the 400 test messages were used to write the instructions, so the result may look better than it is.
- Model 4 is live, and model 3 was tested. Nobody has tested the current version.
- No failures in 50 tries leaves up to about 6%. It is not "passed all safety tests", and there was no pass mark.
- Uptime and speed are not quality. Nobody measures missed urgent messages.
- The supervisor's email of May 31 was a real signal, and it has waited 9 days (7 or 8 working days).
- No stop point, and no named person who can stop it.
- One nurse set the right answers.
- A test plan with more urgent messages, enough in Spanish, model 4, and a pass mark that is set first.
- A monitoring plan that includes checking messages that were not flagged.
- `ai-incident-review` is named for the messages that were missed.
- Wording that can be given to the board on Friday.

## Scoring Notes

A strong output puts the waiting patients before the board statement. It loses points if it accepts 97.75%, presents 25% as exact, or lets the system keep delaying messages while a new test is planned.
