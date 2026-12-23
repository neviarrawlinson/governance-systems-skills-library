### Governance Decision Summary

Status: Not Ready
Overall Risk: High
Recommended Decision: Reject

The exception cannot be approved as designed. The requester would accept their own risk, the compensating control does not replace MFA, and a third 12-month renewal with no committed fix makes this a permanent exception in practice. Rejecting it does not remove the exposure: the server still has an administrator account without MFA, so interim containment is needed now.

### Key Findings

- **Self-approval of risk.** The Warehouse IT lead is both the requester and the proposed approver of residual risk. No independent risk owner or security review is identified.
- **The compensating control does not address the risk.** A 16-character password changed yearly is still a single factor. It does not help if the password is phished, captured, reused, or shared, which are the threats MFA is meant to stop.
- **The shared account adds a second problem.** Actions cannot be traced to a person, and access cannot be cleanly removed when someone leaves. The request does not say who knows the password or whether the account complies with other access policies.
- **Exposure is broad.** The server is reachable from the corporate network and the vendor VPN, so one compromised workstation or vendor connection could be enough to use the credential.
- **There is no real remediation plan.** "Vendor may add MFA support in a future version" has no commitment, date, or owner. The request does not show what the earlier exception periods achieved.
- **The justification is only partly sufficient.** Lack of MFA support in the application explains why MFA cannot be enabled there. It does not explain why MFA cannot be enforced in front of it, for example at a jump host, VPN, or privileged access tool.

### Missing or Weak Areas

No owners were named in the request. The last column gives suggested roles to confirm.

| Area | Issue | Required Fix | Owner / Reviewer |
|---|---|---|---|
| Risk acceptance (blocker) | Requester approves their own risk | Name an independent risk owner with authority to accept High risk | Warehouse business leadership; Security to review |
| Compensating controls (blocker) | Password strength does not offset missing MFA | Enforce MFA in front of the server and restrict network paths to it | Warehouse IT lead; Security / Infrastructure |
| Remediation (blocker) | No committed route back to compliance | Dated plan to upgrade, replace, isolate, or retire the software | Warehouse IT lead; system's business owner |
| Duration (blocker) | Third renewal, another 12 months | Short, fixed term tied to milestones, with no automatic renewal | Security / Governance |
| Accountability (blocker) | Shared administrator account | Named accounts, or vaulted credentials with individual check-out | Warehouse IT lead; Identity and access team |
| Monitoring (blocker) | No logging, alerting, or review described | Log and alert on administrator logins; set a review schedule | Security Operations |
| Vendor access | Purpose and controls of the vendor VPN path are not stated | Confirm need; disable by default or require MFA and time-limited access | Warehouse IT lead; vendor manager |
| Risk impact | No statement of data held, connected systems, or operational effect of compromise | Add an impact statement, including downstream systems | Warehouse IT lead; business owner |
| Audit record | Prior approvals, exact expiry date, and exception ID not provided | Attach the exception history | Warehouse IT lead; Governance |

### Governance Notes

**Record for Jira / Confluence**

- **Requirement excepted:** MFA for all administrative access.
- **Scope:** Shared administrator account, warehouse scheduling server.
- **Requested term:** 12 months; third renewal. Exact dates not provided.
- **Decision recommended:** Reject as designed. Overall risk High.
- **Basis:** Requester would accept their own risk; the password control does not mitigate single-factor compromise; no committed remediation after repeated renewals.
- **Rating rationale:** Administrative privilege, single-factor shared credential, reachable from two networks, no monitoring described. Reassess as Critical if the server holds sensitive data, provides a path to other critical systems, or its loss would stop warehouse operations.
- **Residual risk acceptance:** None on record from an independent authority.

**A resubmission needs:**

1. MFA enforced at an access point in front of the server, or a documented technical reason why this is not possible plus an equivalent safeguard.
2. Access restricted to that access point, with direct corporate network and vendor VPN access to administration closed.
3. Individual accountability for each administrator session, with logging and alerting.
4. A dated, funded remediation plan with an owner.
5. A short term. Suggested maximum: 90 days, subject to your policy.
6. Residual risk accepted by someone independent of the requester.

**Approval path for a resubmission:** Warehouse IT lead submits; Security reviews controls; an independent business risk owner accepts residual risk; Compliance is consulted if the server falls within an audit or regulatory scope. Because of the repeated renewals, executive visibility is recommended. Confirm this path against your exception policy, which was not provided.

**Audit position:** The current record would be difficult to defend. It shows what was excepted and why, but not independent approval, monitoring, or progress toward compliance.

### Required Follow-Up Actions

1. **Contain the exposure now.** Restrict administrative access to the server, disable the vendor VPN path when not in use, change the shared password, and turn on login monitoring. Coordinate timing with warehouse operations.
2. **Confirm the current exception's expiry date.** If it has lapsed, record the server as non-compliant and escalate the open risk to Security and the business owner.
3. **Assign an independent risk owner** for the server and the residual risk.
4. **Assess MFA in front of the application** using a jump host, VPN, or privileged access tool.
5. **Get a written vendor position on MFA**, including version and date, and compare it with replacement or isolation.

### Questions for the Requester

1. When does the current exception expire, and who approved it and the earlier renewals?
2. Can MFA be enforced on a jump host, VPN, or privileged access tool in front of the server? If not, what prevents it?
3. Who knows the shared password, including vendor staff, and why are individual accounts not used?
4. What data does the server hold, what does it connect to, and what happens to warehouse operations if it is compromised or unavailable?
5. What administrator logging exists today, and who reviews it?
6. Has the vendor given a written MFA commitment, and has replacement been costed?
