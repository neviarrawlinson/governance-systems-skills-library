# Routing Guide

## Find the First Review

| What the user has or asks | Skill |
|---|---|
| A change request to check for completeness or risk | `change-governance-review` |
| A CAB agenda, or a yes or no on a change that is due at CAB | `cab-readiness-check` |
| A change that was already deployed and needs a record review | `change-governance-review`. Skip `cab-readiness-check`. |
| An incident report, postmortem, or RCA | `rca-governance-analysis` |
| An incident that may have exposed data, or a question about who must be told | `breach-notification-assessment` |
| Scan results, overdue patches, or a patch compliance figure | `vulnerability-management-review` |
| A request from an auditor | `audit-evidence-request` |
| Evidence that is collected and about to be sent | `control-evidence-quality-check` |
| A control to test, or sample results to document | `control-testing-workpaper` |
| A failed control that needs a SOX or SOC 2 severity | `control-deficiency-evaluation` |
| An audit plan, or one audit to scope | `internal-audit-planning` |
| An audit finding to write, plan, track, or close | `audit-finding-remediation` |
| An issue that needs a risk statement and rating | `risk-register-builder` |
| A user listing, access recertification, or duty conflict | `user-access-review` |
| A request to depart from a policy for a time | `policy-exception-review` |
| A policy, standard, or procedure to write or compare | `policy-writing-review` |
| Controls to match to a framework | `control-framework-mapping` |
| A new or changed law, rule, standard, or regulator guidance | `regulatory-change-assessment` |
| A continuity or recovery plan, a BIA, or a recovery test | `business-continuity-review` |
| A new or changed use of personal data, or a PIA or DPIA to check | `privacy-impact-assessment` |
| A questionnaire that a customer, partner, or insurer sent to you | `security-questionnaire-response` |
| A vendor, SaaS tool, or integration | `third-party-risk-review` |
| An AI tool, model, or AI-assisted workflow | `ai-governance-intake-review` |
| An approved vendor that is due for review or renewal, or a new SOC report from one | `vendor-monitoring-review` |
| A contract, DPA, or BAA with a vendor | `vendor-contract-security-review` |
| An AI system that affects people, money, safety, or rights, or that acts on its own | `ai-governance-intake-review` for a new request, then `ai-risk-assessment` |
| A system or project before a decision, with the question "what could go wrong?" | `risk-assessment` |
| Data to label, a retention schedule, or old records to delete | `data-classification-retention-review` |
| An asset inventory or CMDB, a claim that it is complete, or unknown devices | `asset-inventory-review` |
| Training completion, phishing test results, or a training plan | `security-awareness-training-review` |
| A paper or deck for a board or board committee | `board-risk-reporting` |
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
| Is personal data used fairly, and what could harm people? | `privacy-impact-assessment` | `third-party-risk-review`, which judges the vendor, or `ai-governance-intake-review`, which judges the AI use |
| What do we answer to a customer's questionnaire? | `security-questionnaire-response` | `third-party-risk-review`, which judges answers from your vendors |
| Can the service be recovered? | `business-continuity-review` | `rca-governance-analysis`, which explains an outage that happened |
| Did the backup control operate all year? | `control-testing-workpaper` | `business-continuity-review`, which asks whether recovery would work |
| Who must be told about the incident, and by when? | `breach-notification-assessment` | `rca-governance-analysis`, which explains the cause and takes longer |
| How serious is the failed control for SOX or SOC 2? | `control-deficiency-evaluation` | `audit-finding-remediation`, which writes and tracks the finding |
| What should we audit, and what will we leave out? | `internal-audit-planning` | `control-testing-workpaper`, which tests one control |
| What do we patch first, and is the figure true? | `vulnerability-management-review` | `governance-metrics-summary`, which reports figures and does not verify them |
| Does a new rule apply to us, and when? | `regulatory-change-assessment` | `control-framework-mapping`, which maps controls to a framework you already follow |
| What could go wrong with this system or project? | `risk-assessment` | `risk-register-builder`, which records one known issue |
| Is this AI system safe enough? | `ai-risk-assessment` | `ai-governance-intake-review`, which checks whether the request is complete |
| Should we keep this vendor? | `vendor-monitoring-review` | `third-party-risk-review`, which decides on a new vendor |
| Does the contract protect us? | `vendor-contract-security-review` | `third-party-risk-review`, which judges the vendor's controls |
| May we delete this data? | `data-classification-retention-review` | `privacy-impact-assessment`, which judges how data is used |
| Do we know what we have? | `asset-inventory-review` | `vulnerability-management-review`, which ranks and verifies fixes on known assets |
| Does our training work? | `security-awareness-training-review` | `control-testing-workpaper`, which tests whether the training control operated |
| What do we tell the board? | `board-risk-reporting` | `executive-grc-summary`, which updates management |
| How is the program doing? | `governance-metrics-summary` | `executive-grc-summary`, which explains named issues |

