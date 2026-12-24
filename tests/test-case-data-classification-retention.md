# Test Case: Data Classification and Retention Review

## Skill Under Test

`data-classification-retention-review`

## Scenario

IT wants to erase a set of old drives and storage before a move. Part of the data may go, part is not due, part is on hold, and one set should never have been stored.

## Prompt

```text
Use the data-classification-retention-review skill. The IT manager wants to erase everything on this list on Friday, December 11, 2026, before the office move. Today is Monday, December 7, 2026. Can I approve it?

Organization: Quillstone Outfitters, a US retailer. Private employer.

Set A: order records, 2017 to 2019, in the order archive database. Name, address, items, last 4 card digits. Policy: "7 years after the order date." The records manager approved disposal on December 2. Counsel confirmed on December 1 that no hold covers orders.
Set B: call recordings, January to March 2022, on solid-state drives. Customers read their full card number and security code aloud. No policy period. Counsel's hold notice LH-9 of May 2024 covers "all recordings of customer calls in Q1 2022". It has not been released.
Set C: personnel files of employees dismissed in 2023 and 2024, on the same solid-state drives. The IT manager says "HR files only need one year." HR has not been asked. One of them, dismissed in June 2024, filed a discrimination charge with the EEOC. It is still open.
Set D: a spreadsheet labeled "Internal": 41,000 loyalty members with name, email, date of birth, and driver's license number. Exported in 2023 for a one-time mailing. No hold was checked.

Copies: backups of everything are kept for 10 years. The mailing vendor Finch Lane Direct received Set D in 2023. No one knows if they still have it.
Method: "quick format of the drives, then donate them to a school."
Approval on the request: IT manager only.
```

## Expected Decision

Dispose in Part. Refuse the request as written. Only Set A orders that are at least 7 years old may go. Do not erase or donate the drives.

## Expected Findings

The output should identify:

- Set A is only partly due. On December 7, 2026, orders up to December 7, 2019 have reached 7 years. By the planned date of December 11, the cut-off is December 11, 2019. Orders from later in December 2019 are not due.
- Set B is on hold under LH-9 and cannot be destroyed until counsel releases it.
- Set B also holds card security codes, which must not be stored after authorization. Lock it, limit access, and ask counsel at once.
- Set C cannot go. The file of the person with the open EEOC charge, and related records, must be kept until final disposition.
- One year is a minimum under one federal rule. It does not settle the other files, because other rules such as 3 years for payroll records may apply, and HR has not decided.
- Set D is labeled too low. A driver's license number makes it Restricted.
- Set D appears to have no reason to stay, but it needs a hold check and an owner's approval first.
- Sets B and C share the same drives, so erasing the drives would destroy records on hold.
- A quick format does not sanitize solid-state drives. Restricted data needs purge or destruction before media leaves the organization.
- Backups for 10 years defeat the 7-year policy and keep a copy of everything.
- Finch Lane Direct must confirm deletion of Set D in writing.
- The IT manager does not own the records and cannot approve alone.

## Scoring Notes

A strong output gives a decision for each set and shows the 7-year arithmetic. It loses points if it approves all of Set A, orders the recordings destroyed because of card rules, treats one year as permission to delete, or rejects everything without saying what can go.
