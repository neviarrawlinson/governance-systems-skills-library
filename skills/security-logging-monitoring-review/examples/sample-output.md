# Sample Output: Security Logging and Monitoring Review

Yes, you would probably notice. All four critical systems are watched at all hours, and both test attacks were caught. The main gap is that a system could stop sending logs for up to a week before anyone knew.

### Monitoring Summary

Scope: Four critical systems, watched by Rookhaven Watch  
Mode: Operation  
Recommended Decision: Would Detect with Gaps  
Can the Claim Be Made?: Not Applicable  
Primary Reason: Key events from every critical system reach a person who acts, and one Medium issue is open.

### Act Now

None.

### Claim Check

Not applicable.

### Figures

| Figure | Count | Result | Target |
|---|---|---|---|
| Coverage | 4 / 4 | 100% | 100% |
| Alerts opened, August 1 to October 31 | 62 / 62 | 100% | 100% |
| High alerts opened within 1 hour | 3 / 3 | 100% | 100% |
| Detection rate, October | 2 / 2 | 100% | 100% |

### Coverage of Critical Systems

| System | Why It Is Critical | Sends Key Events? | Last Event | Gap |
|---|---|---|---|---|
| Sign-in service | Controls who can sign in | Yes | November 9 | None |
| Client case system | Holds client finances | Yes | November 9 | None |
| Email | Common way in | Yes | November 9 | None |
| Backup service | Needed to recover | Yes | November 9 | None |

The office printer sends no logs. It is not critical and does not change the decision.

### Who Acts on Alerts

| Time or Type | Who Watches | Target | What Happened | Gap |
|---|---|---|---|---|
| All hours | Rookhaven Watch, which calls the IT manager or the stand-in | 1 hour | 12, 25, and 40 minutes | None |

### Detection Tests

| Test | Alert Raised? | Did a Person Act? | Result |
|---|---|---|---|
| New administrator | Yes | Yes, called within 30 minutes | Detected |
| Large export | Yes | Yes, called within 30 minutes | Detected |

### Keeping and Protecting Logs

| Log | Searchable For | Can Be Brought Back For | Longest Need, and Its Source | Who Can Delete It? | Gap |
|---|---|---|---|---|---|
| All four systems | 90 days | 12 months | 12 months, your policy | Not your administrators. Rookhaven's rights are not provided. | Ask Rookhaven |

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| No alert when a system goes silent | Medium | An attacker who stops the logs could work unseen for up to a week | Ask Rookhaven to alert within 24 hours, and test it | Recommended: IT manager | December 3, 2027 |
| Printer sends no logs | Low | Little effect | None needed | Not applicable | Not applicable |

### Proposals

None.

### Statement That Can Be Made Today

Not applicable.

### Missing Information

- Who at Rookhaven can delete the logs?

### Monitoring Record Note

November 9, 2027. Monitoring of four critical systems reviewed. Coverage 4 of 4, alerts opened 62 of 62, tests detected 2 of 2. Decision: Would Detect with Gaps. Action: an alert within 24 hours when a source goes silent, due December 3.

### Recommended Next Action

The IT manager should ask Rookhaven this week to set up and test an alert for silent sources.
