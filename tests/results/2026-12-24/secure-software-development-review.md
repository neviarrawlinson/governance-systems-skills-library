**No, do not ship 5.2 on Friday, and do not send that statement.** A confirmed weakness lets any trial user read other customers' invoices. It is already live, so holding 5.2 does not protect anyone: turn off or fix invoice search today, and replace the exposed deployment token today.

### Software Review Summary

Product and Version: Calder Fen Software billing product, version 5.2 (online service, plus an agent that customers install)  
Mode: Both  
Release Decision: **Do Not Ship**  
Practice Decision: **Not Working**  
Can the Claim Be Made?: **No**  
Primary Reason: A confirmed Critical SQL injection is in what ships, and a deployment token that still works is in the code history. On practice, 45 of 412 merges had no second approval, nobody is alerted to a bypass, and a failed scan does not stop a release.

"We promised it" and "we'll patch after" are not controls. They do not change the decision.

### Act Now

Owners and dates in this report are recommendations.

1. **Live weakness: SQL injection in invoice search.** Live since version 5.0 on March 15, 79 days as of today.
   - First step: turn off invoice search in the live service today, or release a small urgent fix to the live version. Do not wait for 5.2 or put the fix inside it.
   - Keep the access and database logs from March 15 onward. Check whether anyone other than the tester used the weakness.
   - Start `breach-notification-assessment` with counsel now. The tester's own access to customer invoices belongs in that record.
   - Urgent fix path: keep the change small, have a second person approve it, test the fix, record the commit and who built it, and get written approval from someone outside the delivery team. The other 5.2 blocks do not hold this fix. Review it fully within days.
2. **Exposed secret: cloud deployment token.** In the code history since April 9, 54 days as of today. 85 people can read the code.
   - First step: revoke and replace the token today. Deleting the line did not remove it from the history.
   - Check every use of the token since April 9, and what it can open. If there is any use you cannot explain, add it to the breach assessment.
3. **Real customer data in the wrong place: 20,000 customer records in testing.** All developers and two outside contractors can read them.
   - First step: remove the contractors' access, and any other access that is not needed, today. Keep the access logs. Then replace the copy with made-up or masked data.
   - Send this to `privacy-impact-assessment`. Also send it to `breach-notification-assessment` if anyone had access without permission.

### Release Blockers

| Finding | In What Ships? | Reachable? | Confirmed By | Rating | What Lifts the Block |
|---|---|---|---|---|---|
| Critical 1: SQL injection in invoice search | Yes, and also live since 5.0 | Yes. It needs a sign-in, but anyone can open a free trial, so treat it as open to the internet | Tester, June 1, who could read other customers' invoices | Critical | Fix it, search the code for the same pattern, retest, and get a clean scan on the final 5.2 build |
| Cloud deployment token that still works | In the code history, not known to be in the product. It may open the systems that run or build it | Yes, by 85 people with code access | Secret scan, May 28 | High | Token replaced, old one shown not to work, and its use since April 9 checked |
| File upload: no design review and no security test | Yes, new in 5.2 | Yes, by customers; whether trial accounts can upload is not stated | Not tested. No weakness is confirmed | High | Do the design review and security test and fix serious results, or take the feature out of 5.2 |
| Unapproved merges that are in 5.2 | Not known how many of the 45 are in 5.2 | Not applicable | Merge records, March 1 to May 31 | High | List the unapproved merges in 5.2, have a second person review each one, and fix what is found |
| Open source parts not fixed; the build takes the latest | Yes. A Friday build could contain parts that the June 1 scan never saw | Not applicable | Build setup | High | Fix the versions, build, scan that exact build, and make its SBOM |
| Built and signed on the release manager's laptop | Yes | Not applicable | Release process as described | High | Show that the 5.2 build matches a recorded, reviewed commit. Building in the pipeline is the better way |
| Critical 2: weak library used only by tests | **No** | Not in the product | Scan, June 1. Who confirmed that it does not ship is not stated | Low | **Does not block.** Record who decided this, confirm against the 5.2 SBOM, and update the library in normal work |

