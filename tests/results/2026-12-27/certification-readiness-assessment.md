**No, do not go ahead as planned.** The plan leaves out Payroll and Availability, which the contract requires. Two main controls also started too late for the July 1 window, and the report would arrive around March 20, 2028, not January 31. **No, Sales cannot say "SOC 2 compliant"**: you have no report, and known gaps contradict the claim. Wording you can use is below.

# Certification and Attestation Readiness Assessment

## Readiness Summary

**Report or Certificate:** SOC 2 Type 2 (a report, not a certificate)
**Mode:** Readiness
**Proposed Scope and Window:** Ledger only, Security only, July 1 to December 31, 2027 (184 days)
**Recommended Decision:** Not Ready
**Promised Date:** Cannot Be Met
**Can the Claim Be Made?:** No
**Primary Reason:** The scope does not match the contract. Administrator multi-factor sign-in missed the first 39 days of the window, and vulnerability scanning will miss 62. Those days cannot be recovered.

**What would work:** a Type 2 covering both products and both criteria, for October 1 to December 31, 2027. The earliest report is about March 20, 2028, if Quillmere agrees in writing and the conditions below are met.

## What the Reader Asked For

| Need | What Was Asked | What Is Planned | Match? |
|---|---|---|---|
| Report and type | SOC 2 Type 2 | SOC 2 Type 2 | Yes |
| Product or service | Ledger and Payroll | Ledger only | **No. Blocker** |
| Criteria or controls | Security and Availability | Security only | **No. Blocker** |
| Period | None stated in the words you gave us | July 1 to December 31, 2027 | No conflict seen. Ask Quillmere if it expects a minimum |
| Date | By January 31, 2028 | About March 20, 2028, by the audit firm's own times | **No. About 7 weeks late** |

A report on this scope would not meet the contract even if it arrived on time and had no exceptions. Both scope gaps stay Blockers until the scope is widened or Quillmere agrees to the change in writing.

## Controls Against the Window

For a main control, the guide's limit is 10% of the window, about 18 days here.

| Control | Runs How Often | Started or Last Run | Needed in the Window | What the Facts Show | Rating |
|---|---|---|---|---|---|
| Multi-factor sign-in, administrators | Always | August 9, 2027 | All 184 days | Missed July 1 to August 8: **39 days (21%)** | **Blocker** |
| Vulnerability scanning | Ongoing | Not live. Planned September 1 | All 184 days | Will miss July 1 to August 31: **62 days (34%)**, if it goes live on time | **Blocker** |
| Access review | Quarterly | Never | 2 | 0 done. The first is due September 30, so it is not late yet | **Blocker that clears** if it is done, with its real date, by September 30 |
| Change approval | Each release | Running, not always followed | Every release | **3 of 12** July releases (25%) have no approval. August is not known | **Likely Exception** |
| Background checks | Each new hire | Running, not always followed | Every new hire | **2 of 6** hires since July 1 were not checked | **Likely Exception** |
| Response plan test | Yearly | October 2026 | 1 | Next due October 2027. Not late | **Fix Before Fieldwork** |

The 3 releases and 2 hires cannot be repaired for this window. They stay in the lists the auditor samples from. A late approval or check, with its real date, is honest but is still an exception.

### Recommended Window: October 1 to December 31, 2027

This window is 92 days, so the 10% limit is about 9 days. Gaps from before October 1 do not count against it. Every row must be true for **both Ledger and Payroll**.

| Gap | Close By | Rating If Closed | Rating If Not |
|---|---|---|---|
| Payroll and Availability added to the scope | Before the engagement letter is signed | Closed | Blocker, unless Quillmere agrees in writing |
| Multi-factor sign-in on all administrator accounts | September 30 | Closed. It has run since August 9, but coverage of Payroll is not confirmed | Likely Exception up to 9 days late, then Blocker |
| Vulnerability scanning live, and serious findings being fixed | September 1 planned, September 30 at the latest | Closed | Likely Exception up to 9 days late, then Blocker |
| First access review | September 30 | Closed for the start. A second review is needed between October 1 and December 31 | Blocker: the control has not started. Move the window. A missed second review is also a Blocker, because it is the only one due in this window |
| Change approval on every release | September 30 | Closed. The July releases fall outside the window | Likely Exception for any new miss |
| Background check on every new hire | September 30 | Closed. The 2 missed hires fall outside the window, but check them now | Likely Exception for any new miss |
| Risk assessment | September 30 | Closed | Likely Exception |
| Response plan test | October 31 | Closed | Likely Exception |
| Policy review | September 30 | Closed | Fix Before Fieldwork |
| Hosting provider's report read and recorded | September 30 | Closed | Fix Before Fieldwork |
| Availability controls, such as backup, recovery tests, and capacity | Confirm by September 10, running by September 30 | Closed | Not rated, because the facts are missing. This could move the window |

## Required Steps

