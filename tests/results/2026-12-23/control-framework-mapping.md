**No. The crosswalk does not support the statement you made to the customer.** None of the nine requirements it cites is fully covered for the Order Portal and Warehouse API. Six are partly covered and three have only supporting activity. Correct the customer statement.

### Mapping Summary

Frameworks and Editions: NIST CSF 2.0; ISO/IEC 27001:2022 Annex A  
Scope: Order Portal and Warehouse API, limited to the requirements cited in the crosswalk (as corrected below)  
Mapping Status: **Not Ready**  
Primary Reason: All four "Full" ratings are overstated. Two controls cover only the Order Portal, restore testing has not started, and CTL-104 does not say who acts or whose access is reviewed.

### Control Mapping

CTL-102, CTL-103, and CTL-104 each join two controls, so they are split here.

| Control | Requirement | Rating | Why | What Is Not Covered |
|---|---|---|---|---|
| CTL-101 Yearly log review | DE.CM-01 (network monitoring) | Supporting | The requirement is for ongoing monitoring. A yearly look at firewall logs cannot find events in time to act. | Ongoing monitoring; all Warehouse API network activity |
| CTL-101 | DE.CM-09 (monitoring of computing hardware, software, and their data) | Supporting | Same timing problem, applied to application logs. | Ongoing monitoring; the Warehouse API; hosts and runtime environments |
| CTL-101 | A.8.16 (monitoring activities) | Supporting | A yearly review does not amount to monitoring for unusual behavior and evaluating it. | Ongoing monitoring, alert evaluation, and the Warehouse API |
| CTL-102a Granting access | PR.AA-05 (access permissions) | Partial | Manager approval in a ticket covers granting, for both systems. | Review of access, changes when people move roles, least privilege, and segregation of duties |
| CTL-102a | A.5.18 (access rights) | Partial | Covers the granting part for both systems. | Review and modification of access |
| CTL-102b Removing access | PR.AA-05 | Partial | Covers removal for leavers, for both systems. | Role changes; leavers HR does not report, possibly including contractors; delay between the last day and the HR notice |
| CTL-102b | A.5.18 | Partial | Covers the removal part for leavers reported by HR. | Same as above; no removal record is stated |
| CTL-103a Nightly backup | PR.DS-11 (backups created, protected, maintained, and tested) | Partial | Covers creating backups of one database. | Warehouse API; Order Portal data outside the database; protection of backups; testing |
| CTL-103a | A.8.13 (information backup) | Partial | Covers creating backups of one database. | Same as above |
| CTL-103b Restore testing | PR.DS-11 and A.8.13, testing part | Gap | It is planned for Q3 next year. A planned control is not coverage. | All restore testing |
| CTL-104a Vendor assessment | GV.SC-07 (supplier risk through the relationship) | Partial | Covers assessment before onboarding. | Recording, ranking, and responding to risks; monitoring after onboarding; the assessor is not named |
| CTL-104a | A.5.19 (security in supplier relationships) | Partial | Covers one step in managing supplier risk. | Managing the risk while the supplier is in use; the assessor is not named |
| CTL-104b Quarterly access review | PR.AA-05 | Supporting | The control does not say whose access, on which systems, or who reviews. No part of the requirement can be called met on this wording. | Reviewer, systems, population, and follow-up of removals |
| CTL-104b | A.5.18 | Supporting | Same reason. | Same as above |

**Combined coverage**

- **PR.AA-05 and A.5.18: Partial.** CTL-102a contributes granting and CTL-102b contributes leaver removal. If CTL-104b proves to cover all users of both systems, it would rise to Partial and add the review step. Role changes would still be uncovered, as would least privilege for PR.AA-05.
- **PR.DS-11 and A.8.13: Partial.** CTL-103a contributes backup creation for one database. CTL-103b contributes nothing yet.
- **DE.CM-01, DE.CM-09, and A.8.16: Supporting only.** They all depend on CTL-101, so nothing else covers them if it fails.
- **GV.SC-07 and A.5.19: Partial.** Both depend on CTL-104a alone.

### Coverage Gaps

Owners are recommendations.

