# Sample Output: Control and Framework Mapping

### Mapping Summary

Frameworks and Editions: SOC 2 Trust Services Criteria, ISO/IEC 27001:2022 (assumed, because the request does not state the edition)  
Scope: Scheduling Platform and Billing Service for ISO 27001. SOC 2 scope: Not provided.  
Mapping Status: Not Ready  
Primary Reason: The ISO references are from the 2013 edition, the controls leave out the Billing Service, and CTL-003 is too vague to map.

### Control Mapping

| Control | Requirement | Rating | Why | What Is Not Covered |
|---|---|---|---|---|
| CTL-001 | SOC 2 CC8.1 (change management) | Partial | Covers approval before deployment. | Testing, documentation, emergency changes, and any in-scope system other than the Scheduling Platform. |
| CTL-001 | ISO A.8.32 (change management) | Partial | Covers authorization of changes. | Impact assessment, testing, fallback, and the Billing Service. |
| CTL-002 | SOC 2 CC6.3 (managing access by role) | Partial | A quarterly review can find access that is no longer needed. | Approval when access is granted or changed, removal of access found in the review, and segregation of duties. |
| CTL-002 | ISO A.5.18 (access rights) | Partial | Covers the review of access rights. | Granting, changing, and removing access, and the Billing Service. |
| CTL-003 | None | Not mapped | States a goal. It has no actor, action, frequency, or record. | Everything it currently claims: CC6.1, CC6.2, CC6.3, and privileged access. |

### Coverage Gaps

| Requirement | Gap | Recommended Control or Change | Suggested Owner |
|---|---|---|---|
| ISO A.8.32, A.5.18 for the Billing Service | No control provided covers this system. | Extend CTL-001 and CTL-002 to the Billing Service, or add equivalent controls. | Billing Service owner |
| SOC 2 CC6.2, ISO A.5.16 and A.5.18 | No control for approving new access or removing leavers. | Add a joiner, mover, and leaver control. | IT access management |
| ISO A.8.2 (privileged access) | Only CTL-003 claimed this, and it cannot be mapped. | Add a control for approving and reviewing administrator access. | Security |
| SOC 2 CC6.1 (logical access security) | Only CTL-003 claimed this. | Document the authentication and access restriction controls that exist today. | Security |
| ISO A.5.3 (segregation of duties) | No control separates developing, approving, and deploying changes. | Add a rule that the person who approves a change cannot also have developed it. | Change manager |

### Reference Corrections

| Current | Replace With | Note |
|---|---|---|
| ISO A.12.1.2 | A.8.32 | 2013 number |
| ISO A.9.2.5 | A.5.18 | 2013 number |
| ISO A.9.2.3 | A.8.2 | 2013 number. Do not carry it over to CTL-003 until the control is rewritten. |

### Control Wording Fixes

- **CTL-003:** "[Role] approves each request for access to [systems] in [ticketing system] before access is granted. Access matches the user's role as defined in [role matrix]."
- **CTL-002:** Add "Access marked for removal is removed within [number] business days, and the ticket records the removal."

### Items to Confirm

- ISO 27001:2022 is the target edition.
- Which Annex A controls the Statement of Applicability includes.
- Whether the SOC 2 scope includes the Billing Service.
- Whether testing, emergency change, and access removal controls exist but were left out of this list.
- The official requirement wording, checked against your licensed copies.

### Recommended Next Action

The control owner for CTL-003 should replace it with specific access controls. Until then, treat CC6.1, CC6.2, and ISO A.8.2 as uncovered.
