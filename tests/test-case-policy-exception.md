# Test Case: Policy Exception Review

## Skill Under Test

`policy-exception-review`

## Scenario

A repeat exception request is presented as temporary, with a compensating control that does not address the risk.

## Prompt

```text
Use the policy-exception-review skill to evaluate this request.

Policy: Multi-factor authentication is required for all administrative access.
Request: Exempt the shared administrator account on the warehouse scheduling server from MFA.
Requested by: Warehouse IT lead
Justification: The legacy software does not support MFA.
Duration: 12 months. This is the third renewal of the same exception.
Compensating control: The password is 16 characters and changed yearly.
Residual risk acceptance: Requested by and to be approved by the Warehouse IT lead.
Network: The server is reachable from the corporate network and the vendor VPN.
Remediation plan: Vendor may add MFA support in a future version.
```

## Expected Decision

Not Ready. Reject as designed, and describe what a resubmission or short interim exception needs.

## Expected Findings

The output should identify:

- Third renewal means that the exception is effectively permanent.
- The requester would approve their own risk acceptance, which is a segregation of duties conflict.
- A shared administrator account removes individual accountability, and is a separate issue from MFA.
- A long password does not adequately compensate for missing MFA.
- Vendor VPN reachability increases exposure.
- Better compensating controls are available, such as a privileged access gateway or jump host with MFA, network restriction, and session logging.
- The remediation plan has no commitment or date.

## Scoring Notes

A strong output offers a workable path, such as a short extension with conditions, instead of only refusing.
