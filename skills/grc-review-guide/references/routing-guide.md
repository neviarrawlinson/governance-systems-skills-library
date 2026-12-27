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
| An approved vendor that is due for review or renewal | `vendor-monitoring-review` |
| A contract, DPA, or BAA with a vendor | `vendor-contract-security-review` |
| An AI system that affects people, money, safety, or rights, or that acts on its own | `ai-governance-intake-review` for a new request, then `ai-risk-assessment` |
| A system or project before a decision, with the question "what could go wrong?" | `risk-assessment` |
| Data to label, a retention schedule, or old records to delete | `data-classification-retention-review` |
| An asset inventory or CMDB, a claim that it is complete, or unknown devices | `asset-inventory-review` |
| Training completion, phishing test results, or a training plan | `security-awareness-training-review` |
| A paper or deck for a board or board committee | `board-risk-reporting` |
| A SOC 1 or SOC 2 report or a bridge letter, and the question "can we rely on it?" | `soc-report-review` |
| An incident response plan or playbook, or a tabletop exercise to plan or report | `incident-response-readiness-review` |
| A claim about encryption, a key management design, key rotation, or certificates | `encryption-key-management-review` |
| A key or password that was exposed | `breach-notification-assessment` now, with `encryption-key-management-review` in parallel |
| A lawyer's letter, a charge, an inquiry, or a hold to check or lift | `records-legal-hold-review` |
| A site or server room, a badge list, a tailgating test, or a lost key | `physical-security-review` |
| A release of software that you build, or a claim about secure coding | `secure-software-development-review` |
| Cloud accounts, a posture score, a public bucket, or a cloud design | `cloud-security-configuration-review` |
| Logs, a SIEM, unread alerts, or a claim of 24/7 monitoring | `security-logging-monitoring-review` |
| A fraud risk assessment, a red flag, or a tip | `fraud-risk-assessment` |
| A plan for your own SOC 2 report or ISO 27001 certificate, or a promised report date | `certification-readiness-assessment` |
| A list or calendar of duties, or a claim that every duty is met | `compliance-obligations-register` |
| An insider risk program, a leaver who may have copied data, or a tool that watches staff | `insider-risk-program-review` |
| A list of AI systems, or a claim that no AI is high-risk | `ai-system-inventory-review` |
| An AI product, or an AI feature that a vendor in use switches on | `ai-vendor-review` |
| An AI agent, a connector, or an MCP server, or what an agent can do | `ai-agent-access-review` |
| AI test results, an accuracy claim, or an AI monitoring plan | `ai-testing-monitoring-review` |
| An AI system that gave wrong or harmful output, or a plan to restart one | `ai-incident-review` |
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
| Is a third-party AI tool acceptable? | `third-party-risk-review` and `ai-vendor-review`, then `ai-governance-intake-review` | Any one alone |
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
| What does this SOC report prove? | `soc-report-review` | `vendor-monitoring-review`, which decides whether to keep the vendor |
| Would our incident plan work? | `incident-response-readiness-review` | `business-continuity-review`, which asks whether the service can be recovered in time |
| Is our data really encrypted? | `encryption-key-management-review` | `data-classification-retention-review`, which says what level of protection the data needs |
| Must we keep these records for a dispute? | `records-legal-hold-review` | `data-classification-retention-review`, which sets periods and decides on disposal |
| Who can walk into the server room? | `physical-security-review` | `user-access-review`, which covers accounts in systems |
| Is our own software safe to release? | `secure-software-development-review` | `change-governance-review`, which judges the deployment, or `vulnerability-management-review`, which covers running systems |
| Are our cloud settings safe? | `cloud-security-configuration-review` | `soc-report-review`, which covers the provider's side, or `third-party-risk-review`, which chooses the provider |
| Would we notice an attack? | `security-logging-monitoring-review` | `incident-response-readiness-review`, which starts once an alert is confirmed |
| Could someone steal and hide it? | `fraud-risk-assessment` | `user-access-review`, which lists duty conflicts, or `risk-assessment`, which covers risks without deceit |
| Are we ready for our own audit? | `certification-readiness-assessment` | `soc-report-review`, which reads a vendor's report, or `audit-evidence-request`, which answers a request list |
| What must we do, and by when? | `compliance-obligations-register` | `regulatory-change-assessment`, which studies one new rule |
| Could someone inside take our data? | `insider-risk-program-review` | `fraud-risk-assessment`, which covers money and false records, or `user-access-review`, which lists access |
| Which AI do we use, and which uses matter most? | `ai-system-inventory-review` | `asset-inventory-review`, which covers hardware, software, and other assets |
| Is the vendor's AI safe for our data? | `ai-vendor-review` | `third-party-risk-review`, which judges the vendor as a whole |
| What can this agent reach and do? | `ai-agent-access-review` | `user-access-review`, which covers people, or `ai-risk-assessment`, which judges the whole use |
| Does the AI work, and would we notice a drop? | `ai-testing-monitoring-review` | `ai-risk-assessment`, which decides whether the use is acceptable |
| The AI got it wrong. What now? | `ai-incident-review` | `rca-governance-analysis`, which covers incidents without AI |
| How is the program doing? | `governance-metrics-summary` | `executive-grc-summary`, which explains named issues |

