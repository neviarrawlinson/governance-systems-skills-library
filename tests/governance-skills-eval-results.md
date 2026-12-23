# Governance Skills Evaluation Results

## Latest Run: 2026-12-23

All 11 skills reached the expected decision. The outputs covered 83 of 84 expected findings.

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

The outputs are in [results/2026-12-23](results/2026-12-23/).

## What the First Run Found

- **Hold and Reject overlapped.** Two skills chose Reject where the test expected Hold. The skills now define both. Hold means the request could be approved once information is supplied. Reject means it must be redesigned.
- **Two expected decisions were wrong.** The CAB and policy exception tests describe requests that cannot be approved as designed, so the expected decision is now Reject. The CAB skill already told reviewers to reject misclassified changes.
- **Two findings were missed.** Third-party review now asks about periodic access review, and AI intake now asks about a synthetic data pilot and about disclosure of AI use.
- **Ratings were undefined.** Rating or decision standards were added to the change, CAB, RCA, policy exception, third-party, AI intake, and metrics skills.

The 8 changed skills were run again. The other 3 were not changed, so their first run stands.

## Method and Limits

- Claude ran each skill from its `SKILL.md` and `references/` files and the test prompt only. It could not see the expected findings.
- Several skills shared one session in each run, so they were not fully isolated from each other.
- Claude also compared the outputs with the expected findings. A person has not reviewed the scores.
- Each test ran once per version. Results can vary between runs.
- The 100-point scorecard was not used, because its categories need a practitioner's judgment.
