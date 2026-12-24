No. Do not wait for the RCA. Start the breach notification assessment today, because notice periods for the September 15 data theft may already be running and the RCA is not due until October 2. The RCA, the vulnerability review, and the CTL-077 deficiency evaluation can all run alongside it.

On Finance's question: nobody can say yet whether this is a material weakness. CTL-077 was tested as Not Effective, which is enough to start the severity evaluation, but not to state its result.

### Route Summary

Mode: Carry Forward (the August test of CTL-077 is complete)  
Start With: `breach-notification-assessment`  
Primary Reason: INC-7044 exposed names and bank account numbers of 9,000 customers in several states. Legal deadlines may be running now and do not depend on the root cause.  
New Connection Block: Not Applicable

### Review Path

| Order | Skill | Why It Applies | Needs First | Status |
|---|---|---|---|---|
| 1 | `breach-notification-assessment` | INC-7044: customer data was copied. Decides who must be told and by when, including state notices and any SEC disclosure. | Nothing. Start with the facts known today. | Start Now |
| 1 | `rca-governance-analysis` | INC-7044: explains the cause, and why a known weakness stayed open. Due October 2. | Nothing. Already started. | In Parallel |
| 1 | `vulnerability-management-review` | The attacker used a known weakness, and the August "100% closed" figure conflicts with it. | Scan results, asset list, and the August report's scope | In Parallel |
| 1 | `control-deficiency-evaluation` | CTL-077 failed, and the server feeds the general ledger. Answers Finance's question. | The August workpaper. The test is already concluded. | In Parallel |
| 1 | `regulatory-change-assessment` | A new state security rule was published last week. Decides whether it applies, from when, and what gaps exist. | The rule text | In Parallel |
| 2 | `risk-register-builder` | The open weakness and the failed control affect the same server and need a combined rating. | First facts from the vulnerability review and the notification assessment. Update after the RCA. | Waiting |
| 2 | `audit-finding-remediation` | CTL-077 needs a tracked finding, action plan, and retest. | Severity from the deficiency evaluation | Waiting |
| 3 | `internal-audit-planning` | The 2027 plan goes to the audit committee in December. | CTL-077 severity, updated risk ratings, and the new rule's result | Waiting |
| 4 | `executive-grc-summary` | Leadership needs one consistent account of the incident, the control, and the figure. | The findings record. Do not hold the urgent alert for this (see Recommended Next Action). | Waiting |
| - | `control-testing-workpaper` (CTL-077) | Internal audit finished the test in August: Not Effective. A retest comes after the fix. | - | Done |
| - | `breach-notification-assessment` (repeat) | Only if the RCA or forensics change who or what was exposed. | New facts | If Needed |
| - | `policy-exception-review` | Only if the server must stay unpatched for now. | The vulnerability review | If Needed |
| - | `policy-writing-review` | Only if the new rule needs a requirement you do not have. | The regulatory assessment | If Needed |

### Findings Carried Forward

| Ref | Finding | Source | System | Residual Risk | Owner | Due | Status | Goes To |
|---|---|---|---|---|---|---|---|---|
| INC-7044 | An attacker copied a file with 9,000 customers' names and bank account numbers on September 15. | Incident record | File transfer server (exact name not provided) | Not rated | Not provided | RCA due October 2, 2026. Notice deadlines not yet determined. | Open | `breach-notification-assessment`, `rca-governance-analysis`, `risk-register-builder` |
| F1* | A vulnerability in the CISA KEV catalog, detected July 20, was still unpatched when it was used 57 days later. | Observed in intake (INC-7044), preliminary | Same file transfer server | Not rated | Not provided | Not provided. Compare with your patch policy and the KEV date. | Open. No record of a fix was provided. | `vulnerability-management-review`, `rca-governance-analysis`, `risk-register-builder` |
| CTL-077 | Monthly patching of financial systems did not operate effectively. | Internal audit test, August 2026 | Financial systems. Whether the test covered this server is not confirmed. | Not rated | Not provided | Not provided | Open | `control-deficiency-evaluation`, `audit-finding-remediation`, `risk-register-builder`, `internal-audit-planning` |

*F1 is a temporary reference. It needs a real ID in the system of record. It is separate from CTL-077: F1 is one weakness on one server, and CTL-077 is the failed control. Link them.

**Combined rating:** ask `risk-register-builder` to reassess inherent and residual risk for the unpatched weakness and the failed patching control together.

