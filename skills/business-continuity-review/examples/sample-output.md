# Sample Output: Business Continuity and Disaster Recovery Review

### Continuity Decision Summary

Service: Order Desk  
Mode: Both  
Recovery Capability: Partly Proven  
Overall Risk: Medium  
Urgent Items: None  
Recommended Decision: Conditionally Approve. First condition: confirm an owner and a deadline for each gap below.  
Primary Reason: The test restored the service for real users within the targets, but it did not measure detection and declaration time, and it left out label printing.

### Target Comparison

| Measure | Business Need (BIA) | Plan States | Design or Test Shows | Result |
|---|---|---|---|---|
| MTD | 24 hours | 24 hours | At least 5 hours 30 minutes | Likely met. Detection and declaration were not measured. |
| RTO | 8 hours | 8 hours | At least 5 hours 30 minutes (09:00 to 14:30) | Met only if detection and declaration take 2 hours 30 minutes or less (8:00 minus 5:30) |
| RPO | 2 hours | 2 hours | Design: 20 minutes (15 + 5). Test: 12 minutes. | Met |

### Dependency Check

| Dependency | Needed For | Recovery Commitment | Fits the Service RTO? | Gap |
|---|---|---|---|---|
| User sign-in | Order entry | Worked in the test. Commitment: Not provided | Yes, in the test | Confirm whether sign-in also ran from the recovery region |
| Label printing | Shipping | Not provided | Not known | Not tested. The manual workaround lasts about one day. |

### What the Test Proves

- **Shown:** Order Desk can be rebuilt in the recovery region from isolated backups. Users can sign in and place orders 5 hours 30 minutes after the restore starts.
- **Not shown:** How long it takes to notice an outage and declare a disaster, whether the service handles normal order volume, and whether labels can be printed.
- **Changed since:** Nothing, according to the request.

### Gaps and Required Fixes

| Gap | Why It Matters | Required Fix | Owner / Reviewer |
|---|---|---|---|
| Detection and declaration were not timed | The plan starts the clock at the outage, so the test covers only part of the RTO | Time both steps in a short exercise, and add them to 5 hours 30 minutes | Recommended: IT recovery lead |
| Label printing was left out | Orders could be accepted but not shipped normally | Get its recovery target, or have the owner accept the one-day manual workaround | Recommended: Wholesale Operations Director |

### Statement You Can Use Today

"On June 9, 2026, Order Desk was restored in the recovery region and used by test users 5 hours 30 minutes after the restore began, with 12 minutes of data loss. The full recovery time from the start of an outage has not been measured."

### Governance Note

The June 9, 2026 recovery test of Order Desk was reviewed. The data loss target of 2 hours was met. The recovery time target of 8 hours is supported only if detection and declaration take 2 hours 30 minutes or less, which was not measured. Label printing was not tested. Recovery capability is rated Partly Proven. Owners and deadlines for the two gaps are not yet confirmed.

### Recommended Next Action

The IT recovery lead should run a timed detection and declaration exercise, then add the result to the test record before it is filed as annual evidence.
