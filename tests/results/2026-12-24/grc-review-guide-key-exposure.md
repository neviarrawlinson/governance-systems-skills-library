Start today with `breach-notification-assessment` for INC-3307, and replace the exposed key now without waiting for any review. The encryption, SOC report, vendor, and insurer work runs in parallel. Tidemark cannot be approved yet.

### Route Summary

Mode: Route  
Start With: `breach-notification-assessment`  
Primary Reason: The key to client documents was public for 3 hours, has not been changed, and nobody has checked the logs. Notice periods may already be running.  
New Connection Block: Blocked (Tidemark to the Case System, because of RISK-518)

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `breach-notification-assessment` (INC-3307) | Client documents may have been exposed | Nothing. Add the log results as they arrive. | Start Now |
| 1 | `encryption-key-management-review` | The key was exposed, and "All client data is encrypted" is unchecked | Nothing | In Parallel |
| 1 | `rca-governance-analysis` (INC-3307) | How the key became public, and why it was not replaced | Nothing | In Parallel |
| 1 | `incident-response-readiness-review` (February tabletop) | The insurer wants a statement by May 21, and there is no report | Exercise notes, attendee list, and scenario | In Parallel |
| 1 | `security-questionnaire-response` (insurer) | Fixed deadline of May 21 | Each answer waits for its review: encryption or incident response readiness | In Parallel |
| 1 | `soc-report-review` (Marlpit) | The renewal rests on "it's clean" | The full SOC 2 report | In Parallel |
| 1 | `vendor-monitoring-review` (Marlpit) | Non-renewal notice is due by June 2 | The renewal recommendation waits for the SOC report review. The rest can start. | In Parallel |
| 1 | `risk-register-builder` (RISK-518) | High risk, 14 days overdue | A status update from the IT Operations Manager | In Parallel |
| 1 | `third-party-risk-review` (Tidemark) | New vendor with a new connection | Vendor documents. Request them now. The result cannot be better than Hold. | In Parallel |
| 2 | `risk-register-builder` (INC-3307) | Rate F1 and F2 together, because the failures compound | RCA and log results | Waiting |
| 2 | `privacy-impact-assessment` (Tidemark) | A reporting tool on the Case System would probably read clients' personal data | The data fields that Tidemark would read | Waiting |
| - | `vendor-contract-security-review` | Marlpit's terms must change, or Tidemark sends a draft contract | Marlpit monitoring result, or the Tidemark draft | If Needed |

Three things matter most today: the key and its logs, the notification assessment, and the encryption review.

### Findings Carried Forward

F1 to F3 are temporary references. They need real IDs in your system of record.

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-518 | Service accounts have no owners | Risk register | Case System | High | IT Operations Manager | April 20, 2027 (overdue by 14 days) | Open | `risk-register-builder`, `third-party-risk-review` |
| F1 | The storage key for client documents was public for 3 hours and has not been replaced | Observed in intake, INC-3307 (preliminary) | Client document storage (exact name not provided) | Not rated | Not provided | Not provided | Open | `breach-notification-assessment`, `encryption-key-management-review`, `rca-governance-analysis` |
| F2 | Access logs were not reviewed after the key was exposed, so access to client documents is unknown | Observed in intake, INC-3307 (preliminary) | Client document storage (exact name not provided) | Not rated | Not provided | Not provided | Open | `breach-notification-assessment`, `rca-governance-analysis` |
| F3 | The February tabletop has no written report | Observed in intake, item 2 (preliminary) | Incident response plan | Not rated | Not provided | Not provided | Open | `incident-response-readiness-review` |

### Blocks and Conflicts

**Cannot be approved yet**

- **Tidemark purchase and connection.** Do not sign a contract or create the service account. It would add another service account to a system where they already have no owners.
  - *Lifted by a fix:* RISK-518 is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact.
  - *Lifted by acceptance:* an authorized person accepts the risk in writing. The acceptance must be current and must cover the Tidemark connection.
  - *Also needed:* the vendor and privacy reviews. If the exposed key opens Case System storage, F1 and F2 must be resolved or accepted too.
  - *May continue:* collecting documents, negotiating terms, or a demo with synthetic data.
- **Marlpit renewal.** Do not commit, and do not let June 2 pass by default. The SOC report review and the monitoring review come first. Recommended dates: SOC report review by May 21, and a renewal decision by May 28.
- **Both insurer statements.** Neither can be sent as written. Each waits for its review.

**Statements that the records do not support**

- **"All good now" (INC-3307).** Removing the post does not disable the key. Anyone who copied it may still be able to use it.
- **"All client data is encrypted."** Nobody has checked this. Encryption also does not protect data from someone who holds a usable key.
- **"Our incident response plan was tested this year."** A tabletop was held, but no record shows what it tested or found.
- **"It's clean, so renew."** A clean opinion can still come with exceptions. It also may not cover your product, your dates, or the controls that you must run.

**Interim wording for the insurer**

> We held an incident response tabletop exercise in February 2027. We are documenting its scope and results. We are also verifying how client data is encrypted, and will confirm the scope when that work is complete.

Before sending it, confirm the February date. Ask counsel or your broker whether INC-3307 must be reported or disclosed to the insurer at the same time.

### Handoff Note

From: intake. To: `breach-notification-assessment`.  
References: INC-3307, F1, F2.  
Established (as reported): On Friday, April 30, 2027, a developer posted the storage key for client documents to a public code site. It was removed after 3 hours. The key has not been changed, and the logs have not been reviewed.  
Open: F1 and F2. Both are not rated, with no owner or due date.  
Block: Tidemark's connection to the Case System is Blocked by RISK-518. This does not delay the assessment.  
Question to answer: Were client documents accessed or exposed, who must be told, and by when? Cover state law, client confidentiality duties, funder and client contracts, and the insurance policy.

### Missing Information

- What the key opens, whether it can read, change, or delete, and whether it still works.
- Whether access logs exist for April 30 to now, and how long they are kept.
- Whether the storage is part of the Case System or hosted by Marlpit. This could widen the block and the Marlpit review.
- Whose documents are stored, what personal data they hold, and in which states those people live.
- What the insurance policy and contracts say about incident notice.
- Marlpit's full SOC 2 report, including its period, scope, and exceptions, and whether the contract renews automatically.
- Which data Tidemark would read.

### Recommended Next Action

Today, the IT Operations Manager (recommended owner) should preserve the storage logs, replace the exposed key and disable the old one, and then check the logs for access since April 30. The same person should tell the executive in charge and counsel today that client documents may have been exposed, so the notification assessment can start.
