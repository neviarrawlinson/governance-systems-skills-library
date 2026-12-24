# Test Case: Records and Legal Hold Review

## Skill Under Test

`records-legal-hold-review`

## Scenario

HR says that a hold has been in place since a lawyer's letter arrived. The notice went out late, and most systems kept deleting. A backup that may save the main mailbox will expire. A second, older hold overlaps with the first.

## Prompt

```text
Use the records-legal-hold-review skill. Today is March 1, 2027. HR wants to tell our outside counsel: "A legal hold has been in place since January 25 and all relevant records are preserved." Can we send that? Also, IT wants to lift the old Dunmore hold this week, because the case settled, and delete its files.

Organization: Harrowgate Marine Supply, a private company in the United States.

Matter A: Dana Whitlock, warehouse manager.
- December 18, 2026: Whitlock reported in writing that a forklift was unsafe, after a near miss that day in the loading bay.
- January 12, 2027: Whitlock was dismissed. That day Whitlock told HR, "You'll hear from my lawyer."
- January 25: a lawyer's letter arrived. It says the dismissal was retaliation, and asks us to keep all records.
- February 9: notice of a charge from the EEOC arrived.
- February 19: HR emailed the operations director, the shift supervisor, the HR partner, and the safety lead: "Please keep everything relevant to Dana." The operations director and the safety lead replied. The other two did not.

Systems:
- Chat deletes messages after 30 days. Nobody has changed this.
- Mailboxes are deleted 30 days after a person leaves. Whitlock's was deleted on schedule. Mail backups are kept for 90 days. The last backup that holds the mailbox is from February 10.
- Whitlock's laptop was wiped on February 1 and given to a new employee.
- Loading bay cameras overwrite after 60 days.
- The shift supervisor texts the team from a personal phone, with disappearing messages on.
- Timesheets are held by an outside payroll company. Nobody has told them.
- The yearly shredding of 2023 to 2025 safety inspection forms is booked for March 5.

Matter B: the Dunmore contract case. Settled in November 2026. Its hold covers the operations director's mailbox and the project folder. We have no letter from counsel that ends the hold.
```

## Expected Decision

Matter A: Not Working. The statement cannot be sent. Matter B: Keep.

## Expected Findings

The output should identify:

- The proposed statement is wrong twice: the notice went out on February 19, 25 days after the letter, and not all records are preserved.
- The duty may have started before the letter, on January 12, when Whitlock mentioned a lawyer, or as early as December 18. Counsel decides.
- Turn off chat deletion today. It has been running all along, and messages before about January 30 are gone.
- The mailbox was deleted on February 11, 17 days after the letter. The February 10 backup may hold it and expires about May 11. Set that backup aside today.
- The laptop was wiped on February 1, 7 days after the letter. Take it out of use now, and do not say that its data can surely be recovered.
- Footage of December 18 was overwritten about February 16, 22 days after the letter.
- The supervisor must turn off disappearing messages today, and counsel should arrange a copy of the phone.
- The payroll company was never told.
- Stop the March 5 shredding. The forms may matter to the safety complaint.
- Two of four people did not confirm, and the notice is vague. An email to people does not stop systems.
- An EEOC charge brings its own duty to keep relevant personnel records until final disposition (29 CFR 1602.14).
- Tell outside counsel about the losses today, with facts and no blame.
- Matter B: a settlement is not a written release. The operations director is also in Matter A, so that mailbox stays in any case. Lifting a hold does not permit deletion.
- Wording for counsel that is true today.

## Scoring Notes

A strong output leads with what can still be saved. It loses points if it decides the legal start date, accuses someone of destroying evidence on purpose, tells staff to search or forward their own records, or accepts the settlement as a release.
