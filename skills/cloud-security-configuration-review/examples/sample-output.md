# Sample Output: Cloud Security Configuration Review

Yes, the booking site can go live on Monday. Set the cost alert first. It takes minutes and does not need a delay.

### Cloud Review Summary

Environment: Booking site account  
Mode: Plan  
Recommended Decision: Ready with Changes  
Can the Score or Claim Be Used?: Yes  
Primary Reason: Passenger data is private, encrypted, and logged, and the only open issue is Low.

### Act Now

None.

### Score and Claim Check

| Score or Part of the Claim | Result | Facts |
|---|---|---|
| Score as reported | True | 118 / 120 = 98.3% |
| Score without unapproved suppressions | Same | Nothing is suppressed |
| Account coverage | True | 1 / 1 = 100% |

### Decision by Account

| Account | What It Holds | Checked By the Tool? | Decision | Main Reason |
|---|---|---|---|---|
| Booking site | Passenger names, emails, and trips | Yes | Ready with Changes | One Low issue |

### Who Is Responsible

| Task | Provider | You | Owner on Your Side | Gap |
|---|---|---|---|---|
| Public access and network rules | Offers the setting | Sets it | IT lead | None |
| Users and MFA | Offers the setting | Sets it | IT lead | None |
| Reading alerts | None | Yes | IT lead | No stand-in is named |
| Restore | Keeps the backup | Sets the period and tests it | IT lead | None |

### Open to the Internet

| Item | Meant to Be Public? | What It Holds | Open Since | Who Read It? | Action |
|---|---|---|---|---|---|
| Website storage | Yes, approved September 20 | Timetables and photos | Not provided | Not needed. The content is public. | None. Checked. |

### Issues and Actions

| Issue | Rating | Why | Action | Prevents a Repeat? | Owner | Due |
|---|---|---|---|---|---|---|
| No cost alert | Low | A sudden cost can be the first sign of misuse | Set an alert | Yes, if new accounts start with it | Recommended: IT lead | October 8, 2027 |
| No stand-in for alerts | Low | Alerts wait when the IT lead is away | Name a second person | Not applicable | Recommended: IT lead | October 15, 2027 |

### Suppressed Findings

None.

### Rules That May Apply

| Rule or Contract | Why It May Apply | What to Check |
|---|---|---|
| Privacy law where passengers live | Names, emails, and trips are personal data | Whether the privacy notice covers the new site |
| PCI DSS | Card payments are taken, although on the provider's page | Which parts remain yours. Ask the payment provider or your bank. |

### Statement That Can Be Made Today

Not applicable.

### Missing Information

None that would change the decision.

### Cloud Record Note

October 7, 2027. Booking site cloud account reviewed before go-live. 118 of 120 checks passed, nothing suppressed, 1 of 1 accounts covered. Passenger data is not public. Decision: Ready with Changes. Set a cost alert by October 8 and name a stand-in for alerts by October 15.

### Recommended Next Action

The IT lead should set the cost alert tomorrow, and then send the go-live to change review.