## Default Sequence

Use this order when several reviews apply and the material does not suggest another. Enter at the first one that has a trigger, and skip those that have none. The routing rules in `SKILL.md` and the common paths below take priority over this order. For example, a leadership summary comes after the other reviews in the same request.

| Order | Skill | Trigger | Passes On |
|---:|---|---|---|
| 1 | `regulatory-change-assessment` | A new or changed rule | Duties, dates, and gaps |
| 2 | `policy-writing-review` | No clear rule, or rules that conflict | The requirement that applies |
| 3 | `control-framework-mapping` | A new framework, or an unclear control scope | Controls, requirements, and gaps |
| 4 | `asset-inventory-review` | An asset list that another review relies on, or unknown assets | Coverage, missing assets, and what the list can support |
| 5 | `internal-audit-planning` | An audit plan or a new audit | Scope, exclusions, and resources |
| 6 | `data-classification-retention-review` | Data to label, keep, or destroy | Levels, periods, holds, and what may go |
| 7 | `risk-assessment` | A decision about a system or project | Rated risks, and what must be treated first |
| 8 | `change-governance-review` | A change request | Plan, approval, and evidence gaps |
| 9 | `cab-readiness-check` | A change that awaits a CAB decision | Decision and conditions |
| 10 | `breach-notification-assessment` | An incident that may have exposed data or disrupted a regulated service | Notices, deadlines, and facts needed |
| 11 | `rca-governance-analysis` | An incident | Cause, detection gap, and corrective actions |
| 12 | `vulnerability-management-review` | Scan results, a patch figure, or an incident that used a known weakness | Ranked fixes, true status, and overdue items |
| 13 | `business-continuity-review` | A recovery plan or test, or an outage that recovery did not handle | Recovery rating, and gaps against the targets |
| 14 | `user-access-review` | A review period, a leaver, or a duty conflict | Access to remove, and review reliability |
| 15 | `security-awareness-training-review` | Training or phishing results, a training plan, or a fraud that began with a message | True completion, untrained roles, and claims that can be used |
| 16 | `audit-evidence-request` | An auditor's request | Evidence list, owners, and due date |
| 17 | `risk-register-builder` | A gap that leaves an exposure | Risk ID, ratings, owner, and due date |
| 18 | `executive-grc-summary` | A leadership decision or update | Decisions made and actions assigned |
| 19 | `policy-exception-review` | A rule that cannot be met for now | Conditions, controls, and end date |
| 20 | `privacy-impact-assessment` | Personal data collected, reused, or shared in a new way | Required changes, and residual risk to people |
| 21 | `third-party-risk-review` | A new or renewed vendor, or an integration | Vendor gaps and residual risk |
| 22 | `vendor-contract-security-review` | A contract to sign, change, or renew | Missing terms and wording |
| 23 | `vendor-monitoring-review` | An approved vendor, a renewal, or a new report | Changes since approval, open issues, and notice dates |
| 24 | `control-evidence-quality-check` | Evidence that is ready to send | Evidence gaps and submission status |
| 25 | `control-testing-workpaper` | A control that needs a conclusion | Exceptions and conclusion |
| 26 | `control-deficiency-evaluation` | A failed control with a SOX or SOC 2 effect | Severity, and who must be told |
| 27 | `audit-finding-remediation` | A failed control or an issued finding | Finding, action plan, and closure status |
| 28 | `security-questionnaire-response` | A questionnaire from outside | Answers that are safe to send, and internal gaps |
| 29 | `governance-metrics-summary` | The end of a reporting period | Trends and overdue items |
| 30 | `board-risk-reporting` | A paper for a board or committee | Decisions made, risks accepted, and new commitments |
| 31 | `ai-governance-intake-review` | A proposed AI use | AI-specific gaps and guardrails |
| 32 | `ai-risk-assessment` | An AI use with a high impact, or an agent that acts alone | Evidence gaps, impacts on people, and stop conditions |

