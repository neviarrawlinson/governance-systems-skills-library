# Classification and Handling Guide

Use the organization's own levels when provided. Otherwise use these.

## Levels

| Level | Harm if Exposed | Examples |
|---|---|---|
| Public | None | Published pages, press releases |
| Internal | Minor | Procedures, internal notices with no personal or secret content |
| Confidential | Real harm to the organization or to people | Customer contact lists, contracts, pay bands, security plans, source code |
| Restricted | Serious harm, or data with special legal rules | Government ID numbers, bank and card data, health records, biometrics, precise location, passwords and keys, sealed investigations |

## Rules

1. The most sensitive element sets the level of the whole set. Remove that element to lower the level.
2. Raise the level when the combination or the volume increases the harm. Record the reason.
3. A copy keeps the level of its source. A summary may be lower if no person or secret can be found in it.
4. Unknown content is Confidential until someone has checked it. If that kind of record usually holds ID numbers, health data, or bank data, as personnel files do, treat it as Restricted.
5. An integrity or availability need is separate. Public data can still be critical to keep correct. FIPS 199 rates all three.

## Handling

| Control | Internal | Confidential | Restricted |
|---|---|---|---|
| Access | Staff | Named roles | Named people, reviewed at least twice a year |
| Encryption | In transit | In transit and stored | In transit and stored, with managed keys |
| Use in test systems | Allowed | Masked | Not allowed unless changed so that no one can be found |
| Sharing outside | With approval | Contract needed | Contract and security review needed |
| Logs of access | Not needed | Recommended | Needed |

These are defaults from this library. A law, a contract, or a policy may be stricter.

## Destruction Methods

NIST SP 800-88 Rev. 2 (September 2025) replaced Rev. 1. It has three methods.

| Method | Meaning | Fits |
|---|---|---|
| Clear | Overwrites the space that a user can reach, or uses a proper reset | Lower levels, when the media stays inside the organization |
| Purge | Makes recovery infeasible even with laboratory tools. Includes cryptographic erase. | Confidential and Restricted, and media that leaves the organization |
| Destroy | Makes the media unusable and the data unrecoverable | Restricted, failed drives, and media that cannot be purged |

- Deleting files, emptying a recycle bin, or a quick format is not sanitization.
- Overwriting may miss parts of a solid-state drive. Use the maker's purge command, cryptographic erase, or destruction.
- **Cryptographic erase** works only if the data was encrypted for its whole life, the encryption is strong, and every copy of the key is destroyed.
- **Cloud storage:** you cannot reach the media. Rely on cryptographic erase where you control the key, on the provider's deletion terms, and on proof of both.
- **Backups:** if one record cannot be removed, let the backup expire on a known date, limit access, and delete the record again after any restore.
- **Paper:** cross-cut shredding or burning, with a record.

A disposal record states what was destroyed, the date range, the location or serial number, the method, the check that it worked, who did it, who approved it, and when.

## Framework References

| Source | Reference |
|---|---|
| ISO/IEC 27001:2022 Annex A | A.5.12 classification, A.5.13 labeling, A.5.33 protection of records, A.7.14 secure disposal or reuse of equipment, A.8.10 information deletion |
| NIST SP 800-53 Rev. 5 | RA-2 categorization, SI-12 management and retention, MP-6 media sanitization, SR-12 component disposal, CM-12 information location |
| NIST CSF 2.0 | ID.AM-05 priority by classification, ID.AM-07 data inventories, ID.AM-08 life cycle, PR.DS-01 stored data |
| SOC 2 | C1.1 and C1.2 when Confidentiality is in scope, CC6.5 for disposal of assets, and P4 when Privacy is in scope |
