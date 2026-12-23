**Neither policy should be approved on Friday.** They contradict each other on two time limits, the organization currently misses both versions of the administrator review, and the author cannot also be the approver.

### Policy Summary

Document: Information Security Policy, section 4 (ISP) and Access Control Policy, section 6 (ACP)  
Mode: Compare  
Status: **Not Ready** (both)  
Primary Reason: The policies set different limits for role changes and administrator access reviews. Administrator access has not been reviewed since January, and no plan to fix this was provided.

### Key Findings

- **Role changes conflict (ISP 4.1, ACP 6.2).** One policy says 24 hours and the other says 3 business days.
- **Administrator reviews conflict (ISP 4.2, ACP 6.3).** One says monthly and the other says quarterly. Practice meets neither.
- **Misuse reporting is inconsistent (ISP 4.3, ACP 6.5).** One sets a 2-hour requirement. The other advises users to report "promptly".
- **The shared account rule cannot be tested (ACP 6.4).** "Unavoidable" has no test or approver. Four shared accounts are in use, and no approvals were provided.
- **The ISO reference is outdated (ISP 4.4).** It cites the 2013 edition. The current edition is ISO 27001:2022.
- **Leaver removal agrees at 24 hours (ISP 4.1, ACP 6.1).** Neither says who acts or when the time starts.
- **Reviews of standard user access are not set (ISP 4.4, ACP 6.3).** ISP 4.4 mentions access reviews, but neither excerpt sets a frequency for non-administrator accounts.
- **No precedence rule appears in either excerpt.** Staff cannot tell which policy applies when they conflict.

### Conflicts and Untestable Requirements

To stop the conflicts returning, I recommend stating access rules only in the ACP and incident reporting only in the ISP, with cross-references.

| Section | Current Text | Problem | Replacement Text |
|---|---|---|---|
| ISP 4.1 / ACP 6.2 | **ISP:** "Access must be removed within 24 hours of termination or role change." **ACP:** "Access no longer needed after a role change must be removed within 3 business days." | Conflict on role changes. ISP 4.1 could also mean removing all access, not only what is no longer needed. | **ISP 4.1:** "Access must be removed as set out in Access Control Policy sections 6.1 and 6.2." **ACP 6.2:** see Policy Text. |
| ISP 4.1 / ACP 6.1 | **ISP:** as above. **ACP:** "Access must be removed within 24 hours of termination." | They agree, but no role is named and "termination" could mean notice, last working time, or official end date. | **ACP 6.1:** see Policy Text. |
| ISP 4.2 / ACP 6.3 | **ISP:** "Administrator access must be reviewed monthly." **ACP:** "Privileged access is reviewed quarterly by system owners." | Conflict on frequency. The terms differ, ACP 6.3 lacks "must", and ISP 4.2 names no reviewer. | **ISP 4.2:** "Privileged access must be reviewed as set out in Access Control Policy section 6.3." **ACP 6.3:** see Policy Text. |
| ISP 4.3 / ACP 6.5 | **ISP:** "Security incidents must be reported to the security team within 2 hours of discovery." **ACP:** "Users should report suspected account misuse promptly." | Suspected misuse may be a security incident, so two rules apply. "Promptly" cannot be tested, and "should" makes it optional. | **ISP 4.3:** "Anyone who discovers a suspected security incident, including account misuse, must report it to the security team within 2 hours of discovery through [reporting channel]." **ACP 6.5:** "Users must report suspected account misuse as set out in Information Security Policy section 4.3." |
| ISP 4.4 | "We align with ISO 27001:2013 control A.9.2.5 for access reviews." | Outdated edition. "Align with" is a claim, not a requirement. | Delete from the requirements. If a reference is needed, add under Related documents: "ISO 27001:2022, Annex A control 5.18 (access rights)". **Unverified:** check it with `control-framework-mapping`. |
| ACP 6.4 | "Shared accounts are prohibited except where unavoidable." | No test for "unavoidable", no approver, and no end date. | See Policy Text. |

**Why these versions**

- **Role change: 3 business days, the less strict version.** The person still works here and may need a short handover, and rushed removal can interrupt work. The stricter 24 hours is still needed for privileged access and for old access that conflicts with the new role.
- **Privileged reviews: monthly, the stricter version.** Misuse of this access can do the most harm. The missed reviews are not a reason to choose quarterly.
- **Reporting: 2 hours.** Early notice limits harm, and a report of a suspicion needs no investigation first.

