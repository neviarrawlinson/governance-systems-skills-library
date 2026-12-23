# Sample Output: Policy Writing and Review

### Policy Summary

Document: Remote Access Policy, version 2.0  
Mode: Review  
Status: Not Ready  
Primary Reason: Sections 2 and 3 contradict each other, and vendor accounts already break the policy.

### Key Findings

- Section 2 allows no exceptions, but section 3 describes one and section 7 allows them.
- Vendor remote access without multi-factor authentication is a security gap, not only a wording problem.
- Section 5 conflicts with the access standard. 24 hours and one business day differ over weekends and holidays.
- Sections 4 and 6 cannot be tested, because they give no value or frequency.
- Section 1 uses "should", so using the VPN is optional as written.
- IT owns the policy, performs the controls, and approves the exceptions, with no independent check.

### Conflicts and Untestable Requirements

| Section | Current Text | Problem | Replacement Text |
|---|---|---|---|
| 1 | Employees should use the VPN | Optional, and leaves out contractors | "Everyone who connects to internal systems remotely must use the company VPN." |
| 2 and 3 | MFA without exception, but vendors use a password only | Contradiction | See Policy Text |
| 4 | An appropriate period | Not testable | "Remote sessions must end after [number] minutes without activity." |
| 5 | Within 24 hours when someone leaves | Conflicts with the access standard, and has no start point | "IT must remove remote access within [24 hours or one business day] of the person's last working time." |
| 6 | Regularly | Not testable, and no record | "IT must review remote access logs every [frequency] and record the review in [system]." |
| 7 | Approved by IT | IT approves exceptions to its own controls | See Policy Text |

### Governance Gaps

| Item | Status | Required Fix |
|---|---|---|
| Owner | A team, not a person or job title | Name one accountable role |
| Effective date | Not provided | Add the date |
| Next review date | Says "annually", with no date | Add the date |
| Scope | Not provided | State the people, systems, and devices covered |
| Exceptions | No end date or record | Add both |
| Version history | Not provided | Record what changed since the last version |

### Policy Text

**2. Multi-factor authentication**

2.1 All remote access must use multi-factor authentication. This includes employees, contractors, and vendors.

2.2 A system that cannot support multi-factor authentication must not be reached remotely unless an exception is approved under section 7.

**3. Vendor access**

3.1 Vendors must connect through [an access gateway that supports multi-factor authentication].

3.2 Each vendor user must have an individual account that is turned on only for approved work.

**7. Exceptions**

7.1 The requester must record the reason, the risk, the compensating controls, and an end date in [system].

7.2 [Role outside IT operations] must approve each exception before it takes effect.

7.3 An exception must not last longer than [number] days without a new review.

### Decisions for the Policy Owner

1. **Vendor access:** Move vendors behind a gateway with multi-factor authentication, or approve a short exception until this is done. Recommended: the gateway, with an exception that has an end date in the meantime.
2. **Leaver removal time:** 24 hours or one business day. Recommended: 24 hours for remote access, with the access standard updated to match, if IT can cover weekends.
3. **Session timeout:** Suggested value: 15 minutes. Check it against current VPN settings.
4. **Log review frequency:** Suggested value: monthly. Confirm that IT can sustain it.
5. **Exception approver:** Recommended: the head of security or risk, if that role is separate from IT operations.

### Recommended Next Action

The policy owner should settle vendor access first, because approving the policy as written would put the organization out of compliance on the first day.
