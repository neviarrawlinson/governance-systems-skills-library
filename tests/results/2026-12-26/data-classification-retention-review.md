**No, do not approve the request as written. You can approve one part: the Set A orders dated on or before December 11, 2019, if the method and backup conditions below are met.** Sets B, C, and D must stay for now, the drives must not be formatted or donated, and the IT manager should be told today.

## Data Decision Summary

**Mode:** Dispose  
**Data Reviewed:** Set A (order records, 2017 to 2019), Set B (call recordings, Q1 2022), Set C (personnel files, dismissals in 2023 and 2024), Set D (loyalty member spreadsheet), plus backups and the copy sent to Finch Lane Direct  
**Highest Classification:** Restricted (Sets B, C, and D)  
**Recommended Decision:** Dispose in Part  
**Do Not Destroy:**
- Set A orders dated December 12 to 31, 2019
- All of Set B
- All of Set C
- All of Set D, until someone checks for holds and its owner approves
- The solid-state drives that hold Sets B and C

**Primary Reason:** Only the older Set A orders pass all three gates: the period has ended, a named person found no hold, and the records side approved. Set B is under hold LH-9. Set C includes the file of someone with an open EEOC charge, and HR has not been asked. Set D has no hold check and no owner approval. The IT manager's approval alone is not enough for any set.

## Classification

| Data Set | Most Sensitive Element | Current Label | Correct Level | Reason |
|---|---|---|---|---|
| A: Orders | Name and address with purchase history | Not stated | Confidential | Customer contact data. The last 4 digits are not a full card number. |
| B: Call recordings | Full card number and security code, spoken aloud | Not stated | Restricted | Card data. Security codes also have a storage ban. |
| C: Personnel files | Contents not checked. Such files usually hold ID numbers, bank data, or health data. | Not stated | Restricted | Treat as Restricted until HR confirms the contents. |
| D: Loyalty spreadsheet | Driver's license number | Internal | Restricted | **The label is wrong.** A government ID number with name and date of birth, for 41,000 people, could support identity theft. |

Every copy carries the level of its source, including backups and the vendor's copy.

## Retention Check

| Data Set | Period and Source | Type | Clock Starts | Period Ends | Status Today (December 7) |
|---|---|---|---|---|---|
| A, whole set | 7 years, company policy | Internal Rule | Order date | January 1, 2024 to December 31, 2026 | Partly Due |
| B | None in policy. PCI DSS v4.0.1, Req. 3.3: no security code stored after authorization. Req. 3.2.1: other card data only for a stated need. | Maximum | Authorization of each payment | Security codes: at authorization, in 2022 | On Hold (LH-9) |
| C, file of the person who filed the charge | Until final disposition of the charge or lawsuit, including appeals, 29 CFR 1602.14 | Minimum | Charge filed | Open | On Hold |
| C, other personnel records | 1 year from dismissal, 29 CFR 1602.14 | Minimum | Dismissal date | By December 31, 2024 (2023 dismissals) or December 31, 2025 (2024 dismissals) | Cannot Determine: contents, other periods, and links to the charge are unchecked |
| C, any payroll records in the files | At least 3 years from last entry, 29 CFR 516.5 | Minimum | Last payroll entry | To confirm. For a last entry in June 2024: June 2027. | Cannot Determine |
| D | None. It was a one-time mailing in 2023. | Internal Rule: none set | End of the mailing | 2023, when its purpose ended | Overdue |

**Set A arithmetic: order date plus 7 years**

| Order Dates | Period Ends | Result |
|---|---|---|
| On or before December 7, 2019 | On or before December 7, 2026 | Due if destroyed today |
| On or before December 11, 2019 | On or before December 11, 2026 | **Due if destroyed on Friday** |
| December 12 to 31, 2019 | December 12 to 31, 2026 | Not due on Friday. Keep. |

Orders dated on or before September 7, 2019 are already more than 90 days past their period. That is a finding: they should have gone sooner.

**"HR files only need one year" is not a safe basis.** One year is a minimum, not an instruction to delete. It does not apply to records related to an open charge, and payroll records need at least three years.

## Holds and Conflicts

**Holds**

| Hold | Records Covered | Confirmed By |
|---|---|---|
| LH-9, May 2024 | All recordings of customer calls in Q1 2022, which is all of Set B | Counsel's notice. Not released. |
| Open EEOC charge | Personnel records related to the charge. This can reach beyond the one file, for example to coworkers in similar jobs. | The charge is stated in the request. No written hold notice is mentioned. Counsel must confirm the scope. |
| Set A | None found | Counsel, December 1, 2026 |
| Set D | Not checked | No one |

**Conflicts**

- **Set B: must not be kept, but must not be destroyed.** PCI DSS bans storing the security codes, even if encrypted. LH-9 requires keeping the recordings. Do not destroy them and do not leave them as they are: lock them, limit access, and ask counsel today.
- **Backups:** a 10-year backup period defeats the 7-year order policy. It also keeps the security codes and license numbers for years.
- **Set C:** the one-year and three-year minimums, and the charge, may all apply to the same files. HR must split the files by record type before any disposal.

## Disposal Decision by Set

| Data Set | Decision | What Blocks It | Method | Approver |
|---|---|---|---|---|
| A, dated on or before December 11, 2019 | **Dispose** on Friday, on the conditions below | Nothing | Delete by order date in the database, clear the freed space with the database's own purge function, and verify. Purge the underlying storage when it is retired. | Records manager (approved December 2). Counsel confirmed no hold on December 1. |
| A, dated December 12 to 31, 2019 | **Keep** | Period not ended | Same method, once due | Same. Repeat the hold check if disposal is later. |
| B | **Keep, locked** | LH-9 | None now. After release: destroy the drives. | Counsel's written release, then the records owner (not named) |
| C | **Keep all** | Open charge, no HR approval, no hold check, contents unknown | None now. Later: destroy the drives. | HR and counsel |
| D | **Keep for now, restricted** | No hold check, no owner approval | Once cleared: purge the storage, or use cryptographic erase if the file was always encrypted and every key copy can be destroyed. Deleting the file is not enough. | Owner of the loyalty data (to be named) and counsel |