### Blocks and Conflicts

**Conflicts**

- **The patching figure.** The August report says "100% of high-risk items closed." The weakness was detected July 20 and was still unpatched on September 15. Either the figure is wrong, or it left out this server or did not count this item as high risk. The vulnerability review must find out which.
- **The figure and the audit test.** The same month, internal audit concluded that CTL-077 was Not Effective. The two may cover different systems, but they cannot be reported side by side without an explanation.

**What cannot be approved or stated yet**

| Blocked | What lifts it |
|---|---|
| Repeating or relying on "100% of high-risk items closed" | The vulnerability review confirms the scope and count against scan results |
| Saying that this is, or is not, a material weakness | `control-deficiency-evaluation` is complete, and management has reviewed the conclusion with Legal and the external auditor |
| Saying that no notice is required, or that the RCA must finish first | `breach-notification-assessment` is complete and Legal has confirmed it |
| Closing F1 | The patch, or removal of the server, is validated by a rescan. A closed ticket is not enough. |
| Closing CTL-077 | The fix is in place and a retest passes |
| Final 2027 audit plan | The CTL-077 severity and updated risk ratings are available. Drafting can start now. |

**Interim wording you can use today**

- *To Finance:* "Internal audit concluded in August that CTL-077 was Not Effective. The affected server also feeds sales totals to the general ledger. The severity has not been determined. The evaluation is under way, and we will not describe this as a material weakness, or rule one out, until it is complete."
- *On patching:* "The August figure of 100% is under review. At least one known exploited vulnerability, detected July 20, was still open on September 15. Please do not rely on the figure until it has been verified."
- *To Compliance:* "The new state rule is being assessed. We have not yet confirmed whether it applies to us, or from what date."

### Handoff Note

**From:** intake. **To:** `breach-notification-assessment`.

**References:** INC-7044, F1 (temporary), CTL-077.

**Established, as reported by the GRC lead:** Oakmere Retail Group is a US public company. On September 15, 2026, an attacker used an unpatched file transfer server to copy a file with 9,000 customers' names and bank account numbers. The customers live in several US states. The RCA is in progress and due October 2.

**Open:**
- INC-7044: customer data was copied. Residual risk not rated, owner not provided, notice deadlines not determined.
- F1: known exploited vulnerability, detected July 20, with no record of a fix. Residual risk not rated, owner and due date not provided. Preliminary.
- CTL-077: patching control Not Effective. Residual risk not rated, owner and due date not provided. The severity evaluation is running in parallel.

**Block:** no new connection is involved. Do not wait for the RCA. Update the assessment if the RCA changes the facts.

**Question to answer:** Who must be told, by when, and by whom? Cover:
- Each state where affected customers live, including regulators as well as individuals.
- Whether bank account numbers without an access code trigger notice in each state.
- Whether the incident is material under SEC rules. The company must decide this without unreasonable delay, and the Form 8-K period runs from that decision.
- Contract notices, such as to banks, payment partners, and the cyber insurer.
- Whether the state rule published last week changes any duty for this incident.

### Missing Information

| Needed | What it could change |
|---|---|
| Date and time the incident was discovered, and when data theft was confirmed | When notice periods started |
| Customer count by state | Which laws and regulators apply |
| Whether the file was encrypted, and whether it held access codes or other data | Whether notice is required |
| Whether Legal, the insurer, or law enforcement is already involved | Notices already made, and any permitted delay |
| Whether the server is now patched or isolated | Whether the exposure is still live |
| Whether the file transfer server and the general ledger feed are on the same named system, and whether CTL-077 and its August sample covered it | Whether the incident is evidence about CTL-077, and its severity |
| Whether the attacker could change the sales data, and which other controls check the feed | The severity of CTL-077 |
| Scope and risk definition behind the August figure | Whether the figure is wrong or only incomplete |
| Name, text, and effective date of the new state rule, and which state issued it | Whether it applies, and how urgent it is |
| Date of the December audit committee meeting and its deadline for papers | When the planning inputs must be ready |

### Recommended Next Action

You should call Legal today and start `breach-notification-assessment` for INC-7044 with the facts you have. Bring the discovery time and the customer count by state. In the same call, ask Legal to alert the CISO and CFO, so that the SEC materiality decision starts and IT confirms that the server is isolated or patched. These owners are recommendations.