## Loops Back

The sequence is not a straight line. Return to an earlier review when:

- A finding or vendor gap leaves an exposure: go to `risk-register-builder`.
- An action plan changes a system: go to `change-governance-review`.
- The same exception is requested again and again: go to `policy-writing-review`.
- A finding is fixed: repeat `control-testing-workpaper`, then close it in `audit-finding-remediation`.
- An access conflict must stay for now: go to `policy-exception-review`.
- An RCA shows that recovery was slow or lost data: go to `business-continuity-review`.
- A recovery target cannot be met: go to `risk-register-builder`, and to `change-governance-review` when the fix changes a system.
- A questionnaire answer exposes a gap with no record: go to `audit-finding-remediation`.
- An RCA or forensic report changes the facts about exposed data: repeat `breach-notification-assessment`.
- An unpatched weakness must stay for now: go to `policy-exception-review`, and to `risk-register-builder`.
- A new rule needs a new requirement: go to `policy-writing-review`.
- A severe control failure, or a high risk with no coverage, changes the audit plan: go to `internal-audit-planning`.
- A risk assessment finds a risk above appetite: go to `risk-register-builder` for each one.
- A vendor's use grows beyond its approval: go to `third-party-risk-review`.
- A vendor incident may have exposed your data: go to `breach-notification-assessment`.
- Monitoring shows that a contract term is weak: go to `vendor-contract-security-review` before the renewal.
- An AI model, its vendor, or its use changes: repeat `ai-risk-assessment`.
- Data must be kept past its period for now: go to `policy-exception-review`.
- A project changes after its privacy assessment: repeat `privacy-impact-assessment`.
- Unlisted assets are found: go to `vulnerability-management-review` for their patch state, and correct any figure that left them out.
- A listed device that held sensitive data cannot be found: go to `breach-notification-assessment`.
- Training did not cover a role that caused a loss: go to `rca-governance-analysis` for the process control as well.
- The board sets or changes its risk limit: repeat `risk-assessment` or update `risk-register-builder` for risks near the limit.
- A material fact changes after a leadership summary or a board paper: update `executive-grc-summary` or `board-risk-reporting`.

## Common Paths

| Situation | Path |
|---|---|
| New production change | change review, then CAB readiness |
| Failed change that caused an incident | change review of the record, then RCA, then risk entry, then leadership summary |
| Audit request | evidence request, then evidence quality check |
| Control test with exceptions | control test, then finding, then risk entry if exposure remains |
| Failed control over financial reporting | control test if not finished, then deficiency evaluation, then finding and leadership summary |
| Periodic access review | access review, then exception for conflicts that stay, then evidence quality check |
| New framework | framework mapping, then policy changes for gaps, then control test |
| New law or rule | regulatory change assessment, then policy changes and control mapping for the gaps |
| Annual audit plan | current findings and risk ratings, then audit planning |
| Third-party AI tool | new connection block, then vendor review, then AI intake. Add a privacy assessment in parallel if it uses personal data. Add an AI risk assessment after intake if the impact is high or it acts alone. |
| New vendor with a contract to sign | new connection block, then vendor review and contract review in parallel, then signature |
| Vendor renewal | vendor monitoring before the notice date, then contract review if terms must change |
| New system or migration | risk assessment, then change review, then CAB readiness. Add a data review in parallel if old data will be moved or deleted. The deletion waits for it, and the risk assessment does not. |
| New vendor or feature that uses personal data | new connection block if it connects to a system, then privacy assessment and vendor review in parallel |
| Outage with slow recovery or lost data | RCA, then continuity review, then risk entry |
| Incident that exposed data | breach notification now, with RCA in parallel, then risk entry, then leadership summary |
| Incident through a known weakness | the incident path above, with vulnerability review in parallel |
| Board or committee paper | reviews that its figures depend on, then board risk reporting before the papers are due |
| Patch or scan figure with an untested asset list | asset inventory review, then vulnerability review |
| Fraud that began with a fake message | RCA, with training review in parallel, then risk entry. Breach notification now if a mailbox or data was reached. |
| Customer questionnaire | questionnaire response in parallel now. Evidence quality check or continuity review only for answers that depend on them. That review is still Start With when an answer waits for it. |
