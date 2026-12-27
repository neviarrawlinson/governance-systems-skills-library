# Handoff Guide

## Findings Record

| Field | Rule |
|---|---|
| Ref | The ID in the system of record. Use F1, F2, and so on only until one exists. |
| Finding | One sentence that states the condition, not the fix. |
| Source | The review or ticket that found it. Use "Observed in intake" with the ticket ID for a routing observation. |
| System | The exact system name. This field drives the new connection block. |
| Residual Risk | The rating as recorded, or "Not rated". Show both ratings if one was lowered without a supported fact. |
| Owner | A named person or role, or "Not provided". |
| Due | The date as recorded. Add "overdue" and the number of days if it has passed. |
| Status | Open, In Progress, Ready for Validation, Risk Accepted, or Closed. Use "Recorded as Closed, carried as Open" when the closure has no validated evidence. |
| Goes To | The next skill that must consider it. List more than one only if they start together. |

Keep related records linked: incident to change, risk to incident, exception to risk, and evidence to control.

## Decision Translation

Skills use different words for a decision. Use this table to decide what happens next.

| Effect | Decisions that have it |
|---|---|
| Proceed | Ready, Approve, Accept, Reliable, Effective, Ready to Use, Ready for Approval, Ready to Send, Proven, No Notice on Current Facts, Controlled, Report, No Action, Control Deficiency, Criterion Met, Continue, Dispose, Ready to Present, Rely, Adequate, Ready to Run, Working, No Hold on Current Facts, Lift, Protected, Ship, Secure, Would Detect |
| Proceed with tracked conditions | Ready with Conditions, Approve with Conditions, Conditionally Approve, Reliable with Exceptions, Effective with Exceptions, Usable with Corrections, Ready with Changes, Ready with Corrections, Partly Proven, Prepare Notices, Partly Controlled, Report with Corrections, Plan, Monitor, Treat by Date, Continue with Actions, Dispose in Part, Improve, Rely with Actions, Ready with Actions, Adequate with Actions, Limited Reliance, Working with Gaps, Lift in Part, Protected with Actions, Ship with Conditions, Secure with Actions, Would Detect with Gaps |
| Act now, with a deadline | Notify Now, Act Now, Preserve Now, Preserve as a Precaution, Refer Today |
| Stop until supplied | Hold, Not Ready, Not Concluded, Not Assessed, Return for Revision, Cannot Determine, Unproven, Cannot Conclude, Criterion at Risk, Treat Before Go-Live, Do Not Dispose, Restrict, Keep, Check First |
| Stop and redesign | Reject, Not Effective, Not Reliable, Decline, Do Not Close, Falls Short, Not Controlled, Do Not Report, Redesign, Exit, Do Not Rely, Not Adequate, Not Ready to Run, Not Working, Not Protected, Do Not Ship, Not Secure, Would Not Detect |
| Send to someone with authority | Escalate, Significant Deficiency, Material Weakness, Criterion Not Met |

A condition is a finding. Carry it forward with an owner and a due date.

For Limited Reliance, only the needs and dates that are named may proceed. For Do Not Rely, get other evidence. It says nothing about whether the vendor should stay. For Not Ready on an incident response plan, use the stopgaps now. For Restrict, the current service continues. Only growth, or the data or access that is limited, stops. For Dispose in Part, only the sets that are named may go. For Keep or Not Working on a legal hold, nothing in scope may be destroyed, and the sources that still delete are stopped today. Lift does not permit deletion. For Do Not Ship, the block covers the new version only, so a weakness that is already live needs its own fix. For Not Secure, only the named accounts are affected, and what is open is closed today. For Would Not Detect, "no incidents" cannot be reported. Refer Today goes to an independent person and not into a widely shared record. For Not Ready on an audit or certificate, the promised date and the claim are both on hold until the plan changes. For Not Reliable on an obligations register, no statement can rest on it, and late duties are done now.

If a skill returns both a status and a decision, follow the decision. For example, Not Ready with Reject means stop and redesign.

## What Each Result Does Not Prove

- Evidence that is ready to send does not prove that the control works.
- A framework mapping does not prove that a control operates.
- A complete RCA does not prove that its corrective actions are done.
- A CAB approval does not prove that the change was validated.
- A vendor approval does not cover AI-specific terms.
- A finished RCA does not mean that the required notices were sent.
- A closed patch ticket does not prove that the weakness is gone.
- A severity rating does not fix the control.
- An approved audit plan does not mean that every high risk is covered.
- A completed risk assessment does not mean that the risks were treated or accepted.
- An AI intake approval does not show that the model performs well.
- A signed contract does not show that the vendor does what it says.
- A clean SOC opinion does not mean that there were no exceptions.
- A SOC report that supports one need does not support another product, another date, or the controls that you must run.
- A tabletop exercise does not prove that backups, tools, or contacts work.
- Encryption does not protect data from someone who can use the key.
- A legal hold notice does not prove that the systems stopped deleting.
- A badge log does not show who followed someone through the door.
- A clean scan covers one version on one day.
- A high posture score does not show that sensitive data is private.
- A log that is collected does not show that anyone read it.
- A year with no reports does not show that there was no fraud.
- A readiness review does not show what the auditor will conclude.
- A promise of a report is not a report.
- A register that is all green says nothing about duties that are not on it.
- An insider risk program that found nothing does not show that nothing happened.
- A retention period that has ended does not permit deletion while a legal hold applies.
- A complete training record does not show that people behave differently.
- A reliable asset inventory does not mean that the assets are secure.
- A board paper that was presented does not mean that the board accepted a risk. The minutes must say so.
- A completed backup does not prove that the service can be recovered.
- A vendor approval does not replace a privacy assessment, and a privacy assessment does not approve the vendor.
- An answer sent to a customer does not prove the control. It is a claim that needs evidence.
- An approved exception does not close the finding or risk behind it.

## Handoff Note Pattern

```text
From: [review completed, or intake]. To: [next skill].
References: [IDs of linked records].
Established: [facts that a record supports].
Open: [reference, finding, residual risk, owner, due date].
Block: [state, and what lifts it].
Question to answer: [the decision the next review must reach].
```
