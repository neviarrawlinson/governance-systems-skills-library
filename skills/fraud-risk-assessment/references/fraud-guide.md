# Fraud Guide

Use the organization's own method when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Schemes by Process

| Process | Schemes to Consider | Controls That Usually Help |
|---|---|---|
| Vendor payments | Made-up vendor, inflated or duplicate invoices, invoices split to stay under a limit, changed bank details, kickbacks | Vendor setup apart from payment, a call back to a known number, invoice matched to order and receipt, a second approver who sees the support |
| Purchasing | Bids steered to one vendor, hidden interests | Written reasons for the choice, yearly interest statements, rotation |
| Payroll | People who do not exist, false hours, changed pay rates, redirected pay | New hires created by HR and paid by someone else, a manager confirms the list, a call back for bank changes |
| Expenses and cards | Personal costs, the same cost claimed twice | Receipts, review by someone senior to the claimant |
| Cash, sales, and refunds | Cash not recorded, false refunds or credits | Count by a second person, refund review by exception |
| Goods and equipment | Theft, false write-offs | Counts by someone who does not run the store |
| Financial reporting | Early or false sales, hidden costs, entries made by hand by a senior person | Review of manual entries by someone independent, board questions, audit |
| Grants and benefits | False eligibility, costs charged twice | Checks on source records, matching between funds |
| Outsiders | Fake messages from a boss or vendor, account takeover, altered checks | Call back, payment limits, bank tools that match checks and accounts |
| Data | Customer lists or card details sold | Limits on export, alerts on large exports |

## Rating a Scheme

Judge how large the loss or harm could be, how easily one person could do it, and how long it could go on.

| Rating | Meaning |
|---|---|
| Critical | One person can do it and hide it, and the loss could threaten the organization, its reported results, or its license or funding. Or red flags suggest that a serious one is happening. A default below wins over this line unless red flags point to that scheme. |
| High | One person can do it and hide it, with a large loss. Or a senior person can override the only control. |
| Medium | It needs two people to work together, or it would be found within a few months, or the loss is limited. |
| Low | It would be found quickly, and the loss is small. |

If the organization has no figure for "large", use the lower of 1% of yearly revenue, and twelve times the most that one person can release alone. It is a total per scheme per year. Say that you used it.

Default ratings after controls:

- One role can create a vendor and release a payment to it: High.
- Bank details changed on an email alone: High.
- A senior finance person posts manual entries that nobody else reviews: High.
- Reports of fraud go only to a person who handles money: High.
- No channel for reports without a name: Medium.
- Bank reconciliation done by the person who pays: High. By someone else, but late by more than 45 days: Medium.
- No fraud risk assessment in the last two years: Medium.
- No vacation cover, so that one person's work is never seen by another: Medium.

## Red Flags

A red flag is a reason to check, not proof.

- A vendor's address, phone, or bank account matches an employee's.
- Many payments just under an approval limit, or round amounts.
- A vendor with no website, no contract, no receipt of goods, or invoice numbers in a row.
- One person who never takes time off, refuses help, or insists on dealing with one vendor.
- Missing papers, or copies in place of originals.
- Entries made late at night, or at the end of a period, without support.
- A person who lives far beyond known income. Treat this with care. It proves nothing alone.

## When Something Is Found

1. Write down what was seen, when, and by whom. Change nothing.
2. Tell counsel, or the independent person named in the policy, today. No one else.
3. With counsel, preserve records quietly before anyone involved or their team is told: mail, payment files, vendor forms, access logs, and devices. Use `records-legal-hold-review`.
4. Let counsel decide on interviews, suspension, the bank, the insurer, the auditor, and the police.
5. For a payment sent to a wrong account in the last few days, call the bank at once. Speed decides whether money comes back. This step waits for no one. If the payment went to a vendor or person under suspicion, counsel or the independent person makes the call, on the same day.

Check the crime insurance policy early. Many set a short time to give notice, and end cover for a person once a manager knows of dishonest acts.

## What the Data Shows

The Association of Certified Fraud Examiners studied 2,402 cases in its 2026 report. Tips found 43% of them. The median loss was $104,000, and the median length was 12 months. In 70% of cases the main weakness was a missing control, an overridden control, or a lack of management review. Its members estimate that organizations lose 5% of revenue to fraud each year. That is an opinion about the average, not a figure for any one organization.

## Rules and Frameworks

Checked in December 2026. If the review is more than six months later, confirm dates before you rely on them. Ask counsel which rules apply.

| Source | What It Covers |
|---|---|
| COSO and ACFE, Fraud Risk Management Guide, second edition (March 2023) | Five principles: a program with board support, regular assessments, controls that prevent and detect, a way to report and investigate, and ongoing checks that the program works |
| COSO Internal Control (2013), Principle 8 | Consider the potential for fraud when assessing risk |
| ISO 37003:2025 | Guidance on a fraud control management system |
| US listed companies | Exchange Act Rule 10A-3(b)(3): the audit committee sets up a way to receive complaints about accounting, including from employees without a name. Management must tell the auditors and the audit committee about any fraud, large or small, that involves people with a significant role in financial reporting (SOX section 302). |
| Nacha rules for ACH payments | Since June 19, 2026 (in practice June 22, because of a holiday), every business that sends ACH payments, other than a consumer, needs risk-based steps to find payments that are unauthorized or were made under false pretenses, and must review them at least once a year. Senders of 6 million or more ACH payments in 2023 had to comply from March 20, 2026. Ask your bank what it expects. |
| Credit checks on staff | US Fair Credit Reporting Act: written notice and written permission come first, for current staff too. Some states limit credit checks at work. Different rules can apply to an outside investigation of suspected misconduct, so ask counsel. A check of everyone does not close a control gap. |
| US federal bodies, and those that follow the Green Book | The 2025 Green Book, in effect from fiscal year 2026, Principle 8: fraud, improper payments, and information security risk |
| UK failure to prevent fraud | In force since September 1, 2025, for organizations that meet two of three tests: more than 250 staff, more than £36 million turnover, more than £18 million in assets. Overseas organizations are covered if there is a link to the UK. It is about fraud meant to benefit the organization or its clients, not fraud against it. Reasonable prevention procedures are a defense. |
| SOC 2 | CC3.3 considers the potential for fraud |
| NIST SP 800-53 Rev. 5 | AC-5 separation of duties, AU-6 log review, PM-12 insider threat program |
| Auditors | An outside auditor will ask management about known, suspected, and alleged fraud. A red flag is part of a true answer. Let counsel decide how to say it. |

COSO, SOC 2, and ISO lines come from published summaries. The line about auditors describes common practice and was not checked against an auditing standard. NIST references were checked against NIST's published catalog, and the rest against official pages.
