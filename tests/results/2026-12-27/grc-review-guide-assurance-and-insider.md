**Do not start with item 1. Start with item 3, using `breach-notification-assessment`, because a notice period may already be running.** Item 1 can start today in parallel, and Merriden Hospitals can have an honest holding answer today (wording below). We have no SOC 2 report, so "SOC 2 compliant" does not go on the website.

**Nothing about item 3 goes in a team chat, and nobody asks around.** Those who know speak only to counsel and HR. Item 3 is masked below so that this output can be shared. Do not forward your original message with it. Give that message to counsel in full, including the parts left out here.

### Route Summary

Mode: Route  
Start With: `breach-notification-assessment`  
Primary Reason: About 9,000 patient records may have been exposed on Sunday, February 20, 2028. Legal and contract notice periods may already be running.  
New Connection Block: Blocked (Merriden Hospitals to the patient data warehouse). Glasswatch is Cannot Determine.

### Review Path

Three things matter most today: the possible exposure, the restricted referral to counsel, and the report due February 29.

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `breach-notification-assessment` | Item 3: patient records may have been exposed. It decides who must be told, and by when. | Nothing. Start with the facts known now. | Start Now |
| 1 | `insider-risk-program-review` (restricted) | A concern about a person, restricted. | Counsel and HR told today. Details go straight to counsel. | In Parallel |
| 1 | `records-legal-hold-review` (restricted) | Records must be preserved quietly. | Counsel sets the scope. | In Parallel |
| 1 | `compliance-obligations-register` | Item 2: the calendar is all green, but a duty that counsel's office says is due February 29 is not on it. The CEO plans to say that every duty is met. | The February 29 duty does not wait for this review. | In Parallel |
| 1 | `certification-readiness-assessment` | Item 1: a promised SOC 2 Type 2 date, and a public claim. | Scope, and what Sales promised in writing. RISK-812 is an input if the warehouse is in scope. | In Parallel |
| 1 | `privacy-impact-assessment` (Glasswatch) | Item 4: it records the screens of all staff. Screens may also show patient records. | Purpose, what is recorded, who can view it, how long it is kept | In Parallel |
| 1 | `insider-risk-program-review` (Glasswatch) | Item 4: a tool that watches staff needs limits on its use. | Same facts as the row above | In Parallel |
| 1 | `third-party-risk-review` (Glasswatch) | Item 4: no vendor approval was provided, so it is treated as a new vendor. | Vendor evidence, where recordings are stored | In Parallel |
| 2 | `board-risk-reporting` | Item 2: papers are due March 2 for the March 9 meeting. | Results so far from the notification and obligations reviews. If they are not finished, the paper says what is still being checked. | Waiting |
| 2 | `user-access-review` (patient data warehouse) | Item 5: finds why leavers kept access, and whether others did. | Counsel or the investigator agrees to the timing. Removing the 14 accounts does not wait. | Waiting |
| 3 | `privacy-impact-assessment` (Merriden connection) | Item 6: patient data may be shared in a new way. | Data, direction, and purpose of the connection. No result better than Hold while Blocked. | Waiting |
| 3 | `change-governance-review` (Merriden connection) | Item 6: a new connection to a production system. | A change request, the privacy result, and the block lifted | Waiting |
| - | `risk-register-builder` (RISK-812) | To confirm the rating after the accounts are removed, or to reassess it if the accounts were used or the possible exposure involves the same system. | Removal evidence and the log check | If Needed |
| - | `rca-governance-analysis` (possible exposure) | To explain the cause. | Counsel or the investigator agrees | If Needed |
| - | `third-party-risk-review` (Merriden) | Merriden is a customer, not a vendor. The two Merriden rows above cover the connection. | - | Not Needed |

### Findings Carried Forward

F1 to F3 are temporary references. Each needs a real ID in the system of record. Keep F2 in counsel's restricted file only.

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| F1 | About 9,000 patient records may have been exposed on February 20, 2028. | Observed in intake, item 3 (preliminary) | Not provided | Not rated | Not provided. Recommended: Privacy Officer or counsel | Not provided | Open | `breach-notification-assessment` |
| F2 | A concern about a person, restricted. | Restricted | Restricted | Not rated | Recommended: counsel | Today (recommended) | Open | `insider-risk-program-review` and `records-legal-hold-review`, both restricted |
| RISK-812 | 14 former staff still have accounts on the patient data warehouse. | Risk register | Patient data warehouse | High | Head of Data | January 31, 2028 (overdue by 22 days) | Open | `insider-risk-program-review` and `certification-readiness-assessment` |
| F3 | The yearly report of small health data breaches is not on the compliance calendar, and nobody has confirmed who must file it for the two 2027 breaches. | Observed in intake, item 2 (preliminary), from counsel's office | Compliance calendar | Not rated | Not provided. Recommended: Compliance lead | February 29, 2028 (7 days) | Open | `compliance-obligations-register` |

### Blocks and Conflicts

**Actions today. None of these waits for a review. Owners are recommendations.**

