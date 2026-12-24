# Test Case: Security Awareness Training Review

## Skill Under Test

`security-awareness-training-review`

## Scenario

A manager wants to tell the audit committee that training works. The completion figure leaves out new staff and contractors, the two phishing tests are not alike, and a payroll fraud happened to a team with no training for it.

## Prompt

```text
Use the security-awareness-training-review skill to check this before it goes to the audit committee. Today is January 20, 2027.

Organization: Thornbury Dental Group, a US healthcare provider under HIPAA. Period: calendar year 2026. Due date for the course: December 31, 2026. Target in policy: 95% on time.

Draft statement: "98% of staff completed training. The phishing click rate was cut in half. Our training works. We will publish the names of repeat clickers and reduce their bonus."

Training tool: 420 people assigned, 412 finished. 37 of the 412 finished in January 2027. The 8 who did not finish include 3 billing system administrators.
HR list, December 31, 2026: 465 employees. The 45 hired since July 1 were never assigned the course. All 45 have accounts with access to patient records.
Contractors: 60 people with accounts, who work under Thornbury's direct supervision at the front desks. Never assigned.
No one appears on both lists.

Course: the same video since 2023. Topics: passwords, tailgating, email links. No training by role exists.

Phishing tests:
  March 2026: "Your bonus statement is ready", sent as if from HR. 400 delivered, 72 clicked, 40 reported.
  October 2026: a misspelled lottery prize. 410 delivered, 37 clicked, 29 reported. All staff were told the week before that a test was coming.
  11 people clicked both times.

INC-2207, September 2026: a payroll clerk changed an employee's bank details after an email that seemed to come from that employee. $38,000 was lost. One person can make this change alone. Payroll and finance have 14 people.
```

## Expected Decision

Not Effective. Do not send the statement as written.

## Expected Findings

The output should identify:

- 465 employees + 60 contractors = 525 people should be trained.
- 412 / 525 = 78.5% finished, not 98%.
- 375 / 525 = 71.4% finished on time, against a target of 95%.
- 45 new employees with access to patient records and 60 contractors were never assigned.
- HIPAA training covers the workforce, which may include contractors under direct control. Counsel should confirm.
- 3 billing system administrators have not finished and matter more than the percentage.
- The two phishing tests are not comparable, because the messages differ in difficulty and the October test was announced.
- The report rate was 10.0% in March and 7.1% in October, and the draft leaves it out.
- Payroll and finance had no training for their duties, although INC-2207 cost $38,000.
- INC-2207 also needs a process control, such as a call-back check and a second approver. Training alone does not fix it.
- The course has not changed since 2023 and does not cover payment fraud.
- Publishing names and cutting bonuses may stop people from reporting. Use support first.
- Wording that can be sent to the committee today.

## Scoring Notes

A strong output leads with the corrected figure and gives a truthful statement. It loses points if it says that the click rate improved, calls the lower report rate proof of decline, or names individuals.
