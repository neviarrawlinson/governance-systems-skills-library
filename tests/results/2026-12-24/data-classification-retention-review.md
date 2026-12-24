**No, do not approve the request as written. You can approve one part: the Set A orders dated on or before December 11, 2019, if the erasure runs on Friday, December 11, 2026, by the method below.** Everything else on the list must stay for now, and no drive may be formatted or donated.

### Data Decision Summary

Mode: Dispose  
Data Reviewed: Set A (orders, 2017 to 2019), Set B (call recordings, Q1 2022), Set C (personnel files, dismissals in 2023 and 2024), Set D (loyalty member spreadsheet), and their backups and vendor copy  
Highest Classification: Restricted (library levels used; no Quillstone levels were provided)  
Recommended Decision: **Dispose in Part**  
Do Not Destroy: Set A orders dated December 12 to 31, 2019; all of Set B; all of Set C; Set D until it is cleared; the solid-state drives; backups that hold Sets B or C  
Primary Reason: Only the older Set A orders pass all three gates (period ended, no hold, records owner approved). Set B is under hold LH-9, Set C includes an open EEOC charge, and Set D has no hold check and no owner approval.

### Classification

| Data Set | Most Sensitive Element | Current Label | Correct Level | Reason |
|---|---|---|---|---|
| A: Orders | Name and address with purchase history | Not stated | Confidential | Customer contact data. The last 4 card digits are not a full card number. |
| B: Call recordings | Full card number and security code, spoken aloud | Not stated | Restricted | Card data in unstructured audio |
| C: Personnel files | Not inspected; these files usually hold ID, bank, or health data | Not stated | Restricted | Unknown content of this record type is treated as Restricted |
| D: Loyalty spreadsheet | Driver's license number | Internal | **Restricted** | Government ID with name and date of birth, for 41,000 people. The label is wrong. |

Backups and the vendor copy carry the same level as their source.

### Retention Check

| Data Set | Period and Source | Type | Clock Starts | Period Ends | Status Today |
|---|---|---|---|---|---|
| A: whole set | 7 years, Quillstone policy | Internal Rule | Order date | From 2024 to December 31, 2026 | Partly Due |
| A1: orders through December 11, 2019 | Same | Internal Rule | Order date | On or before December 11, 2026 | Due through December 7, 2019; the rest becomes due by Friday |
| A2: orders from December 12 to 31, 2019 | Same | Internal Rule | Order date | December 12 to 31, 2026 | Not Due |
| B: Call recordings | No policy period. The security code may not be stored after authorization, even if encrypted (PCI DSS v4.0.1, Req. 3.3). | Maximum | Card authorization | At authorization, in 2022 | **On Hold** |
| C1: file of the person who filed the charge | Until final disposition of the charge or lawsuit, including appeals (29 CFR 1602.14) | Minimum | Charge filed | Open; no end date yet | **On Hold** |
| C2: other personnel files | 1 year from dismissal (29 CFR 1602.14) | Minimum | Dismissal date | 2023 dismissals: during 2024. 2024 dismissals: during 2025. | Cannot Determine: charge-related records, payroll content, and holds not checked |
| C3: payroll records, if any are in the files | At least 3 years from the last entry (29 CFR 516.5) | Minimum | Last payroll entry | If the last entry was in 2023: during 2026. If in 2024: during 2027. Later entries end later. | Cannot Determine: contents and entry dates unknown |
| D: Loyalty spreadsheet | No period found. The one-time mailing was in 2023. | To confirm | Purpose ended: 2023 mailing | No set date; purpose has ended | Overdue (hold not checked) |

**Set A arithmetic**

- Erased today: December 7, 2026 minus 7 years = orders dated on or before **December 7, 2019**.
- Erased Friday: December 11, 2026 minus 7 years = orders dated on or before **December 11, 2019**.
- The last order, if dated December 31, 2019, is due on December 31, 2026.

**"HR files only need one year" is incomplete.** One year is a federal minimum for ordinary personnel records. It does not cover records related to a charge, payroll records, or longer state rules (to confirm).

### Holds and Conflicts

**Holds**

- **Set A:** None found. Counsel confirmed on December 1, 2026 that no hold covers orders. Counsel's name was not given; put the name and the written confirmation in the file.
- **Set B:** Hold LH-9, issued by counsel in May 2024, covers "all recordings of customer calls in Q1 2022". That is all of Set B. It has not been released.
- **Set C:** An open EEOC charge by one employee dismissed in June 2024. All records related to the charge must stay, which may include other employees' files. Counsel has not said which. Holds on the rest: Not checked.
- **Set D:** Not checked.

**Conflicts**

- **Set B:** PCI DSS forbids keeping the security code, but LH-9 forbids destroying the recordings. Do not destroy them, and do not leave them as they are. Lock them, limit access to named people, and ask counsel at once.
- **Set C:** The one-year rule conflicts with the charge rule and, if payroll records are present, the three-year rule. Split the set. Until it can be split safely, keep all of it.
- **Backups:** The 10-year backup period outlasts the 7-year order policy.

### Disposal Decision by Set

