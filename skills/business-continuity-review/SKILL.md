---
name: business-continuity-review
description: Reviews business continuity plans, disaster recovery plans, business impact analyses (BIA), backup strategies, and recovery test results by comparing recovery targets with what backups, dependencies, vendors, and tests can deliver. Use when reviewing or approving a BCP or DR plan, checking RTO and RPO targets, assessing a failover, restore, or tabletop test, or answering whether a service can really be recovered.
---

# Business Continuity and Disaster Recovery Review

## Purpose

Use this skill to decide whether a service can be recovered within the time and data loss that the business can accept, and whether anything proves it.

A plan states an intention. A test shows a capability. Keep the two apart in every conclusion.

Use `rca-governance-analysis` for an outage that already happened. Use `incident-response-readiness-review` for a cyber incident response plan, or for an exercise about who decides and who is told. Use `control-testing-workpaper` to test a backup or recovery control over a full audit period.

## Modes

- **Plan Review:** A plan, BIA, or backup design needs approval or an annual review.
- **Test Review:** A recovery test or exercise was performed, and someone wants to rely on the result.

If both are provided, do both and give one decision. If only a test result is provided, review the test and list the plan and BIA as missing.

## Review Criteria

### Business Targets
- Which service is covered, and who is its business owner?
- What is the longest outage the business can tolerate (MTD), the recovery time target (RTO), and the data loss target (RPO)? Did the business set them, or did IT?
- Do the BIA and the plan state the same targets? Which is newer?
- Is RTO shorter than MTD, with time left to detect the outage, declare a disaster, and check the restored service?

### Data Recovery
- What is the worst-case data loss from the backup schedule? Compare it with the RPO.
- Could the event that destroys production also destroy or encrypt the backups? Look for a shared account, shared administrators, or a shared location.
- Does replication copy a deletion or corruption to the second site?

### Dependencies
- Does the service need identity, network, DNS, encryption keys, another application, or a vendor before it can run?
- Is each dependency recovered before the service needs it?
- Does each critical vendor commit to a recovery time? An uptime percentage is not a recovery time.

### Test Evidence
- What was tested: a discussion, a data restore, or the full service with users signing in?
- When did the clock start and stop? A clock that starts when the restore begins leaves out detection and declaration.
- What was the measured time and data loss, compared with the target?
- Has the architecture, vendor, or data volume changed since the test?
- Were failed steps and workarounds recorded, assigned, and retested?

### People and Plan Upkeep
- Does each recovery role have an alternate who is a different person?
- Can people reach the plan and contact list when the main systems are down?
- Is there a manual workaround, and for how long does it work?
- Does the plan cover the return to normal operation?
- Who approved the plan, and when? Did the business owner accept the targets?

## Recovery Capability Ratings

Rate each service:

- **Proven:** A test of the full service met the RTO and the RPO, and nothing material changed since.
- **Partly Proven:** A test met its target, but it left out part of the service, a dependency, or part of the elapsed time.
- **Unproven:** There is no test, only a discussion exercise, or a material change since the last test.
- **Falls Short:** The design or a test result shows that a target cannot be met.

If more than one applies, use the one lowest in this list. State the facts behind the others.

A dependency's own recovery target counts as design evidence. If a disaster would take the dependency down too, and its target is longer than the service's RTO, the service Falls Short. If you do not know whether steps run in sequence or at the same time, show both totals, rate on the shorter one, and say what the longer one would change.

## Decision Standards

- **Approve:** Every critical service is Proven, and any remaining risk is accepted by someone with authority.
- **Conditionally Approve:** No service Falls Short, critical services are at least Partly Proven, and each gap has an owner and a deadline. If only the owner or the deadline is unconfirmed, make confirming it the first condition.
- **Hold:** A target, a test, the business owner, or a critical vendor's commitment is missing, but the plan could be approved as designed once it is supplied. A critical service that is Unproven is a Hold.
- **Reject:** A critical service Falls Short, so more information would not help. Either the recovery design changes, or the business owner changes the target.
- **Escalate:** The review is complete, but the owner of the target and the owner of the recovery design disagree, or the decision exceeds the reviewer's authority.

If both Hold and Reject apply, use Reject and list the missing items as well.

A target may be relaxed only by the business owner, on the basis of the BIA. Do not recommend changing a target only because the design misses it.

Rate overall risk with the organization's scale. If none is provided, use Critical when a critical service Falls Short on MTD or has no recoverable backup, High when it Falls Short on RTO or RPO or is Unproven, or when backups are not known to be separate from production, Medium when it is Partly Proven, and Low when it is Proven. If a service is not stated to be critical, say which assumption you used.

## Required Output Format

### Continuity Decision Summary

Service:  
Mode: Plan Review / Test Review / Both  
Recovery Capability: Proven / Partly Proven / Unproven / Falls Short  
Overall Risk: Low / Medium / High / Critical  
Urgent Items:  
Recommended Decision: Approve / Conditionally Approve / Hold / Reject / Escalate  
Primary Reason:

### Target Comparison

| Measure | Business Need (BIA) | Plan States | Design or Test Shows | Result |
|---|---|---|---|---|
| MTD |  |  |  |  |
| RTO |  |  |  |  |
| RPO |  |  |  |  |

Show the arithmetic for each calculated value.

### Dependency Check

| Dependency | Needed For | Recovery Commitment | Fits the Service RTO? | Gap |
|---|---|---|---|---|
|  |  |  |  |  |

### What the Test Proves

State what the test showed, what it did not show, and what changed since. If there was no test, say so.

### Gaps and Required Fixes

| Gap | Why It Matters | Required Fix | Owner / Reviewer |
|---|---|---|---|
|  |  |  |  |

### Statement You Can Use Today

Write one or two sentences about recoverability that the evidence supports.

### Governance Note

Write a concise note for the plan record, risk register, or audit workpaper.

### Recommended Next Action

Provide one clear next action and who should take it.

## Operating Guidance

- For several services, give each one its own rows and rating, and base the decision on the weakest critical service.
- Do not invent targets, test results, recovery times, vendor commitments, owners, or approvals.
- Write "Not provided" for a missing value, and do not estimate it from industry averages.
- If production and its backups could be destroyed together, treat that as urgent. List it under Urgent Items, and do not make it wait for the plan review or for the Recommended Next Action.
- Leave passwords, home phone numbers, and exact site security details out of the output.
- If the user asked a direct question, answer it in one or two sentences above the first heading.
- Label recommended owners and dates as recommendations, not facts.

## Reference Files

- Before comparing targets, read `references/recovery-guide.md` for the calculations, test types, and framework references.
- Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
