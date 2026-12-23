### Review Summary

System: Member Records Portal  
Listing Date and Source: July 1, 2026, exported by the portal administrator with the filter User Type = Employee  
Accounts in Scope: 347 active accounts per the portal dashboard. Only 312 were reviewed; at least 35 were not.  
Review Result: **Not Reliable**. This review is not ready for your auditor.  
Urgent Items:
1. **p.sato** is still active as Records Admin on the October 15 export, although marked for removal and the ticket was closed on September 29.
2. **m.keller** can both write code and deploy it to production. No compensating control was provided.
3. **t.brandt** can administer both the records and the audit logs, and approved that access personally.

Primary Reason: The listing left out at least 35 active accounts, and the portal administrator reviewed all 312 others, including their own, in about 7 minutes. These problems could affect any account, not only the ones named, so the review cannot be Reliable with Exceptions.

### Population Check

| Check | Result | Gap |
|---|---|---|
| Source, date, and count recorded | Met. System export, July 1, 312 accounts. | The export was run by the same person who reviewed it. |
| All account types included | **Not met** | The filter kept only the Employee type. Contractor, vendor, service, shared, and other administrator accounts may be missing. |
| Count matches an independent total | **Not met.** 312 against 347. | 35 accounts are unexplained. The dashboard comes from the same portal, so a check against another source is also needed. |
| Current people list used | Not provided | No HR roster or contractor list was mentioned, so leavers and role changes cannot be checked. |
| Listing current when reviewed | **Not met** | The listing was 89 days old when the review finished. Accounts added or changed after July 1 were not covered. |

### Account Decisions

These are recommendations. The decision owners shown are suggested roles; the people were not named in your request.

| Account | Current Access | Issue | Recommendation | Decision Owner |
|---|---|---|---|---|
| p.sato | Records Admin; active on October 15 | Marked for removal, but still active after the ticket was closed. It is not known whether the account was never removed, was only partly changed, or was created again. | **Remove** (urgent). Then check how it remained active and whether it was used after September 29. | Portal business owner |
| m.keller | Developer, Production Deploy | One person can write and release code | **Change** (urgent): remove one of the two roles | Portal business owner with the development manager |
| t.brandt | Records Admin, Audit Log Admin | Conflicting roles, and self-approved | **Change** (urgent): remove Audit Log Admin, and have someone else review the remaining access | Portal business owner |
| k.ito | Not on the October 15 export | Marked for removal | **Remove**: appears complete. Confirm that the October 15 export was unfiltered. | Portal business owner |
| r.dunn | Not on the October 15 export | Marked for removal | **Remove**: appears complete. Same check as k.ito. | Portal business owner |
| 307 other approved accounts | Not provided | Approval cannot be relied on | **Investigate**: does this person still need this access? Each manager or the system owner can answer. | Each account's manager or the system owner |
| 35 accounts not reviewed | Not provided | Never reviewed. Type, owner, and access are unknown. | **Investigate**: who owns each account, and is it needed? An account missing from the list is not proof of a leaver. | Portal business owner |

**Count check:** Keep 0 + Change 2 + Remove 3 + Investigate 342 = 347.

Keep is 0 because no approval was made in a way that can be relied on. It does not mean that the 307 accounts are inappropriate. The breakdown assumes that the 312 reviewed accounts are all among the 347 active ones.

### Segregation of Duties Conflicts

No organizational conflict rules were provided, so this uses common conflict pairs. A conflict shows what is possible, not what happened.

| Person or Role | Conflicting Access | What Could Go Wrong | Fix or Compensating Control |
|---|---|---|---|
| m.keller | Developer + Production Deploy | Untested or unauthorized code could reach production | Remove one role. If both must stay: a pipeline that blocks unreviewed code, plus deployment review by someone else. |
| t.brandt | Records Admin + Audit Log Admin | Changes to member records could be made and the log of them altered or deleted | Remove Audit Log Admin. If both must stay: send logs to a store t.brandt cannot change, with regular review by someone else. |
| t.brandt | Portal administrator + access reviewer | Unsuitable access, including their own, could be kept without challenge | Assign an independent reviewer who understands the roles |

Roles were provided for only three accounts. Conflicts among the others, or across other systems, have not been checked.

### Review Quality and Follow-Through

- **Self-review:** t.brandt reviewed and approved their own access.
- **Reviewer independence:** One administrator reviewed every account. Nothing shows that managers or a business owner confirmed that people need their access.
- **Timing:** 312 accounts in about 7 minutes is roughly 1.3 seconds each. This suggests approval without real review, unless the decisions were made earlier and only entered then.
- **Blank decisions:** None among the 312 (309 + 3). The 35 other accounts have no decision.
- **Removals:** The October 15 export supports 2 of 3 removals. The third, p.sato, failed even though the ticket was closed. No check appears to have caught this.
- **Removal time:** The policy limit was not provided, so timeliness cannot be judged. The exact removal dates for k.ito and r.dunn were not provided either.

### Questions to Resolve

1. What are the 35 accounts outside the export, and who owns each one? (Portal business owner)
2. Why was p.sato marked for removal, and why is the account active? Has it been used since September 29? (Portal business owner, with someone other than t.brandt checking the logs)
3. Is there any working control over m.keller's deployments or t.brandt's log access, performed by someone else? (Development manager; security)
4. Were decisions made before 16:02 on September 28, with records to show it? (t.brandt)
5. Was the October 15 export unfiltered, and has anything changed since? (Portal business owner)

### Review Record Note

> Member Records Portal, Q3 2026 user access review. Result: Not Reliable. The July 1 listing was filtered to User Type = Employee and held 312 accounts against 347 active on the portal dashboard, leaving 35 unreviewed. The portal administrator (t.brandt) reviewed all 312 accounts, including their own, on September 28, 2026 from 16:02 to 16:09. Of 3 accounts marked for removal, 2 (k.ito, r.dunn) are absent from the October 15 export; p.sato remains active as Records Admin although the removal ticket closed on September 29. Segregation of duties conflicts were identified for m.keller (Developer, Production Deploy) and t.brandt (Records Admin, Audit Log Admin), with no compensating control provided. The review must be repeated using a complete current listing and independent reviewers.

Keep the original review records unchanged. Record the repeat as a new review with its real dates, and tell the auditor about the original's problems. A repeat done now does not show that the Q3 control worked on time.

### Recommended Next Action

The portal business owner should direct an administrator other than t.brandt to disable p.sato's account today and confirm it with a new, unfiltered export. That export should then be the starting listing for the repeated review.