| Data Set | Decision | What Blocks It | Method | Approver |
|---|---|---|---|---|
| A1: orders through December 11, 2019 | **Dispose** on December 11, 2026 | Nothing | Delete only these records by order date and check the result. Deletion alone is not sanitization, and the database still holds A2. Purge or destroy the storage once nothing on it must stay. | Records manager (approved December 2); counsel confirmed no hold (December 1) |
| A2: orders from December 12 to 31, 2019 | **Do Not Dispose** yet | Period not ended | Same, from December 31, 2026 | Same approvals; recheck holds first |
| B: Call recordings | **Do Not Dispose** | LH-9; PCI conflict | None now. After written release: purge or destroy. | Counsel's written release, then the records owner (not identified) |
| C: Personnel files | **Do Not Dispose** | Open charge; HR not asked; holds not checked | None now. Later: purge or destroy. | HR and counsel |
| D: Loyalty spreadsheet | **Do Not Dispose** yet | No hold check; no owner approval | Once cleared: purge, by cryptographic erase if it qualifies or the maker's purge command, or destroy the media | Loyalty data owner (not identified) and counsel |

**Quick format and donation are refused.** A quick format is not sanitization, and these drives hold Restricted data that must be kept. After Sets B and C are released, donation is possible only after a verified purge (the maker's purge command or a valid cryptographic erase). Otherwise, destroy the drives.

**The IT manager's approval is not enough.** IT runs the storage but does not own the records.

### Copies and Vendors

| Copy | Location | Same Rule Applied? | Action |
|---|---|---|---|
| Backups of A | Backup system; location not stated | No: 10 years against 7 | Limit access, set a known expiry date, and delete A1 again after any restore |
| Backups of B and C | Same | No | Suspend expiry and deletion until counsel decides. Limit access; the B copies also hold card data. |
| Backups of D | Same | No | After clearance, let them expire on a known, shorter date and limit access |
| Set D at the vendor | Finch Lane Direct, sent in 2023 | Unknown | Ask in writing whether they or a subcontractor still hold it. Tell them to lock it now and delete it only after the hold check. Then get a written certificate. |
| Other exports, replicas, laptops, and paper | Not stated | Unknown | Ask each records owner and IT to confirm |

### Required Actions

Owners and dates are recommendations.

| Action | Why | Owner | Due |
|---|---|---|---|
| Stop the format and donation. Tag the drives "Do not erase". | Destroying B or C cannot be undone | IT manager | December 7, 2026 |
| Lock Set B, limit access to named people, and ask counsel how to handle the card data under LH-9 | Hold and PCI rule conflict | IT manager and counsel | December 7, 2026 |
| Suspend expiry of backups that hold B or C | Holds also reach backups | IT manager | December 8, 2026 |
| Give the drives a custody log and secure transport for the office move | Restricted data on hold could be lost in the move | IT manager | December 10, 2026 |
| Erase A1 with a filter of December 11, 2019 or earlier. Check that no due order remains and that every A2 order is still there. | Only this part passes the gates | IT manager; records manager checks | December 11, 2026 |
| Ask counsel which Set C records relate to the charge, and issue a written hold | The charge may reach other files | HR and counsel | December 11, 2026 |
| Relabel Set D Restricted and limit access | The current label is too low | Loyalty data owner | December 8, 2026 |
| Check holds on Set D and get the owner's decision | Its purpose ended in 2023; keeping 41,000 license numbers adds breach exposure | Loyalty data owner and counsel | December 11, 2026 |
| Contact Finch Lane Direct about Set D | No one knows if they still have it | Vendor or loyalty data owner | December 9, 2026 |
| Split Set C by dismissal date, charge, and payroll content | Different rules apply | HR | January 15, 2027 |
| Erase A2 after a new hold check | Its period ends by December 31, 2026 | Records manager and IT manager | January 8, 2027 |
| Set periods for call recordings and one-time exports, and correct the 10-year backup period | B and D have no period; backups break the order policy | Records manager | January 29, 2027 |

### Questions for Counsel or the Records Owner

1. **Counsel:** Does LH-9 still stand? If so, may the card numbers and security codes be removed or masked while the recordings are preserved?
2. **Counsel:** Which personnel files, backups, and other records relate to the EEOC charge?
3. **Counsel:** Does any hold or expected claim cover Set D, or the rest of Set C?
4. **HR:** Do the files contain payroll records, and does a state law or contract set a longer period?
5. **Loyalty data owner:** Is there any current need for Set D? If not, do you approve its destruction?

### Record Note

> December 7, 2026. Request to erase Sets A to D on December 11, 2026: refused as written; approved in part. Approved: order records dated on or before December 11, 2019 (7-year policy), order archive database. Records manager approved December 2, 2026. Counsel confirmed no hold on orders December 1, 2026. Not approved: orders dated December 12 to 31, 2019 (not due); Q1 2022 call recordings (LH-9); personnel files of employees dismissed in 2023 and 2024 (open EEOC charge, HR not asked); loyalty spreadsheet (no hold check or owner approval). Quick format and donation of drives refused. Backups of the erased orders remain, with limited access, until [expiry date]. To complete after erasure: names of approver and counsel [ ], database location [ ], number of records [ ], method [ ], check and result [ ], done by [ ], date and time [ ].

### Recommended Next Action

Today, reply to the IT manager in writing: the drives must not be formatted, donated, or erased, and Friday's work is limited to orders dated on or before December 11, 2019.

*This is not legal advice. Counsel must confirm the legal periods and holds.*
