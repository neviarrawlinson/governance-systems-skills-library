# Retention Rules

Checked in December 2026. This list is short on purpose. It covers a few common US and EU rules. State law, contracts, and sector rules often set longer periods. Counsel must confirm each period.

## How to Read a Rule

1. **Who** does it bind? A rule for auditors does not bind the company that they audit.
2. **What** records does it cover? Few rules cover a whole system.
3. **Minimum or maximum?** "At least three years" does not require deletion at three years. It also gives no reason to keep records for ten.
4. **When does the clock start?** Creation, last use, last effective date, or the end of a relationship can differ by years.
5. **What stops it?** A legal hold suspends destruction, whatever the schedule says.

If a minimum and a maximum both apply, keep the data for the minimum and then delete it. If the minimum is longer than the maximum, ask counsel.

## Common Minimums

| Records | Period | Source |
|---|---|---|
| HIPAA policies, procedures, and required documentation | 6 years from creation or from the last effective date, whichever is later | 45 CFR 164.316(b)(2)(i) and 164.530(j). This is not a period for medical records. State law usually sets those. |
| Payroll records | At least 3 years from the last entry | 29 CFR 516.5 (FLSA) |
| Wage rate tables | At least 2 years from their last effective date | 29 CFR 516.6(a)(2) |
| Job evaluations, and other records that explain a pay difference between sexes | At least 2 years | 29 CFR 1620.32(c) |
| Personnel and hiring records, private employers | 1 year from the record or the action. For someone dismissed, 1 year from the dismissal. | 29 CFR 1602.14 |
| Personnel records related to a discrimination charge | Until final disposition of the charge or the lawsuit, including appeals | 29 CFR 1602.14 |
| Workpapers and related records of the auditor of a public company | 7 years after the audit or review ends. Binds the audit firm. | 17 CFR 210.2-06 |

## Common Limits

| Records | Limit | Source |
|---|---|---|
| Card security code, full track data, and PIN data | Not stored after authorization, even if encrypted. The limited exception is for card issuers. | PCI DSS v4.0.1, Requirement 3.3 |
| Other stored card data | Only for a stated legal, regulatory, or business need. Check at least every three months that expired data is gone. | PCI DSS v4.0.1, Requirement 3.2.1 |
| Customer information at a financial institution under FTC rules | Dispose of it no later than 2 years after it was last used to provide a product or service, with exceptions for business need, law, and data that cannot reasonably be targeted | 16 CFR 314.4(c)(6) |
| Personal data under GDPR | No longer than the purpose needs. No fixed number. | Article 5(1)(e). Article 17 covers erasure requests, with exceptions such as legal duties and claims. |
| Personal information under the CCPA | Reasonably necessary and proportionate to the purpose. The notice at collection must state the period, or how it is decided. | Cal. Code Regs., title 11, sections 7002 and 7012 |

## Legal Holds

- The duty to preserve starts when a lawsuit or an investigation is reasonably expected, not only when it is filed.
- Federal Rule of Civil Procedure 37(e) allows a court to act when electronic information is lost because a party did not take reasonable steps to keep it. The most severe measures require intent to deprive the other side of it.
- A hold covers automatic deletion, backups that are the only copy, chat, and data at vendors.
- A hold ends only when counsel releases it in writing.

## Writing a Schedule Entry

State the record type, the level, the owner, the systems, the period, the source, the start event, the method, and the last review date. Avoid "as needed", "indefinitely", and "per legal requirements".
