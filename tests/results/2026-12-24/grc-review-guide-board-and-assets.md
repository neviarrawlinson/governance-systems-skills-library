**Start with `asset-inventory-review`. The incident, training, risk, and vendor reviews can start alongside it, and the board paper comes last.** Do not write only an executive summary. A board paper needs `board-risk-reporting`, and the 96% patch figure cannot be used until someone establishes how many servers you have. The paper must still go out by April 15, even if some checks are unfinished.

### Route Summary

Mode: Route  
Start With: `asset-inventory-review`  
Primary Reason: The 96% patch figure depends on a server count that nobody can give. The patch review and the board paper both need that count.  
New Connection Block: Blocked. Lodestar would connect to the Signal Control System, which has an open High residual risk (RISK-377).

### Review Path

The dates in this table are recommendations, except the April 15 paper deadline and the April 22 meeting.

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `asset-inventory-review` | Two teams keep different server lists, and the patch figure relies on them. | Both lists, and an independent source to compare them with. Aim for a first result by April 9. | Start Now |
| 1 | `rca-governance-analysis` (INC-2811) | A clerk paid a fake invoice of $54,000. The review must cover the payment process, not only the clerk. | Incident record, invoice, and payment approval trail | In Parallel |
| 1 | `security-awareness-training-review` | The 99% completion figure is going to the board, and INC-2811 began with a fake invoice. | Training report, staff list, and course content for accounts payable | In Parallel |
| 1 | `risk-register-builder` (RISK-377) | The risk is High, open, and 5 days overdue. | Update from the Operations Director | In Parallel |
| 1 | `third-party-risk-review` (Lodestar) | It is a new cloud vendor that would connect to the Signal Control System. | Vendor documents, which can be requested now. The result cannot be better than Hold while the block stands. | In Parallel |
| 2 | `vulnerability-management-review` | It must confirm or correct the 96% figure. | A tested server list, and patch data. Aim for April 13. | Waiting |
| 2 | `risk-register-builder` (INC-2811) | Any payment fraud exposure that remains needs a risk entry. | The cause and control gaps from the RCA | Waiting |
| 3 | `board-risk-reporting` | The board asked for a cyber risk paper. | The results above, or a clear note of what is still being checked. **Papers are due April 15** for the April 22 meeting. | Waiting |
| - | `breach-notification-assessment` (INC-2811) | IT confirmed that no mailbox or data was accessed. A contract or insurance policy may still require notice. | Check of the insurance policy and contracts | If Needed |
| - | `vendor-contract-security-review` (Lodestar) | It applies once there is a draft contract. The signature waits for this review and the vendor review. | Draft contract | If Needed |
| - | `executive-grc-summary` | Your manager asked for it, but it is for updating management. This paper is for the board. | - | Not Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| RISK-377 | Vendors have remote access to the Signal Control System with shared passwords. | Risk register | Signal Control System | High | Operations Director | March 31, 2027 (overdue by 5 days) | Open | `risk-register-builder`, `third-party-risk-review` |
| INC-2811 | A fake invoice of $54,000 was paid on March 30. The cause and any payment control gap are not yet established. | Incident record | Accounts payable process (system not provided) | Not rated | Not provided | Not provided | Open (assumed, because no status was given) | `rca-governance-analysis`, `security-awareness-training-review` |
| F1 | There is no agreed server list. Two teams keep different lists, and the total is unknown. | Observed in intake (no ticket ID; preliminary) | Servers (names not provided) | Not rated | Not provided | Not provided | Open | `asset-inventory-review` |

F1 is a temporary reference. It needs a real ID in your system of record.

### Blocks and Conflicts

**Lodestar cannot be approved, signed, or connected to the Signal Control System yet.**

- **Why:** RISK-377 is open with High residual risk. Lodestar would add another outside vendor connection to a system where vendor access is already weak. It could also add another account or password.
- **Lifted by a fix:** RISK-377 is closed with validated evidence, or its residual risk is lowered below High on a confirmed fact.
- **Lifted by acceptance:** A person with authority accepts the risk in writing. The acceptance must be current and must cover the Lodestar connection by name.
- **After the block lifts:** The purchase still needs the vendor review and a contract review.
- **What can continue:** Gathering vendor documents, and work that does not touch the Signal Control System. The server count should not wait for Lodestar.

**The 96% patch figure cannot go in the paper as a fact.** A percentage needs a known total, and the two lists disagree.

**The 99% training figure has not been checked.** Even if it is correct, it shows only that people finished a course. It does not show that accounts payable staff were taught about fake invoices, or that the training works. Do not present it as proof of protection next to INC-2811.

**RISK-377 is past its due date and still Open.** The paper must not describe it as resolved or on schedule.

**Interim wording that can be used today:**

> *Interim, as of April 5, 2027.* We cannot yet report a reliable server patch rate, because our server lists do not agree. We are checking the lists, and will report a confirmed figure when that work is done.
>
> On March 30, a fake invoice of $54,000 was paid (INC-2811). IT confirmed that no mailbox or data was accessed. The cause has not yet been reviewed.
>
> The training report shows that 99% finished the yearly training. We are checking this figure and whether the course covers invoice fraud.
>
> Vendor remote access to the Signal Control System uses shared passwords (RISK-377). The residual risk is High. The action was due on March 31, 2027, and remains open.

### Handoff Note

```text
From: intake. To: asset-inventory-review.
References: F1 (temporary). Related: RISK-377, INC-2811.
Established: As reported by the user, two teams keep different server lists
  and nobody can give the total. The security manager wants to report
  "96% of our servers are patched" to the board. No record supporting
  that figure was provided.
Open: F1, no agreed server list, residual risk not rated, owner and due date
  not provided. This is a preliminary intake observation; please confirm it.
  RISK-377, shared passwords for vendor remote access to the Signal Control
  System, residual risk High, Operations Director, due March 31, 2027,
  5 days overdue. Check whether that system's servers are on either list.
Block: Lodestar, a proposed asset discovery tool, is Blocked from the Signal
  Control System by RISK-377. Do not rely on it for this review. The block
  lifts when RISK-377 is closed with validated evidence, is lowered below
  High on a confirmed fact, or is accepted in writing by an authorized
  person for this connection.
Deadline: Board papers are due April 15, 2027. The patch review needs your
  result first.
Question to answer: How many servers do we have, which are missing from each
  list, and can either list support a patch percentage for the board?
```

### Missing Information

- **Patch figure:** Which list and patch report produced 96%, and the date.
- **INC-2811 notice:** Whether an insurance policy or contract requires notice, and by when. If so, `breach-notification-assessment` starts at once.
- **INC-2811 loss:** Whether the bank was told, whether any money can be recovered, and whether $54,000 is material to Tolverne Transit. A material incident that directors do not know about goes to the chair now, not in the April 15 paper.
- **INC-2811 controls:** Whether the payment process is in scope for SOX or a SOC 2 report. If so, any failed control needs further review.
- **RISK-377:** What has been done, a new target date, and whether any written risk acceptance exists.
- **Lodestar:** How it would connect, what access it needs, and whether it collects personal data. Personal data would add a `privacy-impact-assessment`. None is mentioned so far.

### Recommended Next Action

The security manager should name one person today to collect both server lists and start `asset-inventory-review`, with a first result by April 9 (recommended owner and date). Until the results are in, keep the 96% figure out of the paper.
