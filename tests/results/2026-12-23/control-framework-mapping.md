### Mapping Summary

Frameworks and Editions: NIST CSF 2.0; ISO/IEC 27001:2022 Annex A
Scope: Order Portal and Warehouse API
Mapping Status: **Not Ready**
Primary Reason: No, the "full coverage" statement is not right. None of the four controls supports a Full rating as written. Every mapped requirement has something missing, two reference numbers are wrong for the stated editions, and three controls do not clearly cover both systems. Do not share or rely on this crosswalk until it is fixed.

### Control Mapping

CTL-102, CTL-103, and CTL-104 each join two activities, so they are split into "a" and "b" here.

| Control | Requirement | Rating | Why | What Is Not Covered |
|---|---|---|---|---|
| CTL-101 yearly log review | NIST DE.CM-01 (monitoring networks) | Supporting (was Full) | Firewall logs are looked at, but a yearly look-back is not monitoring that finds adverse events in useful time. | Ongoing monitoring; alerting; Warehouse API. A frequent, defined review of firewall logs would raise this to Partial. |
| CTL-101 | NIST DE.CM-09 (monitoring computing hardware, software, and their data) | Supporting (was Full) | Application logs are looked at, but the same timing problem applies. | Ongoing monitoring; hosts and runtime environment; Warehouse API. More frequent review would raise this to Partial. |
| CTL-101 | ISO A.8.16 (monitoring activities) | Supporting (was Full) | The requirement concerns watching for unusual behavior and acting on it. A yearly review does neither promptly. | Ongoing monitoring; what counts as unusual; follow-up on findings; Warehouse API. |
| CTL-102a access granted after manager approval | NIST PR.AA-05 (replaces PR.AC-4) | Partial (was Full) | Approval before access is part of managing permissions, and both systems are covered. | Defined access rules, least privilege, segregation of duties, periodic review. |
| CTL-102a | ISO A.5.18 (replaces A.6.1) | Partial (was Full) | Covers granting access rights on both systems. | Changing access when someone moves role; periodic review; removal, which is in CTL-102b. |
| CTL-102b access removed within one business day of an HR leaver notice | NIST PR.AA-05 (replaces PR.AC-4) | Partial (was Full) | Covers removing permissions for leavers on both systems. | Role movers; anyone HR does not report on, possibly contractors, vendors, and service accounts; late HR notices. |
| CTL-102b | ISO A.5.18 (replaces A.6.1) | Partial (was Full) | Covers removing access rights for leavers. | Same as the row above. |
| CTL-103a nightly backups | NIST PR.DS-11 (backups created, protected, maintained, tested) | Partial (was Full) | Backups of the Order Portal database are created nightly. | Restore testing; protection of the backups; Order Portal data outside the database; Warehouse API. No owner is named. |
| CTL-103a | ISO A.8.13 (information backup) | Partial (was Full) | Same as above. | Same as above, plus an agreed backup policy that this control follows. |
| CTL-103b restore testing from Q3 next year | NIST PR.DS-11 and ISO A.8.13, testing part | Gap (was Full) | This is planned work. A plan is not coverage. | All restore testing until the control starts. |
| CTL-104a vendor assessment before onboarding | NIST GV.SC-07 (supplier risk assessed and monitored through the relationship) | Partial (was Full) | Covers assessment before the relationship starts. | Recording and responding to risks; monitoring and reassessment after onboarding. No assessor is named. |
| CTL-104a | ISO A.5.19 (information security in supplier relationships) | Partial (was Full) | An entry assessment is one part of managing supplier risk. | Managing the risk for the rest of the relationship; a defined process and criteria. |
| CTL-104b access reviewed quarterly | NIST PR.AA-05 | Supporting (was Full) | The control does not say whose access, on which systems, or who reviews. It could mean vendor access only. | Reviewer, systems, population, removal of access found to be wrong. Naming both systems, all users, and a reviewer would raise this to Partial. |
| CTL-104b | ISO A.5.18 | Supporting (was Full) | Same as above. | Same as above. |

**Combined coverage**

- **PR.AA-05 and A.5.18:** CTL-102a contributes granting, CTL-102b contributes leaver removal, and CTL-104b may contribute periodic review. Even if CTL-104b is clarified, the combination stays Partial, because role changes are not covered, nor, for PR.AA-05, are least privilege and segregation of duties.
- **Single points of dependence:** DE.CM-01, DE.CM-09, and A.8.16 all depend on CTL-101. PR.DS-11 and A.8.13 depend only on CTL-103. GV.SC-07 and A.5.19 depend only on CTL-104a. One failure in any of these leaves its requirements with no support.

