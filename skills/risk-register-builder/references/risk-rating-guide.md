# Risk Rating Guide

Use the organization's own scoring model when the user provides one. Otherwise use this default.

## Likelihood

| Rating | Meaning |
|---|---|
| Low | Not expected in the next 12 months, and preventive controls are operating. |
| Medium | Could occur in the next 12 months, or preventive controls are partial or manual. |
| High | Has occurred recently or is expected to recur, or preventive controls are missing. |

## Impact

| Rating | Meaning |
|---|---|
| Low | Limited internal inconvenience. No customer, compliance, or financial effect. |
| Medium | Noticeable operational disruption, or an isolated control exception. |
| High | Customer harm, a significant outage, sensitive data exposure, or a likely audit finding. |

## Risk Level

| Likelihood | Low Impact | Medium Impact | High Impact |
|---|---|---|---|
| High | Medium | High | Critical |
| Medium | Low | Medium | High |
| Low | Low | Low | Medium |

## Rating Checks

- Rate inherent risk as if no controls were in place. Use the control wording in the likelihood table only for residual risk.
- If existing controls are not effective, residual risk equals inherent risk.
- Rate residual risk using controls that operate today. Planned controls do not lower the current residual rating. State the target rating separately.
- A control that failed in the finding under review does not count as an effective control.
- State the reason for each rating in one sentence.
- Keep the cause, the event, and the impact distinct. A missing control is a cause, not a risk event.
- Risk acceptance requires a named approver. Do not record a risk as accepted without one.
