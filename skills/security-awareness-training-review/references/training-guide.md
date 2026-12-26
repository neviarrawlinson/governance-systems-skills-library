# Training Guide

Use the organization's own targets and ratings when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Formulas

| Measure | Formula |
|---|---|
| People who should be trained | Active employees + contractors and temporary staff with an account or data access, without duplicates |
| Completion | Finished / people who should be trained |
| On-time completion | Finished by the due date / people who should be trained |
| Click rate | People who clicked / messages delivered |
| Report rate | People who reported / messages delivered |

- Take out people on long leave only if their access is off. Require training when they return.
- Keep people who joined late in the year in the total if their due date has passed. If it has not, show them as "not yet due" and leave them out of the total. People who were never assigned a date take the date set for everyone else, or the period for new staff in the policy.
- If the tool shows only assigned people, the percentage is about assignments and not about the organization.

## Comparing Phishing Tests

Two tests can be compared only if all of these are similar:

- **Difficulty.** The NIST Phish Scale (TN 2276) rates a message by the number of visible clues and by how well the story fits the reader's work. A message about pay or leave is hard to spot. A misspelled prize message is easy.
- **Group.** The same roles, or a random group of similar size.
- **Delivery.** Messages that a filter stopped do not count.
- **Timing.** A warning just before the test lowers the click rate.

One study of about 19,500 employees at a US health system over eight months (published 2025) found that people given training after a click did only about 2% better than others. Click rates ran from under 2% to about 31%, depending on the message. Use phishing tests to learn and to practice reporting. Do not use one click rate as proof that training works.

## Role Topics

| Role | Topics Beyond the General Course |
|---|---|
| Finance, payroll, purchasing | Fake invoices, changes of bank details, calls and video that imitate a real person, call-back checks |
| Administrators | Separate admin accounts, strong MFA, safe remote access, logging |
| Help desk | Proof of identity before a reset, pressure tactics |
| Developers | Secure coding, secrets, third-party code, AI coding tools |
| Executives and directors | Targeted fraud, their own accounts, oversight duties |
| Staff who handle health, card, or other sensitive data | Allowed use, sharing, disposal, incident reporting |
| Users of AI tools | What data may be entered, checking the output |

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | A failure to train is causing harm now, such as two or more losses in the same way |
| High | A legally required group was left out, a high-risk role had no training for a risk that has already caused an incident, or one person alone can still repeat a loss that happened |
| Medium | Late or partial completion, including by administrators, old content, penalties that may stop people from reporting, or a weak measure that leaders rely on |
| Low | Paperwork with no real effect on people or evidence |

## Measures Worth Tracking

- Report rate, and minutes from the first message to the first report
- Share of high-risk roles that finished training for their duties
- Incidents that began with a message or a mistake, and how each was found
- Repeat clickers who improved after support
- Knowledge right after the course, and again about three months later

## Rules and Frameworks

Checked in December 2026. Ask counsel which rules apply.

| Source | What It Asks |
|---|---|
| NIST SP 800-50 Rev. 1 (September 2024) | Guide for a security and privacy learning program. Says that measurement must go beyond compliance. SP 800-16 was withdrawn. |
| NIST CSF 2.0 | PR.AT-01 general training, PR.AT-02 specialized roles |
| NIST SP 800-53 Rev. 5 | AT-2 general training, AT-3 role-based training before access, AT-4 records, AT-6 feedback. AT-2 and AT-3 ask for lessons from incidents. |
| ISO/IEC 27001:2022 | Clauses 7.2 and 7.3, and A.6.3 |
| SOC 2 | CC1.4 and CC2.2 |
| PCI DSS v4.0.1 | 12.6.2 review the program at least every 12 months. 12.6.3 train at hire and at least every 12 months. 12.6.3.1 include phishing and social engineering. 12.6.3.2 include acceptable use. |
| HIPAA Security Rule, 45 CFR 164.308(a)(5) | A program for all workforce members, including management. No fixed interval. |
| HIPAA Privacy Rule, 45 CFR 164.530(b) | Train the workforce for their functions. New members within a reasonable time. When a policy changes materially, also train the people it affects within a reasonable time. Document it. A final rule published November 19, 2026, needs compliance by July 19, 2027, so check whether your policies must change. |
| FTC Safeguards Rule, 16 CFR 314.4(e) | Awareness training for staff, updated for the risks in the risk assessment, and ongoing training for security staff |
| New York, 23 NYCRR 500.14(a)(3) | At least yearly for all personnel. Must include social engineering and reflect the risk assessment. |
| EU, NIS2 Article 20(2) | Members of management bodies must be trained. Regular training for employees is encouraged. National law sets the detail. |
| EU, DORA Article 5(4) | Members of the management body keep their knowledge of ICT risk current, with regular training |
| EU AI Act Article 4 | Amended by Regulation (EU) 2026/1744, in force since July 2026. Providers and deployers take measures to support AI literacy. No set level per person is guaranteed. |

"Workforce" under HIPAA includes contractors, trainees, and volunteers whose work is under the organization's direct control, whether or not it pays them.