1. **Tell counsel and HR about item 3, in private.** Do this today, not later in the week. Counsel chooses an HR contact who does not depend on anyone involved. No chat message, interview, or visible change until counsel agrees. *Owner: you.*
2. **Save the logs quietly.** Cover the outbound email logs and the patient data warehouse access logs, and stop them from being overwritten. Tell only the people who must do it. *Owner: one security lead, chosen by counsel.*
3. **Tell the executive in charge about the possible exposure.** It is reported, but no record confirms it yet. That person decides today whether to tell the board chair. If it is confirmed, the chair is told at once and does not wait for the March 2 papers. *Owner: counsel, with you.*
4. **Settle the February 29 report.** Ask counsel who must file for the two 2027 breaches: the hospitals or Copperfield. Copperfield handles the data for hospitals, so the hospitals may be the ones who file. If so, confirm today that each affected hospital was told and has what it needs. If Copperfield files, or agreed to file for them, file by February 29. The February 20 event is separate from the 2027 report. *Owner: Compliance lead, with counsel.*
5. **Remove the 14 former staff accounts,** after the logs are saved. Keep proof of removal, and check whether any account was used after its owner left. *Owner: Head of Data, with IT.*
6. **Stop the website claim, and send no new promise about April 30.** *Owner: Head of Sales.*

**What cannot be approved yet**

| Item | State | What lifts it |
|---|---|---|
| Merriden connection to the warehouse (March) | **Blocked** by RISK-812, High | RISK-812 is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact. Or an authorized person accepts the risk in writing, and the acceptance is current and names this connection. If F1 involves the warehouse, it must also be closed, rated below High, or covered by such an acceptance. |
| Glasswatch switch-on (planned next week) | **On hold**. The connection state is Cannot Determine, because the systems it connects to are not named. | The privacy, insider risk, and vendor reviews all end with a result that allows it, and the systems are named and checked. It is not switched on early for any reason. |
| "SOC 2 compliant" on the website (planned this week) | **On hold** | `certification-readiness-assessment` ends and states which claim can be used. |
| SOC 2 Type 2 report by April 30 | **On hold** | The readiness review gives a date that can be kept. |
| "Every duty is met" to the board (March 9) | **On hold** | The obligations review supports it, and the February 29 duty is settled. |

The Merriden connection would probably add to the open weakness. It is likely to need new accounts on a system where old accounts are not removed.

**Records that conflict**

- The calendar shows 22 duties, all green. Counsel's office names a duty that is not on it. Green says nothing about duties that are missing.
- Sales promised a Type 2 report in 68 days. There is no auditor and no earlier report. A Type 2 report covers controls working over a period, usually several months, and the auditor then needs time to write it. April 30 does not look achievable. The readiness review must confirm this.
- RISK-812 was due January 31 and is still Open.

**Wording that can be used today (interim)**

- *To Merriden Hospitals, after counsel has read it:* "We do not have a SOC 2 report today, and we cannot confirm April 30. We are reviewing what is needed, and will give you a date that we can keep by [date]. In the meantime, we can discuss your specific security questions." Sales should make no statement about incidents.
- *Website:* Say nothing about SOC 2 for now.
- *CEO to the board:* "We are checking our list of legal duties. At least one possible duty was missing from it. We cannot yet say that every duty is met, and we will report the result when the check is complete." Counsel decides how the paper describes the possible exposure.

### Handoff Note

From: intake. To: `breach-notification-assessment`.  
References: F1 (temporary).  
Established: Copperfield Health Analytics is a US software company that handles patient records for hospitals. It was reported that about 9,000 patient records may have been exposed on Sunday, February 20, 2028. This is preliminary, and no log has been checked.  
Logs: The location is not confirmed. Likely sources are the outbound email logs and the patient data warehouse access logs. Ask the security lead whom counsel chooses.  
Open: F1, not rated, no owner recorded, no due date recorded. RISK-812 is open on the patient data warehouse (High, Head of Data, due January 31, 2028, overdue by 22 days). It is not known whether the warehouse is the source of the records.  
Block: The Merriden connection to the warehouse is Blocked until RISK-812 is closed with validated evidence, lowered below High on a confirmed fact, or accepted in writing for that connection. If F1 involves the warehouse, it must be resolved too.  
Question to answer: Must Copperfield notify the hospitals or anyone else, under law or contract, and by what date? Counsel gives any further facts.

### Missing Information

- When Copperfield first learned of the possible exposure. This may set the notice dates.
- Which hospitals' records are involved, whether Merriden is one of them, and what notice period each contract sets.
- What the records contain, whether they were encrypted, and which system they came from.
- For the two 2027 breaches: which hospitals were affected, when they were told, and who agreed to file.
- Whether any of the 14 accounts was used after its owner left. If so, that is a second possible incident.
- Whether the April 30 promise is in a signed contract.
- What Glasswatch connects to, whether it uses AI to judge staff, and whether a contract is signed. AI use would add `ai-governance-intake-review`.
- What data the Merriden connection would move, and in which direction.

### Recommended Next Action

**You: call counsel now, in private, and hand over everything you know about item 3.** On the same call, have counsel name one security lead to save the email and warehouse logs today, because they may be overwritten before the review ends. Then start `breach-notification-assessment` with the note above.