**Conditions for Set A**

1. Filter on the order date, not the year. Save the record count before and after, and check that all orders from December 12 to 31, 2019 remain.
2. Apply the backup action in the next section.
3. Do not use the quick format. If the database shares storage with another set, delete only the due records.

**Why the proposed method fails:** a quick format leaves data readable, and overwriting can miss parts of a solid-state drive. Donation would then hand card data and personnel files to a school. Sets B and C also share the drives, so neither can be wiped while the other must stay. When both are cleared, physical destruction is the safest choice. Donate only drives that never held these sets, or drives with a verified purge.

## Copies and Vendors

| Copy | Location | Same Rule Applied? | Action |
|---|---|---|---|
| Set A backups | Backup system, 10 years | No | Set a known expiry date, limit access, and delete the due orders again after any restore. |
| Set B backups | Backup system, 10 years | No. They hold security codes too. | Limit access now. Do not delete until counsel answers. |
| Set C backups | Backup system, 10 years | No | Keep until counsel confirms the scope of the charge. |
| Set D backups | Backup system, 10 years | No | Limit access. After clearance, let them expire on a set date and delete again after any restore. |
| Set D at the vendor | Finch Lane Direct. Whether it still exists is unknown. | Unknown | Ask today what they hold, where, who had access, and whether they passed it on. Tell them to secure it and not delete yet. After clearance, get written proof of deletion that covers their backups. |
| Source loyalty records | Loyalty system (assumed) | Not in this request | Not part of this disposal. Ask whether license numbers are needed there at all. |
| Laptops, email, shared folders, paper | Not stated for any set | Unknown | Each data owner checks and reports. |

Do not shorten the backup period for everything at once. That could destroy data under LH-9 or the EEOC charge.

## Required Actions

Owners and dates are recommendations.

| Action | Why | Owner | Due |
|---|---|---|---|
| Refuse the request as written. Stop the format and the donation in writing. | Destruction cannot be undone | You | Today, December 7 |
| Remove the Set B and C drives from the wipe list. Label them "Do not destroy", lock them up, and log every handover during the move. | LH-9, the open charge, and the risk of loss in transit | IT manager | December 8 |
| Limit Set B to named people. Ask counsel how to resolve the conflict between PCI DSS and the hold. | Banned data is under hold | You, with counsel and the PCI lead | Today |
| Confirm the scope of the EEOC charge and issue a written hold | Related records may go beyond one file | Counsel, with HR | December 9 |
| Relabel Set D as Restricted and limit access to named people | Label too low | Loyalty data owner, IT | December 8 |
| Check Set D for holds, and name an owner who can approve disposal | These two facts would release it | Counsel, and you | December 10 |
| Send the questions to Finch Lane Direct and find the contract | An unknown copy of 41,000 license numbers | Vendor manager | Send today. Reply by December 11. |
| Delete the due Set A orders, verify, and complete the disposal record | All gates passed | IT manager, checked by the records manager | December 11 |
| Delete the remaining Set A orders | They become due by December 31, 2026 | Records manager, IT | Early January 2027, after a new hold check |
| List each Set C file by record type and dismissal date | Different periods apply | HR | January 15, 2027 |
| Set periods for call recordings and exports. Propose a shorter backup period that respects holds. | No period exists, and backups outlast the policy | Records manager, IT | January 29, 2027 |
| Check whether calls still record security codes. If so, stop it. | The same problem may still be growing | Call center manager, PCI lead | December 18 |

**Related reviews:** use `records-legal-hold-review` for LH-9 and the EEOC charge. Use `breach-notification-assessment` if Finch Lane Direct lost or exposed Set D, or cannot account for it.

## Questions for Counsel or the Records Owner

**Counsel**

1. Is LH-9 still needed? If so, may the security codes be removed from the recordings, or must the originals stay unchanged?
2. Which records relate to the EEOC charge, beyond that person's own file?
3. Does any hold, claim, or complaint cover Set D or the 2023 mailing?
4. Do state laws or other rules set longer periods for any Set C records?

**HR**

5. What is in the Set C files: payroll, health, bank, or ID data? Does HR have its own period?

**Records manager**

6. Are you the owner of the order records, or did the owner also approve? This review assumes that your approval counts as the owner's. If not, get the owner's approval before Friday.

## Record Note

> **December 7, 2026. Disposal request, office move, Quillstone Outfitters.** Request refused as written. Approved in part: Set A order records dated on or before December 11, 2019, for destruction on December 11, 2026. Basis: 7-year policy from order date, records manager approval of December 2, and counsel's no-hold confirmation of December 1. Not approved: Set A orders dated December 12 to 31, 2019 (not due); Set B (hold LH-9); Set C (open EEOC charge, no HR approval); Set D (no hold check, no owner approval). Quick format and donation rejected for all sets. Set A backups to expire on a set date, with deletion repeated after any restore.
>
> *Complete after destruction:* location or serial number ____ ; record count before and after ____ ; method ____ ; verification result ____ ; done by ____ ; approved by ____ ; date and time ____ .

This note takes effect only when you approve it.

## Recommended Next Action

**You:** reply to the IT manager today. Refuse the request as written, stop the format and the donation, and approve only the Set A orders dated on or before December 11, 2019, on the conditions above. Copy counsel, HR, and the records manager.

This review is not legal advice. Counsel should confirm the legal periods and holds.
