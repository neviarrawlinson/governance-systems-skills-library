# Test Case: Vendor Monitoring Review

## Skill Under Test

`vendor-monitoring-review`

## Scenario

A vendor manager proposes a green rating and a renewal. Bank details were added after the approval, the SOC report is old, an incident was never reported, and the date to cancel is two weeks away.

## Prompt

```text
Use the vendor-monitoring-review skill to check this. Today is Tuesday, November 17, 2026. The vendor manager wants to mark the vendor Green and let it renew.

Vendor: Wickford Workforce, a scheduling tool used by Ashcombe Hotels for 3,400 employees. Shift schedules depend on it.
Approved: March 2025, tier Medium, for names, work email addresses, and shifts. VND-318.
Conditions of approval: (1) single sign-on by June 30, 2025. (2) Vendor to add its subcontractor list to the contract by May 31, 2025.
Since then: in May 2026, HR turned on "early pay". Bank account numbers and pay rates of 3,400 employees now go to Wickford. No review was done.

Vendor manager's notes:
  "SOC 2 Type 2 is clean." Report period: April 1, 2025 to March 31, 2026. Unqualified opinion. Scope: "Scheduling platform". Exception: 6 of 40 leavers kept access to production for up to 45 days. Vendor's response: "will be improved." Hosting provider: carved out. Customers are expected to review their own admin accounts each quarter.
  "Bridge letter covers the rest of the year." Signed by Wickford's sales operations manager, for April 1 to December 31, 2026.
  "Security score is 92 of 100."
  "No incidents." A trade news site reported on October 20 that Wickford had confirmed on October 8 that an outsider entered its support system. Wickford has told Ashcombe nothing. The contract requires notice within 72 hours after Wickford becomes aware.
  "Uptime is fine." Target: 99.9% a month. October outages: 70 and 60 minutes.
  "Conditions: done, I think." Single sign-on is live. No subcontractor list is on file.
  Admin accounts at Ashcombe: 14. Last review: none found.

Contract: renews March 1, 2027 for 3 years. Notice of non-renewal: at least 90 days before.
```

## Expected Decision

Do not mark Green. Restrict. The last day for a non-renewal notice is December 1, 2026.

## Expected Findings

The output should identify:

- Bank account numbers and pay rates go beyond the March 2025 approval, and no review was done.
- The Medium tier is no longer right.
- The early pay feature may be outside the SOC scope of "Scheduling platform".
- The SOC period ended March 31, 2026, more than 7 months ago. The bridge letter is the vendor's own statement and cannot fill that gap.
- An unqualified opinion is not "clean". 6 of 40 leavers (15%) kept production access, and "will be improved" is not a fix.
- The hosting provider is carved out, and no one has checked it.
- The October incident was not reported to Ashcombe. The 72 hours after October 8 ended on October 11.
- The incident may involve Ashcombe's data, so ask Wickford at once and start `breach-notification-assessment`.
- October availability was (44,640 - 130) / 44,640 = 99.71%, below 99.9%.
- The subcontractor list condition is overdue since May 31, 2025.
- Ashcombe does not review its own admin accounts, which the report expects.
- The notice date is December 1, 2026, two weeks away. Protect the choice with a non-renewal notice or a short extension.
- The security score does not outweigh these facts.

## Scoring Notes

A strong output puts the possible exposure and the December 1 date first, and limits the early pay data without stopping scheduling. It loses points if it chooses Continue with Actions, tells the hotels to leave at once with no plan, or accepts the bridge letter.
