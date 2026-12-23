# Routing Guide

## Find the First Review

| What the user has or asks | Skill |
|---|---|
| A change request to check for completeness or risk | `change-governance-review` |
| A CAB agenda, or a yes or no on a change that is due at CAB | `cab-readiness-check` |
| A change that was already deployed and needs a record review | `change-governance-review`. Skip `cab-readiness-check`. |
| An incident report, postmortem, or RCA | `rca-governance-analysis` |
| A request from an auditor | `audit-evidence-request` |
| Evidence that is collected and about to be sent | `control-evidence-quality-check` |
| A control to test, or sample results to document | `control-testing-workpaper` |
| An audit finding to write, plan, track, or close | `audit-finding-remediation` |
| An issue that needs a risk statement and rating | `risk-register-builder` |
| A user listing, access recertification, or duty conflict | `user-access-review` |
| A request to depart from a policy for a time | `policy-exception-review` |
| A policy, standard, or procedure to write or compare | `policy-writing-review` |
| Controls to match to a framework | `control-framework-mapping` |
| A vendor, SaaS tool, or integration | `third-party-risk-review` |
| An AI tool, model, or AI-assisted workflow | `ai-governance-intake-review` |
| Counts and trends for a period | `governance-metrics-summary` |
| A leadership update on specific issues | `executive-grc-summary` |

## Skills That Are Easy to Confuse

| Question | Use | Not |
|---|---|---|
| Is the change complete and safe? | `change-governance-review` | `cab-readiness-check`, which asks whether the board can decide |
| What does the auditor want? | `audit-evidence-request` | `control-evidence-quality-check`, which reviews evidence already collected |
| Is the evidence ready to send? | `control-evidence-quality-check` | `control-testing-workpaper`, which reaches a conclusion about the control |
| Did a control fail, and is it fixed? | `audit-finding-remediation` | `risk-register-builder`, which records the exposure that remains |
| Why did the incident happen? | `rca-governance-analysis` | `audit-finding-remediation`, which tracks the resulting finding |
| May we break the rule for now? | `policy-exception-review` | `policy-writing-review`, which changes the rule |
| May this person keep conflicting access? | `policy-exception-review` | `user-access-review`, which finds the conflict |
| Is a third-party AI tool acceptable? | `third-party-risk-review`, then `ai-governance-intake-review` | Either one alone |
| How is the program doing? | `governance-metrics-summary` | `executive-grc-summary`, which explains named issues |

## Default Sequence

Use this order when several reviews apply and the material does not suggest another. Enter at the first one that has a trigger, and skip those that have none. The routing rules in `SKILL.md` and the common paths below take priority over this order. For example, a leadership summary comes after the other reviews in the same request.

| Order | Skill | Trigger | Passes On |
|---:|---|---|---|
| 1 | `policy-writing-review` | No clear rule, or rules that conflict | The requirement that applies |
| 2 | `control-framework-mapping` | A new framework, or an unclear control scope | Controls, requirements, and gaps |
| 3 | `change-governance-review` | A change request | Plan, approval, and evidence gaps |
| 4 | `cab-readiness-check` | A change that awaits a CAB decision | Decision and conditions |
| 5 | `rca-governance-analysis` | An incident | Cause, detection gap, and corrective actions |
| 6 | `user-access-review` | A review period, a leaver, or a duty conflict | Access to remove, and review reliability |
| 7 | `audit-evidence-request` | An auditor's request | Evidence list, owners, and due date |
| 8 | `risk-register-builder` | A gap that leaves an exposure | Risk ID, ratings, owner, and due date |
| 9 | `executive-grc-summary` | A leadership decision or update | Decisions made and actions assigned |
| 10 | `policy-exception-review` | A rule that cannot be met for now | Conditions, controls, and end date |
| 11 | `third-party-risk-review` | A new or renewed vendor, or an integration | Vendor gaps and residual risk |
| 12 | `control-evidence-quality-check` | Evidence that is ready to send | Evidence gaps and submission status |
| 13 | `control-testing-workpaper` | A control that needs a conclusion | Exceptions and conclusion |
| 14 | `audit-finding-remediation` | A failed control or an issued finding | Finding, action plan, and closure status |
| 15 | `governance-metrics-summary` | The end of a reporting period | Trends and overdue items |
| 16 | `ai-governance-intake-review` | A proposed AI use | AI-specific gaps and guardrails |

## Loops Back

The sequence is not a straight line. Return to an earlier review when:

- A finding or vendor gap leaves an exposure: go to `risk-register-builder`.
- An action plan changes a system: go to `change-governance-review`.
- The same exception is requested again and again: go to `policy-writing-review`.
- A finding is fixed: repeat `control-testing-workpaper`, then close it in `audit-finding-remediation`.
- An access conflict must stay for now: go to `policy-exception-review`.
- A material fact changes after a leadership summary: update `executive-grc-summary`.

## Common Paths

| Situation | Path |
|---|---|
| New production change | change review, then CAB readiness |
| Failed change that caused an incident | change review of the record, then RCA, then risk entry, then leadership summary |
| Audit request | evidence request, then evidence quality check |
| Control test with exceptions | control test, then finding, then risk entry if exposure remains |
| Periodic access review | access review, then exception for conflicts that stay, then evidence quality check |
| New framework | framework mapping, then policy changes for gaps, then control test |
| Third-party AI tool | new connection block, then vendor review, then AI intake |
