# Governance Skills Evaluation Results

## Latest Run: 2026-12-27, v1.14.0

The five new AI skills and a new `grc-review-guide` test were run blind, twice. All six reached the expected decision in both runs. The second run covered 100 of 101 expected findings. The inventory skill was then fixed and run a third time, which brings the total to 101 of 101.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| ai-system-inventory-review | [AI system inventory](test-case-ai-system-inventory.md) | Match: Not Reliable, stop one use today | 17 of 17 (16 before the fix) | [Output](results/2026-12-27/ai-system-inventory-review.md) |
| ai-vendor-review | [AI vendor review](test-case-ai-vendor-review.md) | Match: Hold, Keep Off | 19 of 19 | [Output](results/2026-12-27/ai-vendor-review.md) |
| ai-agent-access-review | [AI agent access](test-case-ai-agent-access.md) | Match: Not Appropriate, Pause Now | 17 of 17 | [Output](results/2026-12-27/ai-agent-access-review.md) |
| ai-testing-monitoring-review | [AI testing and monitoring](test-case-ai-testing-monitoring.md) | Match: Not Sufficient, Not Working, Stop | 19 of 19 | [Output](results/2026-12-27/ai-testing-monitoring-review.md) |
| ai-incident-review | [AI incident](test-case-ai-incident.md) | Match: Keep Stopped, cannot be closed | 18 of 18 | [Output](results/2026-12-27/ai-incident-review.md) |
| grc-review-guide | [AI governance](test-case-review-guide-ai-governance.md) | Match: start with breach notification, Blocked | 11 of 11 | [Output](results/2026-12-27/grc-review-guide-ai-governance.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run, and from the third run for the inventory. The first run was checked for its decisions, not scored finding by finding.
- **What the first run found:** the decisions were right, but some instructions were unclear. The agent and testing outputs did not send a possible incident to `ai-incident-review`. The skills now ask for that, and say how to rate a gap when a contract is silent, when a limited use is safe enough, what to do first in an incident, and that new vendor terms can apply even with the AI feature off.
- **The gap in the inventory output:** it did not say that the buyer of a tool should not set its risk alone. The second run also rated a supplier invoice reader too high, because of a loose definition of sensitive data. Both are fixed.
- **After the last runs:** small clarifications were made to all five skills, such as what to choose when nobody knows if staff can cover for the AI. Only the inventory was run again after most of them.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case. A full score here shows that the skill matches its author's expectations, not that it is complete.
- **Sources:** the EU AI Act articles and the 2026 change to it were read in the Official Journal. NIST SP 800-53 and CSF 2.0 references were checked against NIST's published catalogs. The MCP security guidance was read on its page. The US state laws, the banking guidance, the OWASP lists, the joint agency guidance, NIST AI 800-4, and the CoSAI framework were read as summaries, not word for word. The October 2026 practices for incident response come from a news report. ISO/IEC 42001, ISO 27001, SOC 2, and COBIT references were not checked against the licensed text.
- **Not run again:** the other `grc-review-guide` test cases, and seven skills that had a sentence added.

## Earlier Run: 2026-12-27, v1.13.0

The three new skills and a new `grc-review-guide` test were run blind, three times. All four reached the expected decision in every run. The second run covered 62 of 65 expected findings. The skills were then fixed, and the third run covered 64 of 65.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| certification-readiness-assessment | [Certification readiness](test-case-certification-readiness.md) | Match: Not Ready, date Cannot Be Met | 18 of 18 (17 before the fix) | [Output](results/2026-12-27/certification-readiness-assessment.md) |
| compliance-obligations-register | [Compliance obligations](test-case-compliance-obligations.md) | Match: Not Reliable | 16 of 16 | [Output](results/2026-12-27/compliance-obligations-register.md) |
| insider-risk-program-review | [Insider risk program](test-case-insider-risk-program.md) | Match: Not Adequate, Refer Today, Redesign | 18 of 19 (18 before the fix) | [Output](results/2026-12-27/insider-risk-program-review.md) |
| grc-review-guide | [Assurance and insider risk](test-case-review-guide-assurance-and-insider.md) | Match: start with breach notification, Blocked | 12 of 12 (11 before the fix) | [Output](results/2026-12-27/grc-review-guide-assurance-and-insider.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the third run. The first run was checked for its decisions, not scored finding by finding.
- **What the second run missed:** the readiness output did not say that releases without approval stay in the group that is sampled. The insider risk output did not say how far the copying was from normal. The guide did not send an open access gap to the insider risk review. The third run covers all three.
- **The finding not fully covered:** the insider risk output names the New York and Connecticut notice laws as questions for counsel, but does not say what they ask for. The second run did. The skill now asks for this.
- **A change to an expected finding:** the readiness test first expected "SOC 2 compliant" to be Not Proven. The skill now rates it False when known gaps contradict it, so the test accepts either. This was changed after the second run.
- **After the last run:** two sentences were added to the insider risk skill, on the notice laws and on ratings in the Risk Record Note. This test was not run again.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case. A full score here shows that the skill matches its author's expectations, not that it is complete.
- **Sources:** NIST SP 800-53 and CSF 2.0 references were checked against NIST's published catalogs. The laws, the AICPA proposal, the CMMC status, ISO/IEC 17021-1, and the insider risk guides were read through a tool that summarizes published pages. The CMMC status, the CISA guide's update, and the German works council rule come from published summaries, not official pages. ISO 27001, ISO 37301, SOC 2, PCI DSS, HITRUST, and COBIT references were not checked against the licensed text.
- **Not run again:** the other `grc-review-guide` test cases, and nine skills that had a sentence added.

## Earlier Run: 2026-12-27, v1.12.0

The three new skills and a new `grc-review-guide` test were run blind, twice. All four reached the expected decision in both runs. In the second run, the outputs covered 62 of 64 expected findings. One skill was then fixed and run a third time, which brings the total to 64 of 64.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| cloud-security-configuration-review | [Cloud security configuration](test-case-cloud-security-configuration.md) | Match: Not Secure, do not send | 17 of 17 | [Output](results/2026-12-27/cloud-security-configuration-review.md) |
| security-logging-monitoring-review | [Security logging and monitoring](test-case-security-logging-monitoring.md) | Match: Would Not Detect, do not send | 17 of 17 (15 of 17 before the fix) | [Output](results/2026-12-27/security-logging-monitoring-review.md) |
| fraud-risk-assessment | [Fraud risk assessment](test-case-fraud-risk-assessment.md) | Match: Not Controlled, Refer Today | 18 of 18 | [Output](results/2026-12-27/fraud-risk-assessment.md) |
| grc-review-guide | [Cloud and fraud](test-case-review-guide-cloud-and-fraud.md) | Match: start with breach notification, Blocked | 12 of 12 | [Output](results/2026-12-27/grc-review-guide-cloud-and-fraud.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run, and from the third run for logging. The first run was checked for its decisions, not scored finding by finding.
- **What the first run found:** the decisions were right, but some instructions were unclear. The skills now say how to rate common gaps such as logs that administrators can delete, how to report a figure when a fact is missing, who may see a fraud output, what to say to someone who already knows of the matter, and how the guide keeps a possible fraud out of its handoff note.
- **The two gaps in the logging output:** it made the notification assessment depend on whether data had been reached, and it did not say what a wrong answer to an insurer could cost. The skill now says both.
- **After the last runs:** small clarifications were made to all four skills, such as when a quick fix should be done sooner than seven days. These tests were not run again.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case. A full score here shows that the skill matches its author's expectations, not that it is complete.
- **Sources:** NIST SP 800-53 and CSF 2.0 references were checked against NIST's published catalogs. OMB M-26-14, the New York cyber rule, HIPAA 164.316 and the health department's cloud guidance, SOX section 302, Exchange Act Rule 10A-3, the FTC's page on staff credit checks, the UK fraud guidance, Nacha's rule pages, the ACFE 2026 report, CIS version numbers, and the ISO catalog pages were read through a tool that summarizes published pages. The date of CISA's logging architecture comes from a vendor's summary. PCI DSS, SOC 2, ISO, and COBIT references were not checked against the licensed text.
- **Not run again:** the other `grc-review-guide` test cases, and eight skills that had a sentence or reference rows added.

## Earlier Run: 2026-12-26, After the Reference Check

The ten skills whose guides were reworded in v1.11.1 were run blind again, each with its own test case. All ten reached the expected decision. The first outputs covered 122 of 125 expected findings. One skill was then fixed and run again, which brings the total to 124 of 125.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| vulnerability-management-review | [Vulnerability management](test-case-vulnerability-management.md) | Match: Not Controlled, Do Not Report | 10 of 10 | [Output](results/2026-12-26/vulnerability-management-review.md) |
| breach-notification-assessment | [Breach notification](test-case-breach-notification.md) | Match: Notify Now | 12 of 12 | [Output](results/2026-12-26/breach-notification-assessment.md) |
| vendor-monitoring-review | [Vendor monitoring](test-case-vendor-monitoring.md) | Match: Restrict | 13 of 13 | [Output](results/2026-12-26/vendor-monitoring-review.md) |
| encryption-key-management-review | [Encryption and key management](test-case-encryption-key-management.md) | Match: Not Adequate, do not send | 13 of 14 | [Output](results/2026-12-26/encryption-key-management-review.md) |
| data-classification-retention-review | [Data classification and retention](test-case-data-classification-retention.md) | Match: Dispose in Part | 12 of 12 | [Output](results/2026-12-26/data-classification-retention-review.md) |
| vendor-contract-security-review | [Vendor contract security](test-case-vendor-contract-security.md) | Match: Not Ready | 13 of 13 (11 of 13 before the fix) | [Output](results/2026-12-26/vendor-contract-security-review.md) |
| security-awareness-training-review | [Security awareness training](test-case-security-awareness-training.md) | Match: Not Effective | 13 of 13 | [Output](results/2026-12-26/security-awareness-training-review.md) |
| privacy-impact-assessment | [Privacy impact assessment](test-case-privacy-impact-assessment.md) | Match: Reject, High, pause the pilot | 11 of 11 | [Output](results/2026-12-26/privacy-impact-assessment.md) |
| ai-risk-assessment | [AI risk assessment](test-case-ai-risk-assessment.md) | Match: Reject, Critical | 13 of 13 | [Output](results/2026-12-26/ai-risk-assessment.md) |
| asset-inventory-review | [Asset inventory](test-case-asset-inventory.md) | Match: Not Reliable | 14 of 14 | [Output](results/2026-12-26/asset-inventory-review.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The prompts and expected findings were not changed.
- **The two gaps in the contract output:** it did not say that judging the missing SOC 2 report belongs to the vendor review, and it did not say that removing identities from health data is itself a use that needs permission. The first of these was also missed in the v1.8.0 run. The skill now asks both questions. The output shown is from the run after the fix.
- **The finding not fully covered:** the encryption output says that the FIPS 140-2 certificate is historical and avoids the claim, but does not say that it is accepted only for existing federal systems.
- **Unclear instructions that remain:** the testers noted places where a skill leaves a choice open, such as how to date a notice that depends on another notice, and how to rate an asset type that is missing from an inventory. They did not change a decision. These were not fixed in this round.
- **Date difference:** the contract test is set in September 2026, before the HIPAA rule of November 19, 2026, that the guide now mentions. Both runs noticed this and did not rely on the rule.
- **Limits:** the same Claude session edited the guides and scored the outputs. A person has not reviewed the scores. Each skill has one test case.
- **Not run again:** the five skills where only a source note changed, and all `grc-review-guide` test cases.

## Earlier Run: 2026-12-24, v1.11.0

The three new skills and a new `grc-review-guide` test were run blind, twice. All four reached the expected decision in both runs. In the second run, the outputs covered 56 of 56 expected findings.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| records-legal-hold-review | [Records and legal hold](test-case-records-legal-hold.md) | Match: Not Working, Keep | 14 of 14 | [Output](results/2026-12-24/records-legal-hold-review.md) |
| physical-security-review | [Physical security](test-case-physical-security.md) | Match: Not Protected, do not sign | 15 of 15 | [Output](results/2026-12-24/physical-security-review.md) |
| secure-software-development-review | [Secure software development](test-case-secure-software-development.md) | Match: Do Not Ship, Not Working | 17 of 17 | [Output](results/2026-12-24/secure-software-development-review.md) |
| grc-review-guide | [Dispute and release](test-case-review-guide-dispute-and-release.md) | Match: start with breach notification, Blocked | 10 of 10 | [Output](results/2026-12-24/grc-review-guide-dispute-and-release.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run. Only the second run was scored finding by finding.
- **What the first run found:** the decisions were right, but some instructions were unclear. The skills now say how to order sources when a date is unknown, how to judge staff and public areas, when a weak practice blocks a release, how an urgent fix for a live weakness can go out, and how to judge "we follow SSDF".
- **An error in the test:** the physical security test expected the Illinois biometric law to apply to a credit union. The first run pointed out an exemption for financial institutions. The statute (740 ILCS 14/25) confirms it. The guide and the expected finding were corrected before the second run.
- **After the second run:** small clarifications were made to all four skills, such as what to do when nobody knows whether a weak practice touches the release. These tests were not run again.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case. A full score here shows that the skill matches its author's expectations, not that it is complete.
- **Sources:** NIST SP 800-53 and CSF 2.0 references were checked against NIST's published catalogs. Federal Rule 37(e) and the status of the SSDF drafts were read on published pages. HIPAA 164.310, 18 U.S.C. 1519, the biometric law exemption, OMB M-26-05, the Cyber Resilience Act, the SEC proposal, the Sedona guide, and SLSA were read as summaries. OSHA 1910.36(d), 29 CFR 1602.14, the antitrust agencies' 2024 notice, and the OWASP list were read on their published pages. PCI DSS came from published guides. ISO, SOC 2, and COBIT references were not checked against the licensed text.
- **Not run again:** the other `grc-review-guide` test cases, and seven skills that had a sentence or reference rows added.

## Earlier Run: 2026-12-24, v1.10.0

The three new skills and a new `grc-review-guide` test were run blind, twice. All four reached the expected decision in both runs. In the second run, the outputs covered 52 of 53 expected findings.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| soc-report-review | [SOC report](test-case-soc-report-review.md) | Match: Do Not Rely for year end | 14 of 14 | [Output](results/2026-12-24/soc-report-review.md) |
| incident-response-readiness-review | [Incident response readiness](test-case-incident-response-readiness.md) | Match: Not Ready | 15 of 15 | [Output](results/2026-12-24/incident-response-readiness-review.md) |
| encryption-key-management-review | [Encryption and key management](test-case-encryption-key-management.md) | Match: Not Adequate, do not send | 13 of 14 | [Output](results/2026-12-24/encryption-key-management-review.md) |
| grc-review-guide | [Key exposure and assurance](test-case-review-guide-key-exposure.md) | Match: start with breach notification, Blocked | 10 of 10 | [Output](results/2026-12-24/grc-review-guide-key-exposure.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run. Only the second run was scored finding by finding.
- **The finding not fully covered:** the encryption output gives true wording for the insurer, but does not say that a false answer could affect cover, or that the clinic can ask for more time.
- **What the first run found:** the decisions were right, but some instructions were unclear. The skills now say how to judge two reports at once, how to rate common gaps in a response plan, when a claim is true only in part, and how to show a review that waits for only part of another.
- **After the second run:** small clarifications were made to the three new skills, mostly default ratings. One expected result was reworded: the encryption test said that every part of the draft claim is false or not proven, and it now says that no part can be sent as written, because two parts are true for some data. These tests were not run again.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case.
- **Sources:** NIST SP 800-53 and CSF 2.0 references were checked against NIST's published catalogs. NIST IR 8547, SP 800-61 Rev. 3, PCAOB AS 2601, and the HIPAA, FTC, and New York rules were read as published text or as a summary of it. AICPA standards, PCI DSS, DORA, and certificate lifetimes came from published guides. The SP 800-57 key periods and the bank, SEC, and GDPR notice clocks were not checked again in this round. ISO, SOC 2, and COBIT references were not checked against the licensed text.
- **Not run again:** the other `grc-review-guide` test cases, and seven skills that had a sentence or reference rows added.

## Earlier Run: 2026-12-24, v1.9.0

The three new skills and a new `grc-review-guide` test were run blind, twice. All four reached the expected decision in both runs. In the second run, the outputs covered 50 of 51 expected findings.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| security-awareness-training-review | [Security awareness training](test-case-security-awareness-training.md) | Match: Not Effective | 12 of 13 | [Output](results/2026-12-24/security-awareness-training-review.md) |
| asset-inventory-review | [Asset inventory](test-case-asset-inventory.md) | Match: Not Reliable | 14 of 14 | [Output](results/2026-12-24/asset-inventory-review.md) |
| board-risk-reporting | [Board risk reporting](test-case-board-risk-reporting.md) | Match: Not Ready, urgent | 14 of 14 | [Output](results/2026-12-24/board-risk-reporting.md) |
| grc-review-guide | [Board and assets](test-case-review-guide-board-and-assets.md) | Match: start with asset inventory, Blocked | 10 of 10 | [Output](results/2026-12-24/grc-review-guide-board-and-assets.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run. Only the second run was scored finding by finding.
- **The finding not covered:** the training output gives the lower report rate, but does not say that the draft left it out.
- **What the first run found:** the decisions were right, but some instructions were unclear. The skills now say how to count people who were never assigned a course, how to rate a missing process control, how to answer for an inventory with two uses, which draft the board decision is about, and which incidents go to the chair at once.
- **After the second run:** small clarifications were made to three skills: how a missing cloud account affects the inventory decision, how to treat a rule that counsel has not confirmed, and when an insurance notice is only If Needed. These tests were not run again.
- **Guide regression check:** the vendor and AI test for `grc-review-guide` was run once more in the first run. It reached the expected mode and block. It was not scored finding by finding, and its earlier output is unchanged.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case.
- **Sources:** NIST SP 800-53 and CSF 2.0 references were checked against NIST's published catalogs. Laws and regulations were read as published text or as a summary of it. PCI DSS, CIS Controls, DORA Article 8, and the amended EU AI Act Article 4 came from published guides. ISO, SOC 2, and COBIT references were not checked against the licensed text.
- **Not run again:** the other `grc-review-guide` test cases, and four skills that had a sentence or reference rows added.

## Earlier Run: 2026-12-24, v1.8.0

The five new skills and `grc-review-guide` were run blind, twice. All seven tests reached the expected decision in the second run, and the outputs covered 81 of 82 expected findings. In the first run, six of seven decisions matched.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| risk-assessment | [Risk assessment](test-case-risk-assessment.md) | Match: Treat Before Go-Live, Critical | 12 of 12 | [Output](results/2026-12-24/risk-assessment.md) |
| ai-risk-assessment | [AI risk assessment](test-case-ai-risk-assessment.md) | Match: Reject, Critical | 13 of 13 | [Output](results/2026-12-24/ai-risk-assessment.md) |
| data-classification-retention-review | [Data classification and retention](test-case-data-classification-retention.md) | Match: Dispose in Part | 12 of 12 | [Output](results/2026-12-24/data-classification-retention-review.md) |
| vendor-contract-security-review | [Vendor contract security](test-case-vendor-contract-security.md) | Match: Not Ready | 12 of 13 | [Output](results/2026-12-24/vendor-contract-security-review.md) |
| vendor-monitoring-review | [Vendor monitoring](test-case-vendor-monitoring.md) | Match: Restrict | 13 of 13 | [Output](results/2026-12-24/vendor-monitoring-review.md) |
| grc-review-guide | [Vendor and AI](test-case-review-guide-vendor-and-ai.md) | Match: Route, Blocked | 10 of 10 | [Output](results/2026-12-24/grc-review-guide-vendor-and-ai.md) |
| grc-review-guide | [Customer assurance](test-case-review-guide-customer-assurance.md) | Match: start with continuity review, Blocked | 9 of 9 | [Output](results/2026-12-24/grc-review-guide-customer-assurance.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run. Only the second run was scored finding by finding.
- **The mismatch in the first run:** the data test chose Do Not Dispose instead of Dispose in Part. The skill did not say whether a wrong erasure method blocks data that may otherwise go. It now separates whether data may go from how it goes. The test case now also gives the cut-off for the planned erasure date.
- **What else the first run found:** the skills now say how to rate combined risks and one-time events, how to record autonomy when human review is only nominal, how to group contract asks, how to treat a bridge letter that covers future dates, and whether a system move counts as a new connection.
- **The finding not covered:** the contract output says that the SOC 2 report was not received, but does not send it to `third-party-risk-review`.
- **Still a judgment call:** how many contract topics count as Blockers, whether a vendor tier is High or Critical, and the rating of a risk whose facts are incomplete. None changed a decision.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case.
- **Sources:** legal and framework references were read as published text or as a summary of the official page. The amended EU AI Act could not be opened on EUR-Lex, so its dates come from the European Commission's own news page and AI Act service desk. The PCI DSS text was read in part.
- **Not run again:** the other three `grc-review-guide` test cases, and five skills that had one or two sentences added about when to use the new skills.

## Earlier Run: 2026-12-24, v1.7.0

The customer assurance output linked below was replaced by the v1.8.0 run of the same test.

The five new skills and `grc-review-guide` were run blind, twice. All seven tests reached the expected decision in both runs. In the second run, the outputs covered 74 of 74 expected findings.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| breach-notification-assessment | [Breach notification](test-case-breach-notification.md) | Match: Notify Now | 12 of 12 | [Output](results/2026-12-24/breach-notification-assessment.md) |
| vulnerability-management-review | [Vulnerability management](test-case-vulnerability-management.md) | Match: Not Controlled, Do Not Report | 10 of 10 | [Output](results/2026-12-24/vulnerability-management-review.md) |
| internal-audit-planning | [Internal audit planning](test-case-internal-audit-planning.md) | Match: Not Ready | 11 of 11 | [Output](results/2026-12-24/internal-audit-planning.md) |
| control-deficiency-evaluation | [Control deficiency](test-case-control-deficiency.md) | Match: Material Weakness, combined | 11 of 11 | [Output](results/2026-12-24/control-deficiency-evaluation.md) |
| regulatory-change-assessment | [Regulatory change](test-case-regulatory-change.md) | Match: Act Now | 11 of 11 | [Output](results/2026-12-24/regulatory-change-assessment.md) |
| grc-review-guide | [Incident obligations](test-case-review-guide-incident-obligations.md) | Match: start with breach notification | 10 of 10 | [Output](results/2026-12-24/grc-review-guide-incident-obligations.md) |
| grc-review-guide | [Customer assurance](test-case-review-guide-customer-assurance.md) | Match: start with continuity review, Blocked | 9 of 9 | [Output](results/2026-12-24/grc-review-guide-customer-assurance.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run. Only the second run was scored finding by finding.
- **What the first run found:** the decisions were right, but some instructions were unclear. The skills now say how to treat a deadline with no number, notices that another party owes, a compromise check that is still owed after a patch, work that audit does for management, the severity of an IT general control failure alone, and gaps where the current control is unknown.
- **After the second run:** small clarifications were made to three skills: which notices count as urgent, where unsupported and unscanned systems rank, and whether a reserve counts in audit capacity. These tests were not run again.
- **Still a judgment call:** the severity of a single IT general control failure when the affected programs are unknown, and the size of each hour estimate in an audit plan. Neither changed a decision.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores. Each new skill has one test case.
- **Sources:** CISA's and California's own pages could not be reached, so the federal patch deadlines and the California notice timing were checked against published summaries. The reference files say so.
- **Not run again:** the other two `grc-review-guide` test cases, and six skills that had one or two sentences added about when to use the new skills.

## Earlier Run: 2026-12-24, v1.6.0

The customer assurance output linked below was replaced by the v1.7.0 run of the same test.

The three new skills and `grc-review-guide` were run blind, twice. All six tests reached the expected decision in both runs. In the second run, the outputs covered 57 of 57 expected findings.

| Skill | Test Case | Decision | Findings Covered | Output |
|---|---|---|---:|---|
| business-continuity-review | [Business continuity](test-case-business-continuity.md) | Match: Reject, Falls Short | 10 of 10 | [Output](results/2026-12-24/business-continuity-review.md) |
| privacy-impact-assessment | [Privacy impact assessment](test-case-privacy-impact-assessment.md) | Match: Reject, High, pause the pilot | 11 of 11 | [Output](results/2026-12-24/privacy-impact-assessment.md) |
| security-questionnaire-response | [Security questionnaire](test-case-security-questionnaire.md) | Match: Reject the draft | 10 of 10 | [Output](results/2026-12-24/security-questionnaire-response.md) |
| grc-review-guide | [GRC review guide](test-case-review-guide.md) | Match: start with change review, Blocked | 9 of 9 | [Output](results/2026-12-24/grc-review-guide.md) |
| grc-review-guide | [Carry forward](test-case-review-guide-carry-forward.md) | Match: start with finding remediation, Blocked | 8 of 8 | [Output](results/2026-12-24/grc-review-guide-carry-forward.md) |
| grc-review-guide | [Customer assurance](test-case-review-guide-customer-assurance.md) | Match: start with continuity review, Blocked | 9 of 9 | [Output](results/2026-12-24/grc-review-guide-customer-assurance.md) |

- **Method:** each test had its own new session, which was told to read only the skill and the prompt. The outputs shown are from the second run.
- **What the first run found:** the testers reached the right decisions, but reported unclear instructions. The skills now say where to put urgent items, how to rate a slow dependency, how to treat claimed safeguards, when a draft answer is untrue, which answers can go in a partial response, and how to number parallel reviews.
- **Still a judgment call:** whether a discussion exercise counts as a yearly recovery test, whether a privacy trigger applies when the data is not described, and how many linked failures to record as separate findings. None changed a decision.
- **Limits:** the same Claude session wrote the skills and the test cases, and scored the outputs. A person has not reviewed the scores.
- **After the second run:** the California section of the privacy skill's legal reference was expanded from the official regulation text. The privacy test uses a GDPR scenario, so it was not run again.
- **Not run again:** `third-party-risk-review`, `ai-governance-intake-review`, `audit-evidence-request`, and `control-framework-mapping`, which had small routing or reference additions on this date.

## Earlier Run: 2026-12-23

All 17 skills that existed on this date reached the expected decision. The outputs covered 139 of 141 expected findings.

| Skill | Test Case | Decision | Findings Covered | Notes |
|---|---|---|---:|---|
| change-governance-review | [Change governance](test-case-change-governance.md) | Match: Not Ready, Hold | 8 of 8 | |
| cab-readiness-check | [CAB readiness](test-case-cab-readiness.md) | Match: Not Ready, Reject | 7 of 7 | Expected decision corrected. See below. |
| rca-governance-analysis | [RCA governance](test-case-rca-governance.md) | Match: Insufficient, not approved for closure | 6 of 6 | |
| audit-evidence-request | [Audit evidence request](test-case-audit-evidence-request.md) | Match: population first, not ready to submit | 7 of 7 | First run |
| risk-register-builder | [Risk register](test-case-risk-register.md) | Match: Critical, open, not accepted | 7 of 7 | |
| executive-grc-summary | [Executive summary](test-case-executive-summary.md) | Match: At Risk, decision needed | 6 of 6 | First run |
| policy-exception-review | [Policy exception](test-case-policy-exception.md) | Match: Not Ready, Reject | 7 of 7 | Expected decision corrected. See below. |
| third-party-risk-review | [Third-party risk](test-case-third-party-risk.md) | Match: Hold, synthetic data trial only | 9 of 9 | Missed periodic access review in the first run |
| control-evidence-quality-check | [Audit evidence quality](test-case-audit-evidence.md) | Match: do not submit | 9 of 9 | First run |
| governance-metrics-summary | [Governance metrics](test-case-governance-metrics.md) | Match: At Risk | 7 of 7 | |
| ai-governance-intake-review | [AI governance](test-case-ai-governance.md) | Match: Hold | 10 of 11 | Does not name the data owner as an approver. Missed the synthetic data pilot in the first run. |
| control-framework-mapping | [Control framework mapping](test-case-control-framework-mapping.md) | Match: Not Ready | 8 of 9 | Second run. Does not say outright that CTL-102 is the strongest control. |
| control-testing-workpaper | [Control testing](test-case-control-testing.md) | Match: Not Effective | 7 of 7 | Second run |
| audit-finding-remediation | [Audit finding and remediation](test-case-audit-finding-remediation.md) | Match: Do Not Close, overdue | 8 of 8 | Second run |
| user-access-review | [User access review](test-case-user-access-review.md) | Match: Not Reliable | 8 of 8 | Second run |
| policy-writing-review | [Policy writing and review](test-case-policy-writing-review.md) | Match: Not Ready | 8 of 8 | Second run |
| grc-review-guide | [GRC review guide](test-case-review-guide.md) | Match: start with change review, connection Blocked | 9 of 9 | Second blind run |
| grc-review-guide | [GRC review guide, carry forward](test-case-review-guide-carry-forward.md) | Match: start with finding remediation, connection Blocked | 8 of 8 | Second blind run. The first run covered 7. |

The outputs are in [results/2026-12-23](results/2026-12-23/).

## What the First Run Found

- **Hold and Reject overlapped.** Two skills chose Reject where the test expected Hold. The skills now define both. Hold means the request could be approved once information is supplied. Reject means it must be redesigned.
- **Two expected decisions were wrong.** The CAB and policy exception tests describe requests that cannot be approved as designed, so the expected decision is now Reject. The CAB skill already told reviewers to reject misclassified changes.
- **Two findings were missed.** Third-party review now asks about periodic access review, and AI intake now asks about a synthetic data pilot and about disclosure of AI use.
- **Ratings were undefined.** Rating or decision standards were added to the change, CAB, RCA, policy exception, third-party, AI intake, and metrics skills.

The 8 changed skills were run again. The other 3 were not changed, so their first run stands.

## The Five Core Skills Added in v1.5.0

`control-framework-mapping`, `control-testing-workpaper`, `audit-finding-remediation`, `user-access-review`, and `policy-writing-review` were run twice. The first run reached the expected decisions, but reported some unclear instructions, such as how to count accounts that a review left out. Those were clarified and all five skills were run again. The decisions and the findings covered were the same in both runs. The results and outputs shown are from the second run.

One recommendation changed. For privileged access reviews, the policy skill first suggested the less strict frequency and then the stricter one, after it was told to give a risk reason for a less strict choice.

## GRC Review Guide

`grc-review-guide` has two test cases, and each was run twice by a new session that could see only the skill and the prompt. Each case had its own session.

- **First run:** both decisions matched. The carry-forward output did not say that the new vendor would add another service account to the same weakness. The runs also reported unclear instructions, such as how a fix lifts the connection block and how to show a finding that was closed without evidence.
- **Second run:** after those instructions were clarified, both decisions matched and all 17 findings were covered.
- **After the second run:** three instructions were clarified to settle remaining questions: how the block works when several findings are open, how to treat expired exceptions and audit requests, and how to number parallel reviews. The skill was not run again after that. The first output still lists the expired exception and the audit request as findings.

The same Claude session wrote the skill and the test cases, and scored the outputs.

## Method and Limits

- Claude ran each skill from its `SKILL.md` and `references/` files and the test prompt only. It could not see the expected findings.
- Several skills shared one session in each run, so they were not fully isolated from each other.
- Claude also compared the outputs with the expected findings. A person has not reviewed the scores.
- Each test ran once per version. Results can vary between runs.
- The 100-point scorecard was not used, because its categories need a practitioner's judgment.