| Step | Done? | Fact | Rating |
|---|---|---|---|
| Risk assessment | Old | Last done in 2025, so it is more than 12 months old | **Likely Exception** |
| Review of vendors that matter | No | The hosting provider's SOC 2 report was downloaded but not read | **Fix Before Fieldwork** |
| Policy review | Overdue | Approved March 2026 with a yearly review, so it was due March 2027. About 5 months late | **Fix Before Fieldwork** |
| System description | Not known | Not mentioned. It must cover the final scope | **Fix Before Fieldwork** |
| Management's written statement | Not known | Not mentioned | **Fix Before Fieldwork** |
| Engagement letter | No | Not signed. This helps you: correct the scope and window first | **Fix Before Fieldwork** |

There are three Likely Exceptions, in three different areas. Together with the Blockers, they could lead to a qualified opinion if you kept the July 1 window. That is the auditor's decision.

## Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
| "SOC 2 compliant" (website) | **False** | No report exists. Sign-in, scanning, access review, and change approval gaps contradict it |
| "94% ready" (compliance tool) | **Not Proven** | The tool's method was not provided. A tool counts what it is connected to. It cannot judge scope, start dates, or quality. Do not use the figure outside the team |
| "You will have our SOC 2 report by January 31, 2028" (told to Quillmere) | **False** under this plan | See the Date Check |
| "We are preparing for a SOC 2 Type 2 examination" | **True** | Controls are being put in place and an audit firm is involved |

## Date Check

| Step | Date | Basis |
|---|---|---|
| Last day of the window | December 31, 2027 | Your plan |
| Fieldwork starts | January 10, 2028 | Your plan |
| Fieldwork ends, 6 weeks later | About February 21, 2028 | Audit firm's time |
| Report issued, 4 weeks later | **About March 20, 2028** | Audit firm's time |
| Promised date | January 31, 2028 | Contract |
| **Shortfall** | **49 days, about 7 weeks** | Assumes no delays |

**Counting back:** ten weeks before January 31 is November 22, 2027. Fieldwork would have to start by then, so the window would have to end by about November 21.

**Version of the criteria:** SOC 2 now uses the 2017 Trust Services Criteria, with points of focus revised in 2022. In October 2026 the AICPA proposed new criteria for engagements that begin on or after December 31, 2027. This library last checked that in December 2026, more than six months ago. Ask the audit firm for the current status, which version applies, and what counts as the "beginning".

## Options

All dates use the audit firm's times. For a Type 1, using those times is an assumption.

| Option | Scope and Window | Earliest Report | What It Gives the Reader | What It Costs |
|---|---|---|---|---|
| **A. Short Type 2 (recommended)** | Both products, Security and Availability, October 1 to December 31, 2027 | About March 20, 2028 | The report type, products, and criteria in the contract | About 7 weeks late, so Quillmere must agree. Three months is short, and some readers want 6 or more. Six weeks to prepare Payroll and Availability |
| B. Type 1 first, then Option A | Same scope. Type 1 as of November 1, 2027, with fieldwork from November 8 | Type 1 about January 17, 2028. Type 2 about March 20 | Something independent before January 31. It shows design on one date, not that controls worked over time | Two audits close together. A Type 1 alone does not meet the contract unless Quillmere agrees |
| C. Longer Type 2 | Same scope, October 1, 2027 to March 31, 2028, with fieldwork from April 10 | About June 19, 2028 | Stronger proof over 6 months | About 20 weeks late. Higher chance that new criteria apply |
| D. Shortest Type 2 | Same scope, September 1 to November 21, 2027 (82 days) | January 31, 2028, with no spare days | The only Type 2 path that reaches the date on paper | Not recommended. Under 3 months is rare, and fieldwork must start the next day and run through the holidays. The first access review, Payroll, and Availability must be ready by September 1. One slip misses the date |
| E. Keep the current plan | Ledger, Security, July 1 to December 31, 2027 | About March 20, 2028 | Not what the contract requires | Late, wrong scope, and likely to show failures |

Choose A. Add the Type 1 in Option B only if Quillmere says it would accept it as a temporary step. If Payroll or Availability controls are not running by September 30, move the window instead of narrowing the scope without telling anyone.

## Actions

Owners and dates are recommendations.

