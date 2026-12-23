# Sample Output: AI Governance Intake Review

### Governance Decision Summary

Status: Not Ready  
Overall Risk: High  
Recommended Decision: Hold

### Key Findings

- The proposed AI tool may process customer data and occasional health-related information.
- No DPA, security review, or data retention assessment has been completed.
- Recording, transcription, and generated notes introduce privacy, consent, retention, and access control considerations.

### Missing or Weak Areas

| Area | Issue | Required Fix | Owner / Reviewer |
|---|---|---|---|
| Privacy | Customer and sensitive information may be processed | Complete Privacy/Legal review and DPA | Legal / Privacy |
| Security | No vendor security review | Review SOC 2/security evidence and admin controls | Security |
| Data Retention | Retention and training use unknown | Confirm retention, deletion, and model training terms | Vendor owner |
| Human Oversight | No output validation process | Define reviewer and prohibited uses | Business owner |

### Governance Notes

AI intake is not ready for pilot approval. The use case involves customer support calls and potentially sensitive information, so Security, Privacy, Legal, and business ownership review are required before any pilot activity.

### Required Follow-Up Actions

1. Hold the pilot planned for next week.
2. Complete Security, Privacy, and Legal review, including the DPA.
3. Get written terms for retention, deletion, and model training use.
4. Define participant notice and consent for recorded calls.
5. Name a business owner and a human review step for generated notes.

### Questions for the Requester

- Does the vendor use recordings or transcripts to train models?
- How long are recordings, transcripts, and summaries kept, and who can access them?
- Can the pilot use internal calls that contain no customer information?