### Governance Gaps

Only excerpts were provided, so items marked "Not in excerpt" may exist elsewhere.

| Item | Status | Required Fix |
|---|---|---|
| Approver independence | **Gap.** The Compliance Manager is author and approver of both. | Name an authorized approver who is not the author, such as a senior executive or governance committee. |
| Policy owner | Not in excerpt | Confirm an owner for each policy. |
| Scope | Not in excerpt | Confirm the systems and people covered, including contractors and service accounts. |
| Version, effective date, next review date | Not in excerpt | Confirm or add. |
| Exception route | Not in excerpt. ACP 6.4 allows an exception but gives no route. | Add an approver and a longest duration. |
| Precedence between policies | Not in excerpt | State which policy applies in a conflict. |
| Enforcement | Not in excerpt | Confirm. HR should review any discipline wording. |
| HR review | Not provided | HR should confirm the leaver and role-change trigger events. |
| Related documents | Not provided, so unchecked | Compare with customer contracts (incident reporting times), standards, procedures, and control descriptions. |

### Policy Text

Replacement text for the Access Control Policy. Brackets mark facts or choices that only you can supply.

> **6.1 Leavers.** [IT role] must disable all of a leaver's accounts within 24 hours of the last working time provided by HR, and record it in [record].
>
> **6.2 Role changes.**
>
> a. [IT role] must remove access that is no longer needed within 3 business days of the effective date of the role change, and record it in [record].
>
> b. [IT role] must remove privileged access that is no longer needed, and any access that conflicts with the new role, within 24 hours of that date, and record it in [record].
>
> **6.3 Privileged access reviews.**
>
> a. System owners must review all privileged access to their systems every month and record the result in [record].
>
> b. A person must not review their own access. [Alternate reviewer role] must review the system owner's access.
>
> **6.4 Shared accounts.**
>
> a. Users must not use a shared account unless [approver role] has approved it in writing.
>
> b. Each approval must record the reason, a named account owner, how each use is traced to a person, and an end date no more than [number] months away.
>
> **Definition.** *Privileged access* means administrator access and any other access that can change system settings, security controls, or other users' access.
>
> **Precedence.** If this policy and the Information Security Policy conflict on access, this policy applies.

**Transition plan (separate record, not part of the policy)**

Practice was reported in October. This assumes that the last review was in January of the same year, so under the monthly rule February to September were missed, and under the quarterly rule Q2 and Q3 were missed. Owners are suggestions.

| Unmet Requirement | Action | Owner | Date |
|---|---|---|---|
| 6.3 Privileged access reviews | Complete one full review of all privileged access and remove what is not needed. | System owners | [date]; suggested: before the policies take effect |
| 6.3 Privileged access reviews | Schedule monthly reviews, name a backup reviewer, and report missed reviews to [role]. | [Policy owner] | [date]; suggested: the month after the first review |
| 6.4 Shared accounts | For each of the four accounts, record the owner and need. Then replace it with named accounts or approve a time-limited exception. | System owners | [date]; suggested: before the policies take effect |

### Decisions for the Policy Owner

1. **Role-change limit?** Recommend 3 business days, with 24 hours for privileged or conflicting access.
2. **Privileged review frequency?** Recommend monthly. If you choose quarterly, record the risk reason and keep monthly reviews for the highest-risk systems.
3. **Who approves the policies?** Recommend an authorized person other than the Compliance Manager.
4. **Where does each rule live?** Recommend access in the ACP and incident reporting in the ISP.
5. **Shared account approver and longest exception?** Recommend the security lead, with a suggested limit of 6 months.
6. **How often is standard user access reviewed?** Recommend adding a rule. Quarterly or every six months is a suggestion.
7. **When does HR supply the last working time?** Recommend before the person leaves, because 6.1 depends on it.
8. **Which roles, records, and reporting channel fill the remaining brackets?** Recommend existing roles and systems, not new ones.
9. **Are the other limits met today?** Confirm practice for 24-hour leaver removal, role-change removal, and 2-hour reporting. If any is not met, add it to the transition plan before approval.

This is drafting support, not legal advice.

### Recommended Next Action

The Compliance Manager should take both policies off Friday's approval list and settle decisions 1 to 3 with the system owners and a proposed independent approver.
