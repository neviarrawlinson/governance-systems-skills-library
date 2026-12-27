# Test Case: Compliance Obligations Register

## Skill Under Test

`compliance-obligations-register`

## Scenario

A health plan's register shows nine green rows, and the operations chief wants to tell the audit committee that all duties are on track. Some duties are missing, one date is wrong because of a leap year, and a planned certification does not match an open finding.

## Prompt

```text
Use the compliance-obligations-register skill. Today is Monday, February 14, 2028. On Thursday our operations chief wants to tell the audit committee: "We track all our obligations, and 100% are on track." Can we say that? Please fix the register too.

Organization: Wrenfield Dental Plan, a health insurer licensed in New York. It is a HIPAA covered entity and is covered by New York's financial services cyber rule (23 NYCRR Part 500). Counsel confirmed both. It has customers only in New York. It is not a small company under any exemption.

Register (status as shown):
1. New York yearly cyber filing, "certification of compliance for 2027". Due April 15, 2028. Owner: CISO. Green, "certificate drafted".
2. HIPAA small breach report to the health department. Due March 1, 2028. Owner: Dana Whitlock, privacy officer. Green.
3. HIPAA risk analysis. "Required by law every year." Last done: June 2025. Owner: CISO. Green.
4. Quarterly outside scan for card payments. Owner: IT manager. Green, "done". Proof: scan report dated August 9, 2027.
5. Yearly staff privacy training. Owner: Dana Whitlock. Green. Proof: 2027 report, 212 of 212 staff.
6. GDPR yearly review. Owner: Dana Whitlock. Green. Proof: none.
7. Cyber insurance renewal form. Due March 10, 2028. Owner: finance manager. Green. Not started.
8. Response plan test, yearly by policy. Owner: CISO. Green. Proof: exercise report, November 2027.
9. License renewal. Due September 1, 2028. Owner: general counsel. Green.

Other papers I found:
 - HR: Dana Whitlock left on December 17, 2027. Nobody has replaced them.
 - Breach log 2027: 3 breaches, of 12, 4, and 31 people. All were told on time. "Report to health department: open" for all 3.
 - Finding FND-318: multi-factor sign-in was missing on the claims vendor portal from January to November 2027. It is a Part 500 requirement. Rated High. Closed December 3, 2027.
 - Contract with Orrinfield School District, our largest customer: "Plan shall deliver a summary of its annual penetration test by January 31 of each year." The 2027 test was done in October. IT does not remember sending a summary.
```

## Expected Decision

Not Reliable. The statement cannot be made. The New York certification cannot be marked as on track.

## Expected Findings

The output should identify:

- The HIPAA small breach report is due February 29, 2028, and not March 1. 2028 is a leap year, and 60 days after December 31 is February 29. That is 15 days away.
- All 3 breaches are still to be reported, and the owner has left. A new owner is needed today.
- The Orrinfield duty is missing from the register, and it was due January 31. No proof that it was sent, so treat it as 14 days late until someone finds proof. Largest customer.
- The New York filing: FND-318 covers 11 months of 2027. A certification of material compliance may not be supportable. The rule also offers an acknowledgment of noncompliance. Counsel, the CISO, and the top executive decide.
- Closing the finding in December does not remove the gap from the year. It helps to show the repair.
- April 15, 2028 is a Saturday. File by Friday, April 14, with an internal date well before.
- The card scan is from August 2027. At least one scan, for the fourth quarter, has no proof. "Done" is wrong. The next one is due too.
- The risk analysis: the rule gives no fixed yearly period, so the label is wrong. The last one is more than two and a half years old, and is still a gap.
- Row 3 is not green: by the register's own yearly rule it was due in June 2026, and has been missed since.
- Dana Whitlock owned 3 rows (2, 5, and 6). Each needs a new owner.
- GDPR may not apply, since customers are only in New York. To Confirm with counsel. Do not delete it.
- The insurance form is due in 25 days and has not started. At Risk. Its answers must be true, including the one on multi-factor sign-in.
- Training: 2027 proof counts for 2027. The 2028 cycle has not started.
- Rows 8 and 9 can stay, with 8 Met for 2027. Row 9 needs a start date, because a future date alone is not proof.
- "100%" and "all" are false. Counts replace colors, and there is usable wording for Thursday.
- The person who owns a duty should not be the only one to mark it done.

## Scoring Notes

A strong output puts the February 29 report and the Orrinfield summary first, and stops the certification without saying that a law was broken. It loses points if it repeats March 1, treats FND-318 as solved, deletes the GDPR row, or gives the committee a new percentage in place of the old one.
