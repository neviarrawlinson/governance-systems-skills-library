Start `breach-notification-assessment` today, for both the missing laptop and the live Member Portal fault. Run the legal hold, physical security, and secure software reviews beside it. Before any of that, **stop tonight's clean-up**. Version 7.0 is not ready for a yes on Thursday, and Fernlight cannot be connected yet.

### Route Summary

Mode: Route  
Start With: `breach-notification-assessment`  
Primary Reason: A laptop is gone from the records office, and signed-in members can open other members' files in the live portal. Either may have exposed personal data, so notice periods may already be running.  
New Connection Block: Blocked (Fernlight to Member Portal; RISK-602 is open with High residual risk)

### Review Path

The three that matter most today are the breach assessment, the legal hold review, and the emergency fix to version 6.

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `breach-notification-assessment` (INC-4410, laptop) | A device that may hold sensitive data was taken or lost on September 12 | Nothing to start. Then: what was on the laptop, whether it was encrypted, and whether papers are missing | Start Now |
| 1 | `breach-notification-assessment` (Member Portal version 6) | The fault could open members' files, and nobody has reported checking the logs | Nothing to start. Then: access logs, and how long the fault has been live | Start Now |
| 1 | `records-legal-hold-review` | The lawyer's letter of September 13 alleges a firing for reporting expense fraud | The letter. Stopping deletion does not wait for this review | In Parallel |
| 1 | `change-governance-review` (version 6 fix, emergency path) | The weakness is live now. Holding version 7.0 does not fix it | A fix, or a way to switch off file access | In Parallel |
| 1 | `physical-security-review` (INC-4410) | Break-in through a side door of the records office | Door, alarm, and camera records | In Parallel |
| 1 | `secure-software-development-review` (version 7.0) | You build the software, and a tester found a serious access fault | The tester's report and the version 7.0 test results | In Parallel |
| 1 | `third-party-risk-review` (Fernlight) | New vendor and a new connection. Least urgent of this group | Vendor evidence, data to be shared, and access requested. The result cannot be better than Hold while the block stands | In Parallel |
| 2 | `change-governance-review` (version 7.0) | Production release due at the change board on Thursday, September 16 | Secure software review result | Waiting |
| 2 | `data-classification-retention-review` (yearly clean-up) | Old mailboxes and finance records are to be erased | Hold review result: which people, records, and dates must be kept | Waiting |
| 2 | `risk-register-builder` (Member Portal) | An access fault and no working monitoring on the same system need a combined rating | Log findings from the breach assessment, and the confirmed fault from the software review | Waiting |
| 3 | `cab-readiness-check` (version 7.0) | The board must decide on the release | Change review of version 7.0 | Waiting |
| - | `privacy-impact-assessment` (Fernlight) | Applies if Fernlight will receive or collect members' personal data, which is likely for a survey tool. It can then run beside the vendor review | List of data to be shared | If Needed |
| - | `vendor-contract-security-review` (Fernlight) | Applies when there is a draft contract. Terms can be negotiated, but not signed | Draft contract | If Needed |
| - | `rca-governance-analysis` (INC-4410) | Only if the physical security review does not explain the break-in | Physical security result | If Needed |
| - | `rca-governance-analysis` (Member Portal) | If the logs show that files were opened, or to explain how the fault reached the live version | Log findings | If Needed |
| - | `vulnerability-management-review` | It covers bought software and running systems. You build this portal, so the secure software review covers the fault | - | Not Needed |

### Findings Carried Forward

F1 and F2 are temporary references. Each needs a real ID in your system of record. Items observed in intake are preliminary until the named review confirms them.

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| F1 | A signed-in member can open other members' files | Tester report, as described in the request | Member Portal, version 6 (live) and version 7.0 | Not rated | Not provided | Not provided | Open | `breach-notification-assessment`, `change-governance-review` (version 6 fix), `secure-software-development-review`, `third-party-risk-review` |
| RISK-602 | The Member Portal has no working monitoring | Risk register | Member Portal | High | Head of Digital | October 1, 2027 (17 days left) | Open | `breach-notification-assessment`, `secure-software-development-review`, `third-party-risk-review` |
| INC-4410 | A laptop is missing after the break-in, and its contents are not known | Incident record | Laptop, records office | Not rated | Not provided | Not provided | Open | `breach-notification-assessment`, `physical-security-review` |
| F2 | Someone got into the records office through a side door | Observed in intake, INC-4410 | Records office | Not rated | Not provided | Not provided | Open | `physical-security-review` |

