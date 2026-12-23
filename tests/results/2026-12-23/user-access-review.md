**No, this review is not ready for your auditor as proof that the control worked.** It left out 35 active accounts, the reviewer approved their own access, and one removal did not take effect. Fix the three urgent items now, then repeat the review with an independent reviewer.

### Review Summary

System: Member Records Portal  
Listing Date and Source: July 1, 2026, exported by the portal administrator with the filter User Type = Employee  
Accounts in Scope: 347 (312 listed and 35 left out)  
Review Result: **Not Reliable**  
Urgent Items:

1. **p.sato** is still active as Records Admin on October 15, although the removal ticket closed on September 29.
2. **m.keller** holds both Developer and Production Deploy, which could allow untested production changes.
3. **t.brandt** holds both Records Admin and Audit Log Admin, which could allow activity to be hidden. t.brandt also ran the export and performed the review.

Primary Reason: The population was incomplete, and one administrator exported it, reviewed it, and approved their own access. These problems could affect any account, not only those named.

**Decision count:** Keep 0 + Change 2 + Remove 3 + Investigate 342 = 347. Two of the three removals are complete.

### Population Check

| Check | Result | Gap |
|---|---|---|
| Source, date, and count | Export dated July 1, 312 accounts | The extractor was also the reviewer. |
| All account types | **Failed.** Only User Type = Employee was included. | Contractor, vendor, service, shared, and other administrator accounts may be missing. |
| Count matches the system total | **Failed.** 312 listed against 347 active on the dashboard. | 35 accounts (about 10%) were not reviewed. Their types are not known. |
| Current people list | Not provided | No comparison with an HR roster or a contractor list, so leavers cannot be ruled out. |
| Listing was current | **Weak.** The review finished 89 days after the export. | Accounts added and roles changed after July 1 were not covered. |

### Account Decisions

These are recommendations. The system owner or the person's manager decides.

| Account | Current Access | Issue | Recommendation | Decision Owner |
|---|---|---|---|---|
| p.sato | Records Admin, active October 15 | **Urgent.** Still active 16 days after the removal ticket closed. | **Remove.** Disable now, confirm with a new listing, and check for use after September 29. | Portal system owner |
| m.keller | Developer, Production Deploy | **Urgent.** Conflicting duties, with no compensating control provided. | **Change.** Remove one role; Production Deploy is suggested. | m.keller's manager and the portal system owner |
| t.brandt | Records Admin, Audit Log Admin | **Urgent.** Conflicting duties and self-approved access. | **Change.** Move Audit Log Admin to someone independent. | t.brandt's manager and the portal system owner |
| k.ito | None. Not in the October 15 export. | Marked for removal. | **Remove: complete.** Record the removal date and who did it. | Portal system owner |
| r.dunn | None. Not in the October 15 export. | Marked for removal. | **Remove: complete.** Record the removal date and who did it. | Portal system owner |
| 307 other approved accounts | Not provided | Approved in a review that cannot be relied on. | **Investigate** until an independent review confirms them. | Each person's manager or the portal system owner |
| 35 accounts left out of the listing | Not provided | Never reviewed. | **Investigate.** Identify the type and owner of each. Ask the portal system owner. | Portal system owner |

### Segregation of Duties Conflicts

A conflict shows what is possible. It does not show that anyone misused access. No conflict rules were provided, so this uses common starting points.

| Person or Role | Conflicting Access | What Could Go Wrong | Fix or Compensating Control |
|---|---|---|---|
| m.keller | Developer and Production Deploy | Untested or unauthorized code reaches production. | Remove one role. If both must remain, use a pipeline that blocks unreviewed code, plus an independent review of deployments. |
| t.brandt | Records Admin and Audit Log Admin | Records could be changed and the log of it altered. | Remove Audit Log Admin. If it must remain, send logs to a store t.brandt cannot change, with review by someone else. |
| t.brandt | Portal administrator and access reviewer | Wrong access, including their own, could go unnoticed. | Assign a reviewer who does not administer the portal. |

A compensating control counts only if it is running now, leaves a record, and is performed by someone without the conflicting access. Only these accounts' roles were provided, so conflicts in the other accounts, and across other systems, are unchecked.

### Review Quality and Follow-Through

- **Independence:** t.brandt reviewed and approved their own access.
- **Timing:** 312 decisions between 16:02 and 16:09 is about 1.3 seconds each. This suggests approval without review, unless decisions were made earlier and only entered then.
- **Conflicts missed:** Two conflicting role combinations were approved with no recorded reason.
- **Blank decisions:** None among the 312 listed (309 + 3). The 35 accounts left out have no decision.
- **Removals:** Two of three are confirmed by the October 15 export. The ticket was closed although p.sato's access was not removed, or was later restored.
- **Removal time:** Removal dates and the policy limit were not provided, so timeliness cannot be judged.

### Questions to Resolve

1. **Portal system owner:** What are the 35 accounts, and who owns each one?
2. **Whoever closed the ticket:** Was p.sato ever removed, and if so, who restored the account and why? Has it been used since September 29?
3. **Portal system owner:** Is there a working compensating control for m.keller or t.brandt? If so, the "Change" recommendation could be reconsidered.
4. **t.brandt:** Is there any record of decisions made before 16:02 on September 28? This would address the timing problem, but not the self-review or the missing accounts.
5. **Whoever ran the October 15 export:** Did it use a filter? If so, k.ito and r.dunn need to be confirmed again.

### Review Record Note

> The Q3 2026 access review of the Member Records Portal was assessed as **Not Reliable**. The July 1 export included 312 of 347 active accounts because it was filtered to employees. The reviewer, t.brandt, administers the portal and approved their own access. All 312 decisions were recorded in seven minutes. Of three removals, k.ito and r.dunn are absent from the October 15 export, and p.sato remains active as Records Admin although the ticket closed on September 29. Conflicting roles were approved for t.brandt and m.keller. Recommended decisions: Keep 0, Change 2, Remove 3 (2 complete), Investigate 342. A new review with a full population and an independent reviewer is required.

### Recommended Next Action

The portal system owner should have p.sato's account disabled today and confirm it with a new, unfiltered listing. That listing can then be the starting point for an independent review of all accounts, including both role conflicts.

Keep the original Q3 record unchanged. If the auditor asks for it, provide it with this assessment, and date the new review when it is actually performed.
