### Governance Review Summary

Status: Not Ready  
Overall Risk: High  
CAB Recommendation: Hold

**Why Hold:** A restart may be a reasonable change, and this one could be approved as designed once the missing information and the manager approval are supplied. If no pre-approved Standard change exists for this restart, the change is misclassified. In that case, treat this as a Reject and have it resubmitted under the correct type.

**Why High:** This is a production change with no recovery plan if the server does not come back healthy. No impact, monitoring, or tested validation is documented. The rating can be revisited once those gaps are closed.

### Key Findings

- **There is no recovery plan.** Rollback is marked "Not applicable" without a justification. A restart cannot be undone, but it can fail, so a contingency plan is required.
- **The validation does not test the stated problem.** The change is justified by peak-hour latency, but validation only confirms that the application is online. The application could pass this check and still be slow. A 10:00 PM check may also miss the problem, because it occurs at peak hours.
- **The cause of the latency is not stated.** Nothing shows why a restart is expected to help or whether the relief would last. Restarting may also clear diagnostic information that is needed to find the cause.
- **The Standard change type is not supported.** Standard normally means a pre-approved, repeatable, low-risk procedure. No template or pre-approval is referenced.
- **Approval is incomplete.** Manager approval is pending. The requester alone determined that security review is not required, and no policy basis or reviewer confirmation is given.
- **Impact and monitoring are missing.** The request does not say who will be affected, how long the outage will last, or who will watch the system afterward.

### Missing or Weak Areas

| Area | Issue | Required Fix |
|---|---|---|
| Change Summary | The server and application are not named. The business reason is stated, but latency figures and the affected users are not provided. | Name the server, application, and user groups. Attach latency data showing when the problem occurs and how severe it is. |
| Change Type | Standard is not supported by a referenced template or pre-approval. | Cite the approved Standard change, or reclassify and resubmit. |
| Implementation Plan | "Restart the app server" is one step. The owner, end time, expected downtime, dependencies, and pre-checks are not provided. | List the steps in order: capture diagnostics, notify users, drain or stop traffic if applicable, restart, check services, restore traffic. Add the owner, start and end times, and dependencies. |
| Validation Plan | "Back online" is not a measurable success criterion. No validator is named. | Define the health check, key transaction tests, and a latency target. Name the validator. Add a second check at the next peak period. |
| Rollback Plan | "Not applicable" has no justification or contingency. | Explain why rollback does not apply. Document what happens if the restart fails: the trigger, a time limit, the recovery steps or failover, the owner, and the escalation contact. |
| Risk / Impact | No risk level or impact is provided. | State the customer, operational, security, and compliance impact, the expected downtime, and mitigations. Check for conflicts with jobs running at 10:00 PM. |
| Monitoring Plan | None listed. | Name the dashboards and alerts to watch (latency, errors, CPU, memory), the person responsible, and the duration. Monitoring should run through the next peak period. |
| Approvals | Manager approval is pending. The security exemption is the requester's statement only. | Obtain manager approval after the plan is updated. Have Security or the change policy owner confirm the exemption. |
| Audit Readiness | The record would not show how the change was validated, who performed it, or what the outcome was. | Attach dated approvals, actual start and end times, validation results, before-and-after latency data, and the closure outcome. |

### Governance Note

**Governance Review**

- **Implementation Plan**: Incomplete. Single step only. Owner, end time, expected downtime, dependencies, and server name not provided.
- **Validation Plan**: Weak. Confirms availability only. Latency target, test steps, validator, and peak-hour check not provided.
- **Rollback Plan**: Marked "Not applicable" without justification. Contingency for a failed restart required.
- **Risk Summary**: High as submitted. Production change with no recovery plan and no impact statement. Cause of latency not stated. Standard change type not supported by a referenced template.
- **Monitoring Plan**: Not provided. Metrics, owner, and duration through the next peak period required.
- **Approval Status**: Manager approval pending. Security exemption stated by requester only and not confirmed.

Governance review completed. Not ready for CAB pending the items listed above.

### Recommended Next Action

**Requester:** Do not proceed with tonight's 10:00 PM window as submitted. Confirm whether a pre-approved Standard change covers this restart, complete the fixes above, and then send the updated request to the manager for approval. If the latency cannot wait, ask the change manager whether the emergency change process applies.