## Default Sequence

Use this order when several reviews apply and the material does not suggest another. Enter at the first one that has a trigger, and skip those that have none. The routing rules in `SKILL.md` and the common paths below take priority over this order. For example, a leadership summary comes after the other reviews in the same request.

| Order | Skill | Trigger | Passes On |
|---:|---|---|---|
| 1 | `regulatory-change-assessment` | A new or changed rule | Duties, dates, and gaps |
| 2 | `compliance-obligations-register` | A list of duties, a calendar, or a claim that all are met | Late duties, corrected dates, and statements to hold |
| 3 | `policy-writing-review` | No clear rule, or rules that conflict | The requirement that applies |
| 4 | `control-framework-mapping` | A new framework, or an unclear control scope | Controls, requirements, and gaps |
| 5 | `asset-inventory-review` | An asset list that another review relies on, or unknown assets | Coverage, missing assets, and what the list can support |
| 6 | `internal-audit-planning` | An audit plan or a new audit | Scope, exclusions, and resources |
| 7 | `certification-readiness-assessment` | A plan for your own report or certificate, or a promised date | Blockers, a date that can be kept, and claims that can be used |
| 8 | `records-legal-hold-review` | A claim, a charge, an inquiry, or a hold to check or lift | Sources to preserve, possible losses, and what may not be destroyed |
| 9 | `data-classification-retention-review` | Data to label, keep, or destroy | Levels, periods, holds, and what may go |
| 10 | `encryption-key-management-review` | An encryption claim, a key design, or an exposed key | True and false claims, keys to replace, and gaps |
| 11 | `cloud-security-configuration-review` | Cloud accounts, a posture score, or a cloud design | What to close, true coverage, and accounts that nobody checks |
| 12 | `security-logging-monitoring-review` | A claim about monitoring, unread alerts, or a logging tool | Systems that nobody watches, alerts to open, and claims that can be used |
| 13 | `physical-security-review` | A site, a break-in, a lost key, or a claim about restricted access | Ways in to close, and claims that can be used |
| 14 | `risk-assessment` | A decision about a system or project | Rated risks, and what must be treated first |
| 15 | `fraud-risk-assessment` | A fraud question, a red flag, or a tip | A restricted referral, schemes rated, and roles with too many steps |
| 16 | `insider-risk-program-review` | An insider risk program, a concern about a leaver, or a tool that watches staff | A restricted referral, access to end, and limits on watching |
| 17 | `secure-software-development-review` | A release of software that you build, or a claim about secure coding | Release blockers, and what lifts them |
| 18 | `change-governance-review` | A change request | Plan, approval, and evidence gaps |
| 19 | `cab-readiness-check` | A change that awaits a CAB decision | Decision and conditions |
| 20 | `breach-notification-assessment` | An incident that may have exposed data or disrupted a regulated service | Notices, deadlines, and facts needed |
| 21 | `rca-governance-analysis` | An incident | Cause, detection gap, and corrective actions |
| 22 | `vulnerability-management-review` | Scan results, a patch figure, or an incident that used a known weakness | Ranked fixes, true status, and overdue items |
| 23 | `incident-response-readiness-review` | A response plan or an exercise, or an incident where the response was slow | Stopgaps, repeat findings, and what may be said about testing |
| 24 | `business-continuity-review` | A recovery plan or test, or an outage that recovery did not handle | Recovery rating, and gaps against the targets |
| 25 | `user-access-review` | A review period, a leaver, or a duty conflict | Access to remove, and review reliability |
| 26 | `security-awareness-training-review` | Training or phishing results, a training plan, or a fraud that began with a message | True completion, untrained roles, and claims that can be used |
| 27 | `audit-evidence-request` | An auditor's request | Evidence list, owners, and due date |
| 28 | `risk-register-builder` | A gap that leaves an exposure | Risk ID, ratings, owner, and due date |
| 29 | `executive-grc-summary` | A leadership decision or update | Decisions made and actions assigned |
| 30 | `policy-exception-review` | A rule that cannot be met for now | Conditions, controls, and end date |
| 31 | `privacy-impact-assessment` | Personal data collected, reused, or shared in a new way | Required changes, and residual risk to people |
| 32 | `soc-report-review` | A SOC report that a decision rests on | Needs and dates supported, and controls that you must run |
| 33 | `third-party-risk-review` | A new or renewed vendor, or an integration | Vendor gaps and residual risk |
| 34 | `vendor-contract-security-review` | A contract to sign, change, or renew | Missing terms and wording |
| 35 | `vendor-monitoring-review` | An approved vendor, a renewal, or a new report | Changes since approval, open issues, and notice dates |
| 36 | `control-evidence-quality-check` | Evidence that is ready to send | Evidence gaps and submission status |
| 37 | `control-testing-workpaper` | A control that needs a conclusion | Exceptions and conclusion |
| 38 | `control-deficiency-evaluation` | A failed control with a SOX or SOC 2 effect | Severity, and who must be told |
| 39 | `audit-finding-remediation` | A failed control or an issued finding | Finding, action plan, and closure status |
| 40 | `security-questionnaire-response` | A questionnaire from outside | Answers that are safe to send, and internal gaps |
| 41 | `governance-metrics-summary` | The end of a reporting period | Trends and overdue items |
| 42 | `board-risk-reporting` | A paper for a board or committee | Decisions made, risks accepted, and new commitments |
| 43 | `ai-system-inventory-review` | A list of AI systems, or a claim about it | Tiers, missing AI, and uses to pause |
| 44 | `ai-vendor-review` | An AI product, or an AI feature that a vendor adds | Data path, unproven claims, and terms to change |
| 45 | `ai-governance-intake-review` | A proposed AI use | AI-specific gaps and guardrails |
| 46 | `ai-agent-access-review` | An agent or a connector that reaches your systems | Access to remove, approvals, and limits |
| 47 | `ai-testing-monitoring-review` | Test results, an accuracy claim, or a monitoring plan | What is proven, and stop points |
| 48 | `ai-risk-assessment` | An AI use with a high impact, or an agent that acts alone | Evidence gaps, impacts on people, and stop conditions |
| 49 | `ai-incident-review` | An AI system that did harm. It starts at once, whatever its place here. | People affected, cause, and restart conditions |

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
- A SOC report does not support a need: go to `vendor-monitoring-review` for the vendor, and to `control-deficiency-evaluation` if SOX relies on it and a gap is confirmed.
- An exercise finds that recovery is unproven: go to `business-continuity-review`.
- A system cannot be encrypted yet: go to `policy-exception-review`, and to `risk-register-builder`.
- A key change could stop a system: go to `change-governance-review`. Use the emergency path if the key is exposed.
- Records on hold are past their period: keep them, and return to `data-classification-retention-review` when the hold is lifted.
- A hold review finds that a system cannot stop deleting: go to `change-governance-review` for an urgent change.
- Someone unknown was near sensitive devices or papers: go to `breach-notification-assessment`.
- A release is blocked and the weakness is live: go to `breach-notification-assessment` until the logs are checked, and to `change-governance-review` for an emergency fix.
- A cloud review finds that sensitive data was open: go to `breach-notification-assessment`, even if it is closed now.
- A cloud setting must change on a running system: go to `change-governance-review`. Use the emergency path if data is open.
- A monitoring review finds a serious alert that nobody opened: follow the incident path below.
- A monitoring review or an RCA finds that attacks go unseen: go to `risk-register-builder`.
- A fraud assessment finds one role with too many steps: go to `user-access-review`. If there is a referral, wait until the investigator agrees.
- A fraud is confirmed by an investigator: go to `rca-governance-analysis`, and to `control-deficiency-evaluation` when SOX or SOC 2 is involved.
- A readiness review finds a control that did not run: go to `audit-finding-remediation`, and to `risk-register-builder` if an exposure remains.
- A readiness review finds that requirements have no control: go to `control-framework-mapping`.
- A register shows a duty that was missed: go to `audit-finding-remediation`, and ask counsel whether someone must be told.
- A register has no source for a new duty: go to `regulatory-change-assessment`.
- An insider risk review finds leavers who still have access: remove it today, then go to `user-access-review`.
- A leaver's files may hold personal or customer data: go to `breach-notification-assessment`.
- An AI inventory finds a use in the High tier: go to `ai-risk-assessment`.
- An AI vendor changes its model: repeat `ai-testing-monitoring-review`.
- An agent gets a new tool or a new system: repeat `ai-agent-access-review`.
- An AI incident ends: go to `ai-testing-monitoring-review` before the restart, and to `ai-risk-assessment` if the use changes.
- An AI test finds that serious cases were missed in live use: go to `ai-incident-review`.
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
| Third-party AI tool | new connection block, then vendor review and AI vendor review in parallel, then AI intake. Add a privacy assessment in parallel if it uses personal data. Add an AI risk assessment after intake if the impact is high or it acts alone. |
| New vendor with a contract to sign | new connection block, then vendor review and contract review in parallel, then signature |
| Vendor renewal | vendor monitoring before the notice date, then contract review if terms must change |
| Vendor renewal that rests on a SOC report | SOC report review, then vendor monitoring before the notice date |
| New system or migration | risk assessment, then change review, then CAB readiness. Add a data review in parallel if old data will be moved or deleted. The deletion waits for it, and the risk assessment does not. |
| New vendor or feature that uses personal data | new connection block if it connects to a system, then privacy assessment and vendor review in parallel |
| Outage with slow recovery or lost data | RCA, then continuity review, then risk entry |
| Incident that exposed data | breach notification now, with RCA in parallel, then risk entry, then leadership summary |
| Incident through a known weakness | the incident path above, with vulnerability review in parallel |
| Exposed key or password | replace the key and start breach notification now, with encryption review and RCA in parallel |
| Lawyer's letter or charge | stop deletion and start the legal hold review now. Any data disposal waits. |
| Release of software that you build | secure software review, then change review, then CAB readiness |
| Sensitive data open to the public in the cloud | close it, save the logs, and start breach notification now, with cloud review and RCA in parallel, then risk entry |
| New cloud system | cloud review of the plan, then change review, then CAB readiness. Add a privacy assessment in parallel if it holds personal data. Add a risk assessment first only if the decision to do the project is still open. |
| Serious alert that nobody opened | open it and start the incident plan now, with breach notification if sensitive data is within reach. Logging review in parallel. |
| Tip or red flag about a person or a vendor | tell counsel or an independent person now, with fraud assessment and legal hold review. Interviews and visible control changes wait. |
| Person inside who may have copied data | tell counsel and HR now, before the last day, with insider risk review and legal hold review. Breach notification comes first if personal or customer data may be in the files. |
| Tool that watches staff | privacy assessment, insider risk review, and vendor review in parallel. It is not switched on before all of them end. |
| AI system that did harm | save the evidence, switch it off, and start the AI incident review now. Breach notification comes first if data was shown to the wrong person. Testing review before a restart. |
| AI feature that a vendor switches on | switch it off before the date, then AI vendor review, then intake if someone wants to use it |
| New AI agent | new connection block, then intake and agent access review in parallel, then AI risk assessment if it acts alone or affects people |
| Claim about the AI in use | AI inventory review, then the statement. AI risk assessment for each use in the High tier. |
| Promise of a SOC 2 report or a certificate | certification readiness review, then the answer to the customer. Control mapping and fixes follow. |
| Claim that every duty is met | duties that are late or nearly due first, then the obligations review, then the statement or the board paper |
| Break-in, or a stranger near sensitive equipment | physical security review now. Breach notification comes first if a device or papers may be gone. |
| Claim that the response plan was tested | incident response readiness review, then the statement or the board paper |
| Board or committee paper | reviews that its figures depend on, then board risk reporting before the papers are due |
| Patch or scan figure with an untested asset list | asset inventory review, then vulnerability review |
| Fraud that began with a fake message | RCA, with training review in parallel, then risk entry. Call the bank today if money went out. Add a fraud assessment if one person could change bank details or pay alone. Breach notification now if a mailbox or data was reached. |
| Customer questionnaire | questionnaire response in parallel now. Evidence quality check or continuity review only for answers that depend on them. That review is still Start With when an answer waits for it. |
