# Sample Output: User Access Review and Segregation of Duties

### Review Summary

System: LedgerPoint  
Listing Date and Source: September 1, 2026, exported from LedgerPoint  
Accounts in Scope: 7 (Keep 3, Change 1, Remove 2, Investigate 1)  
Review Result: Not Assessed. This is a check before the review starts.  
Urgent Items: `e.novak` is active and was used after the person left. `c.lind` can create a vendor, enter an invoice, and approve its payment.  
Primary Reason: Two accounts need action now, and should not wait for the review.

### Population Check

| Check | Result | Gap |
|---|---|---|
| Source and date | Provided | None |
| Count | 7 accounts listed, which matches the stated count | Not compared with the user count shown in LedgerPoint |
| Account types | Employee and service accounts present | Not confirmed that contractor, disabled, and vendor support accounts were included |
| People list | Job information provided | Source and date: Not provided |

### Account Decisions

| Account | Current Access | Issue | Recommendation | Decision Owner |
|---|---|---|---|---|
| e.novak | Invoice Entry | Left on July 17, but last login was August 4 | Remove now, and look into the login | LedgerPoint owner and Security |
| c.lind | Invoice Entry, Vendor Maintenance, Payment Approval | Holds a full set of conflicting duties | Change: keep Invoice Entry only, unless the owner confirms another need | AP supervisor |
| d.farah | Payment Approval | Moved to Sales in May, and has not logged in since April 30 | Remove | LedgerPoint owner |
| svc_import | System Administrator | No owner or purpose listed, and administrator access may be more than an import needs | Investigate | f.reyes, to identify the owner |

Keep: `a.moreno`, `b.osei`, and `f.reyes`. The access matches the listed job, subject to the reviewer's decision.

### Segregation of Duties Conflicts

| Person or Role | Conflicting Access | What Could Go Wrong | Fix or Compensating Control |
|---|---|---|---|
| c.lind | Vendor Maintenance with Payment Approval | Payment to a false vendor | Remove Vendor Maintenance and Payment Approval. Until then, have someone else review vendor changes and payments. |
| c.lind | Invoice Entry with Payment Approval | False or duplicate payment | Same as above |

This shows what the access allows. It does not show that any improper payment was made. The listing does not say whether System Administrator can also enter or approve payments, so confirm this for `f.reyes` and `svc_import`.

### Review Quality and Follow-Through

- No review has been performed yet, so there are no decisions or removals to check.
- The AP supervisor should not review `b.osei`, because that is their own account. Assign it to someone else.
- `f.reyes` should not be the only person to confirm the review of administrator access.

### Questions to Resolve

1. What did `e.novak` do in LedgerPoint after July 17, and who used the account?
2. Who owns `svc_import`, and which access does it need?
3. If Vendor Maintenance is removed from `c.lind`, who will maintain vendors? No other listed account holds that role.
4. Did `c.lind` approve payments to vendors that they created or changed?

### Review Record Note

The LedgerPoint listing dated September 1, 2026 was checked before the access review. 7 accounts were in scope: 3 to keep, 1 to change, 2 to remove, and 1 to investigate. One leaver account was used 18 days after the person's last day and was referred for immediate removal and follow-up. One account holds vendor, invoice, and payment approval access. Removal has not been confirmed.

### Recommended Next Action

The LedgerPoint owner should ask for `e.novak` to be disabled today, and ask Security to check its activity after July 17.
