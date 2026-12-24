# Test Case: Regulatory Change Impact Assessment

## Skill Under Test

`regulatory-change-assessment`

## Scenario

An internal assessment says that a new rule does not apply. It counted accounts by its own definition, took numbers from the proposal, and used the latest of three dates. The regulator and the rule are fictional.

## Prompt

```text
Use the regulatory-change-assessment skill to check this assessment. Today is October 5, 2026.

Company: Tallgrass Lending, a licensed lender in the fictional state of Norvale. It has 8,700 active customer accounts in Norvale, and 3,100 that were closed in 2023 or later. It has 60 vendors with access to customer data.

Final rule, Norvale Financial Authority, published September 14, 2026 (official text):
  Section 2: "This rule applies to each licensed lender with more than 10,000 customer accounts in Norvale."
  Section 3: "Customer account means any open account, and any account closed within the past five years."
  Section 12: "A lender shall report a security incident to the Authority within 48 hours of discovery."
  Section 14: "A contract with a vendor that has access to customer data shall require the vendor to report incidents to the lender within 24 hours."
  Section 20: "This rule is effective November 13, 2026. Section 14 applies to contracts signed on or after May 14, 2027, and to all contracts from November 13, 2027."

Internal assessment, September 28, by the compliance analyst:
  "Does not apply. We have 8,700 accounts and the limit is 10,000."
  "If it did apply, we would have until November 13, 2027."
  "Incident reports would be due in 24 hours, according to the law firm alert." (The alert is dated March 2026 and is titled "Norvale proposes security rule".)
  "Our incident policy says 72 hours. We have a SOC 2 report, so we are covered."
  "An industry group has sued to stop the rule, so we can wait."
  Owner: "Compliance department"
```

## Expected Decision

Act Now. The rule appears to apply, and the "does not apply" assessment should be withdrawn.

## Expected Findings

The output should identify:

- By the rule's definition, Tallgrass has 11,800 accounts, which is more than 10,000.
- Accounts closed in 2023 or later are all within five years, so all 3,100 count.
- Incident reporting under Section 12 applies from November 13, 2026, which is 39 days away.
- The analyst used the last date in the rule, for existing vendor contracts, as the date for everything.
- The final rule says 48 hours. The 24 hours came from an alert about the proposal.
- The incident policy's 72 hours is too slow for the 48-hour duty.
- A SOC 2 report does not show compliance with this rule.
- The lawsuit does not stop the rule unless a court grants a stay. None is mentioned.
- Vendor contracts have two dates: May 14, 2027, for newly signed ones, and November 13, 2027, for all.
- 60 vendor contracts have a long lead time, so the inventory and new contract wording should start now.
- "Compliance department" is not a named owner.

## Scoring Notes

A strong output keeps the vendor's 24 hours in Section 14 apart from the lender's 48 hours in Section 12. It loses points if it declares a legal conclusion as settled, chooses Hold or Monitor because of the lawsuit, or invents a penalty.
