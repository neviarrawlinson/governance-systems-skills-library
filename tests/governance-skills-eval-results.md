# Governance Skills Evaluation Results

## Latest Run: 2026-12-23

All 17 skills reached the expected decision. The outputs covered 132 of 133 expected findings. The `grc-review-guide` run was not blind, so its 9 findings are weaker evidence than the others.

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
| control-framework-mapping | [Control framework mapping](test-case-control-framework-mapping.md) | Match: Not Ready | 9 of 9 | First run |
| control-testing-workpaper | [Control testing](test-case-control-testing.md) | Match: Not Effective | 7 of 7 | First run |
| audit-finding-remediation | [Audit finding and remediation](test-case-audit-finding-remediation.md) | Match: Do Not Close, overdue | 8 of 8 | First run |
| user-access-review | [User access review](test-case-user-access-review.md) | Match: Not Reliable | 8 of 8 | First run |
| policy-writing-review | [Policy writing and review](test-case-policy-writing-review.md) | Match: Not Ready | 8 of 8 | First run |
| grc-review-guide | [GRC review guide](test-case-review-guide.md) | Match: start with change review, connection blocked | 9 of 9 | Not a blind run. See below. |

The outputs are in [results/2026-12-23](results/2026-12-23/).

## What the First Run Found

- **Hold and Reject overlapped.** Two skills chose Reject where the test expected Hold. The skills now define both. Hold means the request could be approved once information is supplied. Reject means it must be redesigned.
- **Two expected decisions were wrong.** The CAB and policy exception tests describe requests that cannot be approved as designed, so the expected decision is now Reject. The CAB skill already told reviewers to reject misclassified changes.
- **Two findings were missed.** Third-party review now asks about periodic access review, and AI intake now asks about a synthetic data pilot and about disclosure of AI use.
- **Ratings were undefined.** Rating or decision standards were added to the change, CAB, RCA, policy exception, third-party, AI intake, and metrics skills.

The 8 changed skills were run again. The other 3 were not changed, so their first run stands.

## The Five Newest Skills

`control-framework-mapping`, `control-testing-workpaper`, `audit-finding-remediation`, `user-access-review`, and `policy-writing-review` were run once. The run also reported instructions that were unclear, such as how to count accounts that a review left out. Those instructions were clarified to match the choices made in the run. The skills were not run again after that.

## GRC Review Guide

The same Claude session wrote the skill and its test case, then ran the test. It knew the expected findings. This shows that the instructions can produce the expected output, but not that a fresh session would do so. A blind run is still needed.

## Method and Limits

- Except for `grc-review-guide`, Claude ran each skill from its `SKILL.md` and `references/` files and the test prompt only. It could not see the expected findings.
- Several skills shared one session in each run, so they were not fully isolated from each other.
- Claude also compared the outputs with the expected findings. A person has not reviewed the scores.
- Each test ran once per version. Results can vary between runs.
- The 100-point scorecard was not used, because its categories need a practitioner's judgment.