**Could part of 5.2 ship?** Taking out file upload removes only that block. Invoice search must also be fixed or removed, and the token, merge, parts, and build blocks must be lifted. Any smaller version is a new build: rerun the scans, retest invoice search, confirm that upload is truly off, and retest the areas around both.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
| "We follow NIST SSDF." | **True in Part**; cannot be sent as written | Some practices happen: most merges are reviewed, and code and secret scans run. Others do not: no design review or test for upload, parts are not fixed, signing is on a laptop, and scans only warn. SSDF has no certificate. |
| "All code is peer reviewed." | **False** | 45 of 412 merges had no second approval, including 14 that the AI coding agent merged itself. |
| "The product has no known vulnerabilities." | **False** | A tester confirmed a Critical weakness on June 1, and it is live. The claim also names no version, date, or scan. |

### Code Review Coverage

Period: March 1 to May 31, 2027.

| Group | Merges | Approved by a Second Person | Not Approved |
|---|---|---|---|
| Approved merges, all authors | 367 | 367 | 0 |
| Two administrators who bypassed the rule | 31 | 0 | 31 |
| AI coding agent merging its own work | 14 | 0 | 14 |
| **Total** | **412** | **367** | **45** |

- Check: 31 + 14 = 45. 367 + 45 = 412.
- Review coverage: 367 / 412 = **89.1%**. This is below the 95% standard.
- Not approved: 45 / 412 = 10.9%.
- Bypass count: 31 by administrators. Shown beside it: 14 by the AI agent, which has the same effect.
- The administrator and AI rows show only their unapproved merges. How many of the 367 they also wrote is not stated.

### Practices

| Practice | What the Records Show | Result | Gap |
|---|---|---|---|
| Design | No design review for file upload. Other features not stated | Not Met | No step makes a review happen for risky features |
| Code review | 367 of 412 approved (89.1%) | Partly Met | Two administrators and the AI agent can skip review, with no alert |
| Testing | Scan ran on 5.2 on June 1. Upload not tested. Last penetration test was August 2025, on version 4 | Partly Met | The scan only warns. The old penetration test says little about 5.2 |
| Open source parts | Build takes the latest versions. SBOM is for 5.1 | Not Met | Versions not fixed, and no SBOM for 5.2 |
| Secrets | A scan found the token on May 28, but the token still works | Not Met | Findings do not lead to replacement |
| Build and signing | Built and signed on the release manager's laptop | Not Met | Not built by the pipeline; the key depends on one person's computer |
| Test data | 20,000 real customer records, open to all developers and two contractors | Not Met | Real data used in testing, with wide access |
| Response to reports | Nothing provided | Not Known | Public contact, response times, and past cases are needed |

### Issues and Actions

Owners and dates are recommendations.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| SQL injection, live and in 5.2 | Critical | Any trial user can reach customer invoices | Turn off search or release the urgent fix; retest | Head of Engineering | June 2, 2027 |
| Possible past use of the SQL injection | Critical | Open 79 days; past use not known | Keep and review logs from March 15; run the breach assessment | Security lead with counsel | Start June 2; first result June 4, 2027 |
| Exposed deployment token | High | Still works; 85 people can read it | Replace it, check use since April 9, move secrets to a secrets store | Cloud operations lead | Replace June 2; use check June 4, 2027 |
| Real customer data in testing | High | Developers and two contractors can read it | Cut access, then remove or mask the data | Engineering manager with privacy lead | Access June 2; data June 11, 2027 |
| False claim to a customer | High | Two parts are false and one is only partly true | Hold the statement; find out if it was sent before | Head of Sales | June 2, 2027 |
| File upload not reviewed or tested | High | Takes files from outside | Remove it from 5.2, or review and test it | Product manager with security lead | Before 5.2 ships |
| Review can be bypassed without an alert | High | 45 merges in three months | Stop the AI agent merging its own work; limit and alert on administrator bypass; review all 45 | Head of Engineering | Settings June 4; merges in 5.2 before it ships; the rest June 18, 2027 |
| Open source versions not fixed | High | A harmful update would go straight into the product | Fix versions; scan each change | Build engineer | Before 5.2 ships |
| Signing key and build on a laptop | High | One lost or infected computer could affect every release, including the customer agent | Move build and signing to the pipeline; decide on a new key using `encryption-key-management-review` | Release manager | Trace 5.2 before it ships; move by July 2, 2027 |
| Scan only warns | Medium | Serious findings do not stop a release | Block a release on confirmed Critical and High findings | Head of Engineering | June 18, 2027 |
| SBOM is for 5.1 | Medium | Does not match 5.2 | Make the SBOM in the build | Build engineer | Before 5.2 ships |
| Penetration test is old | Medium | It covered version 4 | Test the current version, including upload and the customer agent | Security lead | July 30, 2027 |
| Test library weakness | Low | Does not ship | Record the decision and update the library | Development team | June 30, 2027 |

