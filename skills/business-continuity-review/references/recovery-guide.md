# Recovery Guide

## Terms

| Term | Meaning |
|---|---|
| MTD | Maximum tolerable downtime. The longest outage before the harm is unacceptable. Some organizations say MTPD or MAO. |
| RTO | Recovery time objective. The target time to restore the service. It must be shorter than MTD. |
| RPO | Recovery point objective. The most data, measured in time, that the business can lose. |
| BIA | Business impact analysis. The source of the three targets. |

## Calculations

**Worst-case data loss** = time between backups + time until the backup is complete and stored where recovery will use it.

Example: a snapshot every 6 hours that takes 1 hour to copy to the recovery site. If the site fails just before a copy finishes, the last usable copy is 7 hours old. This misses an RPO of 6 hours.

For continuous replication, use the measured lag, not the design value. For an attack or a corruption, use the age of the last clean copy, because replication can copy the damage.

**Real recovery time** = detect + decide to declare + restore dependencies + restore the service + check it.

- Add steps that run one after another. For steps that run at the same time, use the longest.
- If the organization starts the RTO clock at declaration, say so, and compare the full elapsed time with MTD.
- Compare a dependency with the time that the service needs it, not only with the service's RTO. A dependency with the same RTO as the service leaves no time to restore the service.

If a step has no measured time, state the total as "at least" the known steps.

## What Each Test Can Prove

| Test | Can Show | Cannot Show |
|---|---|---|
| Plan walkthrough or tabletop | People know their roles, and the plan has no obvious gaps | Any recovery time or data loss |
| Backup job success report | The job ran | The data can be restored |
| File or database restore | That data is recoverable, and how long the restore takes | The application works, or users can sign in |
| Component failover | That component recovers | The full service recovers |
| Full service recovery in an isolated environment | The service runs from recovery resources, with measured times | Real user load, unless it was simulated |
| Live failover and return | The service runs for real users and returns to normal | Recovery from an attack that also reaches the backups |

## Changes That Make a Test Out of Date

- A new hosting platform, region, or architecture
- A new or replaced critical vendor or dependency
- A new backup tool or schedule
- Large growth in data volume
- New recovery staff who have not practiced

A routine patch does not. If the effect is unclear, use Unproven and name the question.

## Backup Isolation

Ask whether one stolen administrator account could delete both production and the backups. If the answer is yes or unknown, record a gap. Common fixes are a separate account with separate administrators, copies that cannot be changed or deleted for a set time, and an offline copy.

## Framework References

These are paraphrased topics. Confirm the wording and the edition in the source before citing them in an audit.

| Topic | SOC 2 | ISO 27001:2022 | NIST CSF 2.0 | NIST SP 800-53 Rev. 5 | COBIT 2019 |
|---|---|---|---|---|---|
| Continuity and recovery plans | CC9.1, CC7.5 | A.5.29, A.5.30 | ID.IM-04 | CP-2 | DSS04 |
| Critical services and dependencies | A1.2 | A.5.30 | GV.OC-04, GV.OC-05 | CP-2(8), RA-9 | DSS04 |
| Backup | A1.2 | A.8.13 | PR.DS-11 | CP-9 | DSS04 |
| Redundancy and alternate sites | A1.2 | A.8.14 | PR.IR-03 | CP-6, CP-7 | DSS04 |
| Recovery testing | A1.3 | A.5.30 | ID.IM-02 | CP-4, CP-9(1) | DSS04 |
| Restoring services | CC7.5 | A.5.29 | RC.RP-02, RC.RP-05 | CP-10 | DSS04 |
| Vendor recovery | CC9.2 | A.5.22 | GV.SC-08 | SA-9 | APO10 |

- The A1 criteria apply only when Availability is in the SOC 2 scope.
- ISO 22301:2019 is the business continuity management standard. A third edition was in draft in December 2026, so check which edition applies.
- NIST SP 800-34 Rev. 1 gives contingency planning guidance and BIA templates.
- For HIPAA-regulated organizations, 45 CFR 164.308(a)(7) requires a data backup plan, a disaster recovery plan, and an emergency mode operation plan. Testing and criticality analysis are "addressable", which does not mean optional. A proposed rule would add stricter recovery requirements. It was not final in December 2026, so do not present it as a current requirement.
