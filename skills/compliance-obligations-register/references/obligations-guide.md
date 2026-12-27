# Obligations Guide

Use the organization's own method when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Where Duties Hide

| Source | Look For |
|---|---|
| Laws and rules | Filings, certifications, notices, yearly reviews, training, tests |
| Regulators | Orders, exam findings, promises made in a letter |
| Licenses and permits | Renewals, reports of changes in owners or officers |
| Customer contracts | Reports to send each year, notice periods, tests, insurance certificates, audit rights, return of data |
| Vendor contracts | Notice dates before automatic renewal, duties that you must meet |
| Insurance | Conditions to keep cover, notice of a claim or a change, renewal form |
| Standards | Yearly audits, scans, and reviews |
| Your own promises | Privacy notice, website claims, policies |

Records that point to a missing duty: the breach log, the list of signed contracts, audit findings, letters from regulators, and last year's calendar.

## Counting Dates

1. Find the event that starts the clock: discovery, signature, year end, or receipt.
2. Do not count the day of the event. Day 1 is the next day, unless the text says otherwise.
3. Count every day, unless the text says business days.
4. Check February. 60 days after December 31 is March 1 in most years, and February 29 in a leap year such as 2028.
5. A fixed date, such as April 15, is the date. Some rules move a deadline from a weekend to the next working day, and many do not. US federal courts have such a rule for periods that are counted in days, and not for a fixed date. Plan for the last working day before.
6. "Annually" can mean once in a calendar year, or within 12 months of the last time. If the text does not say, use the earlier date.
7. "Every quarter" for scans under PCI DSS means at least once every three months.

```text
Internal date = last working day on or before the due date - time for review and signature - 5 working days in reserve
```

If you do not know the review time, use 10 working days for a filing or a report, and 30 calendar days for a certification that an officer signs. If the work needs facts from others or an outside test, add that time. Working days are those of the office that receives the filing and of your own. Name any holiday close to the date.

## Rating a Gap

| Rating | Meaning |
|---|---|
| Critical | A false statement to a regulator has been made or is about to be made, or a duty is overdue and the record shows that a license or a main contract can be ended because of it |
| High | A duty under law, a license, insurance, a card standard, or a main contract is overdue, missing, or due within 30 days and not on track. Or a signed certification is planned that open findings contradict. |
| Medium | A duty marked done or green without proof, an owner who has left, or a wrong date with time to correct it |
| Low | A wrong label, a duplicate, or a duty that no longer applies |

A main contract is one with a customer that you could not lose without real harm, such as the largest. If a gap fits two lines, use the higher one. For a duty that is not confirmed, write the rating with "if confirmed". A certification that is planned but not signed is High. It becomes Critical if it is due within 30 days.

A register rated Reliable with Exceptions has only Medium and Low gaps.

## Owners

- One named person, and one backup. A team is not an owner.
- The person who does the work does not mark it as Met. Someone else looks at the proof.
- When a person leaves, their duties move on the last day at work. Make this a line in the leaver process.

## Common Recurring Duties

This list helps to find gaps. It does not show that a duty applies. Checked in December 2026. Confirm each one before you rely on it.

| Duty | Who It May Cover | When |
|---|---|---|
| Report of small health data breaches, 45 CFR 164.408(c) | HIPAA covered entities, for breaches of fewer than 500 people | No later than 60 days after the end of the calendar year in which they were discovered. Each person must still be told within 60 days of discovery. |
| Risk analysis, 45 CFR 164.308(a)(1)(ii)(A) | HIPAA covered entities and business associates | The rule gives no fixed period. It must be accurate and thorough, and kept up to date. "Yearly" is a good practice and not the text of the rule. |
| Yearly filing under 23 NYCRR 500.17(b) | Companies covered by New York's financial services cyber rule | By April 15, for the calendar year before. Either a certification of material compliance, or a written acknowledgment of noncompliance that names each section, how far it was missed, and a timeline or proof of repair. Signed by the highest-ranking executive and the CISO. Keep the records for five years. |
| Written report to the board, 16 CFR 314.4(i) | Financial companies under the FTC Safeguards Rule | At least once a year |
| Security tests, 16 CFR 314.4(d)(2) | The same, unless they monitor continuously | Penetration test each year, and a vulnerability assessment at least every six months |
| Outside scans, PCI DSS v4.0.1 requirement 11.3.2 | Those who must meet it for card payments | At least once every three months, by an approved vendor, with a passing result |
| Surveillance audit | ISO 27001 certificate holders | Each year. The first within 12 months of the certificate decision. |
| Yearly statement by a senior official | US defense contractors under CMMC | Each year. Phase 2 has been suspended since July 13, 2026, and this duty has not. |
| Reports to customers | Anyone with such a contract | As written |

Exemptions exist for many of these. For example, small companies are exempt from parts of the New York and FTC rules.

## What Good Looks Like

| Source | What It Says |
|---|---|
| ISO 37301:2021, clause 4.5 | Identify compliance obligations, and keep them up to date and documented. Confirmed in 2026. |
| ISO/IEC 27001:2022, A.5.31 | Identify, document, and update legal, regulatory, and contract requirements |
| US Department of Justice, Evaluation of Corporate Compliance Programs (September 2024) | Prosecutors ask whether a company follows changes in the law, updates its policies, and looks for gaps |
| NIST CSF 2.0 | GV.OC-03 legal, regulatory, and contractual requirements are understood and managed |
| NIST SP 800-53 Rev. 5 | The "-1" policy control in each family asks for policies that fit applicable laws |
| SOC 2 | CC2.3 communication with outside parties, CC3.1 objectives that include compliance |
| COBIT 2019 | MEA03 |

The ISO, SOC 2, COBIT, and PCI DSS lines come from published guides, not the licensed text. The federal and New York lines were read on published copies of the rules. NIST references were checked against NIST's published catalogs.
