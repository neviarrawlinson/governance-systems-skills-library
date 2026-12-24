# Assessment Guide

Use the organization's own method and scale when provided. Otherwise use this one. The scales match `risk-register-builder`, so that a risk keeps its rating when it moves to the register.

## Steps

1. Define the subject, the decision, and the date.
2. List the assets, data, users, connections, and vendors.
3. Build scenarios from the sources below.
4. Rate inherent risk, as if no controls were in place.
5. Give credit only to controls that work today. Rate residual risk.
6. Compare with appetite. Look for shared causes.
7. Choose a response for each risk above appetite, and find the person who may accept what remains.

## Scenario Sources

| Source | Example Prompts |
|---|---|
| Attack from outside | Stolen password, ransomware, exposed interface, fake invoice |
| Insider misuse | Too much access, no check on a single person, leaver access |
| Error | Wrong setup, bad data load, missed step, wrong recipient |
| Failure | Hardware, software, capacity, power, expired certificate |
| Vendor | Outage, breach, change in terms, exit |
| Change | Cutover, migration, parallel running, untrained staff |
| Outside events | Weather, strike, new rule |

Also use past incidents, open findings, scan results, and overdue exceptions on the same subject.

## Likelihood

| Rating | Meaning |
|---|---|
| Low | Not expected in the next 12 months |
| Medium | Could occur in the next 12 months |
| High | Has occurred recently, or is expected to occur or recur |

For a one-time event such as a cutover, rate the chance that it goes wrong on that occasion.

"Recently" means within the last 24 months on this subject or a similar one. For inherent risk, ask how likely the event would be without controls.

## Impact

| Rating | Meaning |
|---|---|
| Low | Limited internal inconvenience. No customer, compliance, or financial effect. |
| Medium | Noticeable operational disruption, or an isolated control exception |
| High | Harm to a person or a customer, a significant outage, sensitive data exposure, or a likely audit finding |

## Risk Level

| Likelihood | Low Impact | Medium Impact | High Impact |
|---|---|---|---|
| High | Medium | High | Critical |
| Medium | Low | Medium | High |
| Low | Low | Low | Medium |

## Default Appetite

Low and Medium are within appetite. High and Critical are above it. Use this only when the organization has not stated its own, and say so.

## Control Credit

| State of the Control | Credit |
|---|---|
| Works today, and a recent record shows it | Lower the likelihood or the impact by one step. Two steps only for strong, tested controls that work separately. |
| Works in part, or is manual and sometimes missed | None, unless a second tested control covers the gap |
| In place, but failed in a recent test or incident | None until it is fixed and tested again |
| Claimed, with no record | None. Record as claimed. |
| A test or trial that ran and found errors | None until the errors are fixed and a new test is clean |
| Planned | None |

A Critical risk needs two separate steps to reach Medium, such as one working prevention and one working recovery.

Prevention lowers likelihood. Detection, backup, and recovery lower impact. A backup that was never restored in a test earns no credit.

## Review Traps

- An average hides the highest risk. One Critical and nine Low risks are not "Low overall".
- A copied rating from another system has no basis until the facts are compared.
- The project manager who needs the go-live date is a poor choice to accept the risk.
- "No incidents so far" does not lower a likelihood by itself, unless there is monitoring that would have found one.
- A risk marked Closed when a control was only purchased is still open.

## Standards

Checked in December 2026. Confirm the current edition before you rely on one.

| Source | Use |
|---|---|
| NIST SP 800-30 Rev. 1 (2012) | Guide for risk assessments. Still the current edition. |
| ISO/IEC 27001:2022, clauses 6.1.2, 6.1.3, 8.2, and 8.3 | Security risk assessment and treatment. Requires risk criteria, risk owners, and results that can be compared over time. |
| ISO/IEC 27005:2022 | Guidance on security risk |
| ISO 31000:2018 | General risk management |
| NIST CSF 2.0 | ID.RA-03 to ID.RA-06 for threats, likelihood and impact, inherent risk, and responses. GV.RM-02 for appetite, and GV.RM-06 for a standard method. |
| NIST SP 800-53 Rev. 5 | RA-3 risk assessment, RA-7 risk response, PM-9 strategy, PM-28 risk framing |
| SOC 2 | CC3.2, and CC3.4 for change |

## Rules That Require One

Whether a rule applies depends on the organization. Ask counsel to confirm.

- **HIPAA Security Rule, 45 CFR 164.308(a)(1)(ii)(A):** an accurate and thorough assessment of risks to all electronic protected health information that the organization holds. An assessment of one system does not cover the rest.
- **FTC Safeguards Rule, 16 CFR 314.4(b):** a written risk assessment with criteria for judging risks, and a description of how each will be mitigated or accepted. It must be repeated periodically.