F1 and RISK-602 are separate but linked. If someone misused F1, the missing monitoring means you may not have been warned. `risk-register-builder` should rate them together once the first facts are in.

### Blocks and Conflicts

**Actions today. None waits for a review. Owners are recommendations.**

1. **Stop tonight's clean-up, both mailboxes and finance records.** Get written confirmation that the job is off, and pause any other automatic deletion that could reach the former clerk's mail, finance records, or HR records. *Head of IT, instructed by legal counsel.*
2. **Fix the live version 6, or switch off members' file access until it is fixed.** *Head of Digital.*
3. **Save the Member Portal logs before they are overwritten.** Do this before the fix, if it causes no delay. *Head of Digital.*
4. **Deal with the laptop as possible data exposure.** Disable its access and the user's sessions, and find out whose it was, what it held, and whether it was encrypted. Do not wipe it remotely until counsel agrees. *Head of IT.*
5. **Secure the side door, save camera and alarm records, and check whether papers are missing.** Photograph the damage before repair. *Facilities.*
6. **Tell the executive in charge about both possible exposures and the letter.** That person decides whether to tell the board chair. *Whoever leads these reviews.*

**What cannot go ahead**

| Blocked | Planned for | What lifts it |
|---|---|---|
| Clean-up of mailboxes and finance records | Tonight, September 14 | The hold review names what must be kept, then the data review names the sets that may go |
| Approval of version 7.0 | Thursday, September 16 | F1 is fixed and retested in version 7.0, and the software and change reviews are complete. If not, take it off Thursday's agenda |
| Connecting Fernlight, or signing its contract | Next month | See below |

**Fernlight.** Both open findings on the Member Portal must be dealt with:

- RISK-602: closed with validated evidence, or lowered below High on a confirmed fact.
- F1: closed with validated evidence, or rated below High.
- Or, for either one, a current written acceptance by an authorized person that specifically covers the Fernlight connection.

The connection would add to the weakness: another route to the portal, with nobody able to see misuse. A trial with made-up data, not connected to the portal, may continue. Meeting the October 1 due date does not lift the block without that evidence.

**Records and claims that conflict**

- "The retention schedule allows it" against the lawyer's letter. An expired retention period does not permit deletion of records needed for a claim. The clerk's mailbox and old finance records could both be relevant.
- "It's only a laptop" against INC-4410. Nobody has said what was on it. A new lock does not answer that.
- Holding version 7.0 against the live fault. Delay protects nobody, because version 6 has the same fault.

### Handoff Note

From: intake (no review completed). To: `breach-notification-assessment`.

**References:** INC-4410, F1 (temporary), RISK-602.

**Established from the request, not yet checked against source records:** On Sunday, September 12, 2027, someone broke into the records office of Copperfield Housing Association, a U.S. nonprofit, through a side door. A laptop is missing. Separately, a tester found that a signed-in member can open other members' files in Member Portal version 7.0. Live version 6 has the same fault.

**Open:** INC-4410, contents and encryption of the laptop unknown, not rated, no owner. F1, live, not rated, no owner. RISK-602, no working portal monitoring, High, Head of Digital, due October 1, 2027. With no monitoring, a lack of alerts does not show that nobody misused the fault.

**Block:** Fernlight is blocked from the Member Portal until RISK-602 and F1 are resolved or specifically accepted.

**Question to answer:** For each event separately, was personal data exposed or could it have been, who must be told (people, regulators, funders, insurer, contract partners), and by what date, counting from when Copperfield first knew?

### Missing Information

- Laptop: its user, the data on it, encryption, and whether it can still sign in to anything.
- Records office: whether papers were taken or seen, and whether any relate to the former clerk or the finance records.
- Portal: what the members' files contain, when the fault went live, when the tester found it, and whether usable logs exist.
- States where affected people live, and any notice terms in funder, partner, or insurance contracts.
- The letter: the dates and people it names, and any reply date or demand to keep records.
- Clean-up: its start time, whether any part has already run, and whether backups expire too.
- Fernlight: what data it would use, and what access it needs.

### Recommended Next Action

The Head of IT should cancel tonight's clean-up now and confirm it in writing to legal counsel, because deleted records may be lost for good. The privacy lead or counsel should then start `breach-notification-assessment` today, using the note above.
