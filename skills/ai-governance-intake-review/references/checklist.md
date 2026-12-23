# AI Governance Intake Review Checklist

Use this checklist to perform a structured review before approval, submission, escalation, or closure.

## Use Case and Ownership
- [ ] What AI tool, model, or workflow is being proposed?
- [ ] What business problem does it solve?
- [ ] Who owns the use case and ongoing monitoring?

## Data Classification
- [ ] What data will be entered, processed, stored, or generated?
- [ ] Does the use involve customer data, PHI, PII, financial data, employee data, confidential business data, or regulated information?
- [ ] Will prompts or outputs be retained by a vendor?

## Risk and Impact
- [ ] Could the AI output affect customers, employees, compliance decisions, financial decisions, access, health, legal matters, or production systems?
- [ ] What happens if the output is wrong, biased, incomplete, or unauthorized?

## Human Oversight
- [ ] Is a human reviewer required before use?
- [ ] Who validates the output?
- [ ] Are prohibited uses or approval boundaries defined?
- [ ] Will people affected by or relying on the output know that AI produced it?

## Vendor and Security Review
- [ ] Is this a third-party AI service, embedded feature, internal model, or automation?
- [ ] Are terms, data retention, admin controls, logging, SSO, and security evidence reviewed?

## Governance Decision
- [ ] Should the use case be approved, conditionally approved, sent to security/privacy/legal, piloted, or rejected?
- [ ] What conditions or controls are required?
- [ ] Could a limited pilot use synthetic or de-identified data outside production while reviews finish?
