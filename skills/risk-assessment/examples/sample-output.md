# Sample Output: Risk Assessment

Bookings could be changed or deleted by someone who has left. Fix the shared login first, which should take less than a day, and May 11 is still possible.

### Risk Assessment Summary

Subject: Online study room booking, Alder Street Library  
Mode: Assess  
Decision Supported and Date: Start on May 11, 2026. Assessed May 4, 2026.  
Highest Residual Risk: High  
Risk Appetite Used: Default. Low and Medium are within appetite.  
Recommended Decision: Treat Before Go-Live  
Primary Reason: Four staff share one admin login, and the same weakness led to deleted bookings in January.

### Scope Check

| Item | In Scope? | Fact | Effect if Left Out |
|---|---|---|---|
| Booking data: name, email address, time | Yes | Entered by members | |
| Admin access | Yes | One login shared by four staff | |
| Vendor hosting and backup | Yes | Backup is claimed | |
| Members with no internet access | Not mentioned | The paper book stays for one month | They could lose access to rooms after that |

### Risk Scenarios

| Ref | Scenario | Likelihood | Impact | Inherent | Controls Credited | Residual | Above Appetite? |
|---|---|---|---|---|---|---|---|
| R1 | Because staff share one login, a person who has left could change or delete bookings, so members lose their rooms | High | Medium | High | None | High | Yes |
| R2 | Because no restore was tried, a vendor failure could lose bookings, so rooms are double booked | Medium | Medium | Medium | None yet | Medium | No |
| R3 | Because the tool is on the internet, an outsider could guess the admin password and read names and email addresses | Medium | Medium | Medium | None. MFA is available, but it is off. | Medium | No |

### Control Credit Check

| Control | In Place Today? | Evidence That It Works | Credit Given |
|---|---|---|---|
| Vendor's daily backup | Claimed | None | None |
| Paper book | Yes, for one month | Used daily now | None yet. No one is assigned to copy online bookings into it. |
| MFA | No | Not applicable | None |

### Combined Risks

R1 and R3 share one cause, the shared login. Separate accounts with MFA treat both. The combined rating stays High.

### Treatment Plan

| Risk | Response | Action | Needed Before Go-Live? | Owner | Due | Expected Residual |
|---|---|---|---|---|---|---|
| R1, R3 | Reduce | Create four separate accounts, turn on MFA, and close the shared login | Yes | Recommended: branch manager | May 8, 2026 | Low |
| R2 | Reduce | Export bookings each week, and ask the vendor to show a restore | No | Recommended: branch manager | June 5, 2026 | Low |

### Acceptance and Authority

The library director may accept risk. No acceptance is recorded. None is needed if R1 is treated before May 11.

### Problems in the Assessment

Not applicable

### Missing Information

- Who removes access when a volunteer leaves? Without an answer, R1 can return.

### Assessment Record Note

On May 4, 2026, online room booking was assessed for a May 11 start. The highest residual risk is High, because four staff share one admin login and a similar login was misused in January. Separate accounts with MFA are required before the start. The vendor's backup is claimed and has not been tested. The default appetite was used, because none is written down.

### Recommended Next Action

The branch manager should create separate accounts with MFA and close the shared login by May 8.