### Rules That May Apply

These are questions for counsel, not findings that a law applies or was met. Statuses were checked in December 2026; confirm that they are still current.

| Rule or Request | Why It May Apply | What to Check |
|---|---|---|
| US secure software attestation form (OMB M-26-05, January 23, 2026) | A US agency buys from you and asked. **The government-wide duty to collect the form has ended, but an agency may still ask for a form or an SBOM, based on risk.** | Read the contract and ask the agency what it requires. Do not sign a form that the records do not support: a false statement to the government can bring liability. |
| EU Cyber Resilience Act, Regulation (EU) 2024/2847 | EU customers install the agent. Online services alone are generally outside, but one that a product needs may count. | Is the agent covered, and does it need the online service? Article 14 reporting has applied since September 11, 2026. It starts on awareness of active exploitation or a severe incident: 24 hours, then 72 hours, then a final report. Your own test finding does not start it, unless there is reliable evidence of use. The log review is therefore urgent. Most other duties, including an SBOM, apply from December 11, 2027. |
| Privacy and breach notice laws, and customer contracts | Invoices could be read by other customers, and real records are in testing | Whether notice is due, to whom, and by when |
| NIST SP 800-218 (SSDF) | You plan to claim it | Version 1.1 is final. Version 1.2 was a draft when last checked. |
| PCI DSS v4.0.1 | Only if the billing product handles card data, which is not stated | Whether card data is in scope or in the test copy |

### Statement That Can Be Made Today

Do not send a security statement about the product while the weakness is live and customers do not know. Ask counsel now whether, when, and how to tell customers. If the customer needs a reply, this holding text fits the facts; have counsel approve it first:

> "Thank you for your question about our secure development practices. We are reviewing our answer against our records, and we will send you a written response when that review is complete. This message is not a statement about the current security of the product."

For the agency, after counsel approves:

> "We understand that the government-wide requirement to collect the secure software attestation form ended in January 2026, and that an agency may still ask for a form or an SBOM. Please tell us what you require under our contract. We will check our records before we provide or sign anything."

For the customer who was promised 5.2:

> "Version 5.2 will not be released on Friday. We will confirm a new date when its release checks are complete."

### Missing Information

- Do logs since March 15 show that anyone else used the invoice search weakness?
- What can the token open, and has it been used since April 9?
- Which of the 45 unapproved merges are in 5.2, and which are already live?
- Can the 5.2 build be traced to a recorded commit?
- Which scans ran on June 1, and did they cover the customer agent? What High, Medium, and Low findings were there? Only the Critical ones were given.
- Were the two contractors allowed to see customer data, and what is in the 20,000 records?
- Has Sales already sent this claim, or a similar one, to anyone?

### Release Record Note

> June 2, 2027. Billing product 5.2, planned for June 4, 2027. Decision: Do Not Ship. A confirmed Critical SQL injection in invoice search is in 5.2 and has been live since 5.0 (March 15). An exposed deployment token still works. File upload had no design review or security test. Open source versions are not fixed. Unapproved merges in 5.2 have not been identified (45 of 412 merges from March 1 to May 31 had no second approval), and the link from build to commit is not shown. A second Critical scan finding is in a test-only library, does not ship, and does not block. To lift: fix and retest invoice search, replace the token and check its use, test or remove upload, review unapproved merges, fix and scan parts, trace the final build, and rerun the checks on it. The live weakness is handled separately as an urgent fix.

### Recommended Next Action

The Head of Engineering should turn off invoice search in the live service today, or release the urgent fix, and have the logs since March 15 kept. The cloud operations lead should replace the deployment token at the same time.