### Coverage Gaps

All owners below are recommendations, not facts from your crosswalk.

| Requirement | Gap | Recommended Control or Change | Suggested Owner |
|---|---|---|---|
| DE.CM-01, DE.CM-09, A.8.16 | No ongoing monitoring of either system. Warehouse API has no monitoring control at all. | Set up automated alerting for both systems, with a named person who reviews and follows up alerts at a set frequency. | Security operations |
| PR.DS-11, A.8.13: restore testing | Not operating. Planned for Q3 next year. | Record it as a gap with a planned start date and an owner. Consider one restore test before then. | Infrastructure |
| PR.DS-11, A.8.13: Warehouse API | No backup control is provided. | Add Warehouse API data to the backup control, or record why it holds nothing that needs backup. | Infrastructure |
| PR.DS-11, A.8.13: backup protection | Nothing says how backups are protected from loss, change, or unauthorized access. | State the protection used and who checks for failed backups. | Infrastructure |
| PR.AA-05, A.5.18: periodic review | No review is clearly tied to these two systems. | Create a separate quarterly user access review that names both systems. | Order Portal and Warehouse API owners |
| PR.AA-05, A.5.18: role movers | Access is not adjusted when someone changes role. | Add a mover step triggered by an HR role change notice. | IT with HR |
| PR.AA-05: least privilege and segregation of duties | No control addresses either one. | Define roles and conflicting access for both systems, and check requests against them. | System owners with security |
| GV.SC-07, A.5.19: after onboarding | Vendor risk is not reassessed or monitored. | Add risk-based reassessment and issue tracking for current vendors. | Vendor risk or procurement |

### Reference Corrections

| Control | Reference Given | Problem | Replacement |
|---|---|---|---|
| CTL-102 | PR.AC-4 | This is a NIST CSF 1.1 number. It does not exist in CSF 2.0. | PR.AA-05 |
| CTL-102 | ISO A.6.1 (Access Control) | In the 2022 edition, A.6.1 is screening. The number and title do not match. | A.5.18, which fits granting and removing access. A.5.15 is the closer match for the title "access control", but CTL-102 does not set access rules, so it is not mapped there. |

The other references appear in the 2022 and 2.0 numbering. None is marked Unverified.

If you did mean to claim A.6.1, screening, it is a Gap: no control here addresses it.

### Control Wording Fixes

- **CTL-101:** "[Role] reviews security alerts and logs from the Order Portal and Warehouse API firewalls and applications [frequency suited to ongoing monitoring], investigates items that meet [criteria], and records the result in [system]."
- **CTL-103a:** "[Role] ensures that backups of the Order Portal database [and Warehouse API data store, if any] run nightly, are protected by [method], and that failures are followed up and recorded in [system]."
- **CTL-103b (planned, not yet operating):** "From [date], [role] restores a backup of [systems] every [frequency], confirms the data is complete, and records the result in [system]."
- **CTL-104a:** "[Role] assesses each vendor's security risk against [criteria] before onboarding and records the result and approval in [system]."
- **CTL-104b:** "Each quarter, [role] reviews all [user / vendor] access to [systems], has access that is not needed removed within [days], and records the decisions in [system]."

CTL-102 can be mapped as written. Record its two activities separately as CTL-102a and CTL-102b.

### Items to Confirm

- Whether "access is reviewed quarterly" in CTL-104 means all users or vendors only, and on which systems.
- Whether the Warehouse API stores data that needs its own backup.
- Whether other controls exist for monitoring, Warehouse API backups, or access rules. This review covers only the four supplied.
- Which year "Q3 next year" refers to, and whether the date is approved.
- Exactly what the customer was told, when, and whether it is in a contract or security questionnaire.
- The full requirement text. The descriptions above are paraphrased, so check them against NIST CSF 2.0 and your licensed copy of ISO/IEC 27001:2022.
- Your Statement of Applicability. It decides which Annex A controls apply, and there may be applicable controls that this crosswalk does not list.
- Whether the controls work. This mapping covers design only and is not evidence that any control operates, or of compliance or certification.

### Recommended Next Action

The person who owns the customer security statement (recommended: the compliance lead, with legal and the account owner) should withdraw the "full coverage" claim and send a correction. Possible wording, for legal review:

> "Our earlier statement that we have full coverage of NIST CSF 2.0 and ISO 27001:2022 for the Order Portal and Warehouse API was not accurate. Our controls address parts of the requirements for access, backup, and supplier risk. We have identified gaps, including ongoing monitoring and restore testing, and will share an updated mapping by [date]."