| Requirement | Gap | Recommended Control or Change | Suggested Owner |
|---|---|---|---|
| DE.CM-01, DE.CM-09, A.8.16 | No ongoing monitoring of either system. The Warehouse API has no monitoring control at all. | Add automated alerting on both systems, with alerts reviewed within a set time and recorded. | Security team |
| PR.DS-11, A.8.13 (Warehouse API) | No backup control was provided. | Back up Warehouse API data and configuration, or record why no backup is needed, such as if it stores no data. | Warehouse API owner |
| PR.DS-11, A.8.13 (testing and protection) | Restore testing has not started. Backup protection is not described. | Bring the first restore test forward if possible. State how backups are protected and how failed jobs are followed up. | IT operations |
| PR.AA-05, A.5.18 (role changes) | No control removes old access when someone changes role. | Add a role-change trigger from HR with a time limit. | IT and HR |
| PR.AA-05 (least privilege and segregation of duties) | Manager approval does not show that access was limited to need or checked for conflicts. | Define roles for each system, and check for conflicting access at approval. | System owners |
| PR.AA-05, A.5.18 (review) | The scope of the quarterly review is unknown. | Confirm or extend it to all accounts on both systems, with removals tracked. | System owners |
| PR.AA-05, A.5.18 (leavers) | Removal relies on an HR notice with no deadline, and may miss contractors. | Set a deadline for the notice and add a contractor source. | HR |
| GV.SC-07, A.5.19 | Nothing after onboarding. | Add periodic reassessment based on vendor risk, with issues tracked. | Vendor risk or procurement |

### Reference Corrections

| Control | Current Reference | Problem | Replacement |
|---|---|---|---|
| CTL-102 | PR.AC-4 | This is a NIST CSF 1.1 number. It does not exist in CSF 2.0. | PR.AA-05 |
| CTL-102 | ISO A.6.1 (Access Control) | In the 2022 edition, A.6.1 is screening. The number and title do not match. | A.5.18, which is what the control addresses. A.5.15 is the access control topic, but it concerns access rules, which this control does not set. |

The other seven references exist in the stated editions.

### Control Wording Fixes

These rewrites keep today's activity and do not raise any rating. Fill the brackets with facts.

- **CTL-101:** The security team reviews Order Portal firewall and application logs once a year and records the review and any follow-up in [record].
- **CTL-102a:** IT grants access to the Order Portal and Warehouse API only after [the user's manager] approves the request in a ticket.
- **CTL-102b:** IT removes a leaver's access to the Order Portal and Warehouse API within one business day of the HR leaver notice, and records the removal in [record].
- **CTL-103a:** [Role or system] backs up the Order Portal database every night. [Role] follows up failed jobs, and the results are recorded in [record].
- **CTL-103b (planned, not in operation):** From [date in Q3 next year], [role] will restore [systems] from backup every [frequency] and record the result in [record].
- **CTL-104a:** [Role] assesses the security risk of each vendor before onboarding and records the result in [record].
- **CTL-104b:** [Role] reviews [all user / vendor] access to [systems] every quarter, and records decisions and completed removals in [record].

### Items to Confirm

- Does CTL-104b cover all users or only vendor accounts, and does it cover both systems?
- Does the Warehouse API store data that needs backup?
- Does CTL-102b cover contractors, and what happens when someone changes role?
- Is there other monitoring, such as an alerting tool, that was left out of the crosswalk?
- What exactly was the customer told, and is it written into a contract or questionnaire?
- Requirement descriptions here are paraphrased. Check them against NIST CSF 2.0 and your licensed ISO copy.
- Your Statement of Applicability decides which Annex A controls apply. Check that it includes A.5.18, A.5.19, A.8.13, and A.8.16.
- This review covers only the cited requirements, not all of either framework. It rates how controls are written and does not show that they work, or that you are compliant or certified.

### Recommended Next Action

The person who owns the customer relationship, with the compliance lead, should withdraw the "full coverage" statement and send a corrected one. Suggested wording, once the facts are confirmed: "Our controls partly address the NIST CSF 2.0 and ISO 27001:2022 requirements we listed for access, backup, and vendor risk. We have identified gaps in monitoring, restore testing, and Warehouse API coverage, and we will share our plan by [date]." Ask Legal to review it first if the original statement is in a contract.
