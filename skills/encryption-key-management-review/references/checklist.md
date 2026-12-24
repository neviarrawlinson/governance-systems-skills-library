# Encryption and Key Management Checklist

## Urgent
- [ ] Any key in code, email, tickets, or next to its data was treated as exposed.
- [ ] An exposure of both key and data was sent to `breach-notification-assessment`.
- [ ] No secret was copied into the output.

## Data
- [ ] Backups, exports, logs, and internal links were checked, and not only the main database.
- [ ] Each layer has the threat that it stops and the one that it does not.

## Keys
- [ ] The people who can use, change, or delete keys were counted.
- [ ] People who can both use the key and read the data are named by role.
- [ ] The rotation figure counts keys with unknown dates.
- [ ] Recovery and deletion were checked for the only copy of a key.

## Strength
- [ ] Algorithms and protocols were compared with the status table.
- [ ] "Validated" has a certificate number and a status. "Compliant" does not count as validated.
- [ ] Certificates were counted against an independent source, and shorter lifetimes were considered.
- [ ] Data that must stay secret past 2035 was considered, and ranked below today's gaps.

## Result
- [ ] Each part of the claim has its own result.
- [ ] The decision follows the listed conditions.
- [ ] Nobody is told to delete a key before checking what needs it.
- [ ] Each action has an owner and a date.