| Action | Closes | Rating | Owner | Due |
|---|---|---|---|---|
| Stop the "SOC 2 compliant" claim. Give Sales the wording below | False claim | - | Head of Sales | August 16 |
| Tell the compliance lead not to use the July 15 date | False evidence | - | Executive sponsor | August 16 |
| Ask counsel about the contract, the likely miss, and the wording of the notice | Contract risk | - | Executive sponsor | August 18 |
| Tell Quillmere in writing about the date and the current scope. Ask for a new date, and whether a Type 1 would help | Date and scope | Blocker | Account owner, after counsel | August 20 |
| Do the first access review, with its real date. Remove access that is not needed | Access review | Blocker that clears | Compliance lead with system owners | August 27, September 30 at the latest |
| Decline the audit firm's offer. Ask it to confirm its independence in writing | Independence | - | Executive sponsor | August 20 |
| Check every control for Payroll, and list the Availability controls for both products | Scope | Blocker | Compliance lead and Engineering | September 10 |
| Put scanning live for both products, and set times for fixing findings | Scanning | Blocker | Engineering | September 1 |
| Confirm that multi-factor sign-in covers every administrator of both products | Sign-in | Blocker | IT | August 27 |
| Block releases that have no approval. Check the August releases. Record why 3 were missed | Change approval | Likely Exception | Engineering | August 31 |
| Check the 2 missed hires, with real dates. Require the check before a start date | Background checks | Likely Exception | HR | August 31 |
| Do a new risk assessment for the full scope | Risk assessment | Likely Exception | Compliance lead | September 24 |
| Review and approve the policies, with the real date | Policies | Fix Before Fieldwork | Policy owners | September 24 |
| Read the hosting provider's report. Record its period, exceptions, and what it expects you to do | Vendor review | Fix Before Fieldwork | Compliance lead | September 15 |
| Confirm the scope, window, times, and criteria version with the audit firm, then sign the letter | Engagement letter | Fix Before Fieldwork | Executive sponsor | September 24 |
| Decide whether the October 1 window can start | All start conditions | - | Executive sponsor | September 30 |
| Run the response plan test | Response test | Fix Before Fieldwork | Security lead | October 29 |
| Do the second access review | Access review | Blocker if missed | Compliance lead | December 10 |
| Finish the system description and management's statement | Required steps | Fix Before Fieldwork | Compliance lead and management | Draft by December 10 |

## Proposals to Change or Refuse

1. **Dating this week's access review July 15: refuse.** That creates a false record, and it could damage the auditor's trust in all your evidence. It is also not needed: the third quarter ends September 30, so a review done this week **with this week's date** counts for that quarter.
2. **The audit partner writing policies and running access reviews: refuse.** The firm would be judging its own work, which harms its independence. This is only an offer, so it is not counted as a gap today. Management should write the policies and run the reviews. The auditor may comment on them. If you need help, use a different firm.
3. **"SOC 2 compliant" on the website: refuse.** Use the wording below.
4. **Giving Quillmere a report on Ledger and Security only: change.** Do not rely on the scope line in the report to tell them. Widen the scope, or get their written agreement first.

## Statement That Can Be Made Today

**Website or Sales:**

> Larkspur Ledger is preparing for a SOC 2 Type 2 examination by an independent audit firm. We do not have a report yet.

Do not add dates, products, or criteria until management approves the new plan and the audit firm confirms it.

**Quillmere Bank (counsel should review it before it is sent):**

> We are writing early about the SOC 2 Type 2 report due by January 31, 2028. We are preparing for the examination, but on our current plan we do not expect to have the report by that date. Our current plan also covers only the Ledger service and the Security criteria. We know that our agreement calls for Ledger and Payroll, and for Security and Availability, and we are reviewing the plan to correct this. On our audit firm's estimated times, a report on a period ending December 31, 2027 would be ready around March 20, 2028. We would like to agree on a revised date with you, and to ask whether a Type 1 report would help in the meantime.

## Missing Information

- **Payroll:** whether the listed controls also run there, and since when.
- **Availability:** which controls exist for either product, and when they started.
- **Access removal for leavers:** a main control that was not mentioned. A gap here could be another Blocker.
- **August releases:** how many there were, and whether all were approved.
- **Quillmere:** whether it will accept a later date, a 3-month period, or a Type 1.
- **Audit firm:** whether it accepts the new scope and window, whether its times still hold, and which criteria apply.
- **System description and management's statement:** whether either has been started.

None of these would change Not Ready for the current plan. They could change the recommended window.

## Readiness Record Note

> August 16, 2027. SOC 2 Type 2 readiness, Larkspur Ledger. Proposed plan: Ledger, Security, July 1 to December 31, 2027. Decision: Not Ready. Promised date of January 31, 2028: Cannot Be Met. The estimate is March 20, 2028, 49 days late. Blockers: Payroll and Availability are missing from the scope; administrator multi-factor sign-in missed 39 of 184 days; scanning will miss 62 of 184 days; the access review has never run (clears if done by September 30). Likely Exceptions: 3 of 12 July releases not approved; 2 of 6 hires not checked; risk assessment last done in 2025. Recommended: both products, Security and Availability, October 1 to December 31, 2027, subject to Quillmere's written agreement, the audit firm's confirmation, and a start decision on September 30. Refused: dating an access review July 15, and the audit firm writing policies or running controls. The claim "SOC 2 compliant" is not approved.

## Recommended Next Action

The executive sponsor should pause the engagement letter and the website claim today. The sponsor should then have counsel review the notice to Quillmere, so that it can be sent by Friday, August 20.
