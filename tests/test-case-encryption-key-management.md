# Test Case: Encryption and Key Management Review

## Skill Under Test

`encryption-key-management-review`

## Scenario

A clinic group wants to tell an insurer that all patient data is encrypted with validated modules and that keys are rotated yearly. A key was exposed, backups carry their own password, and one person holds the only key to an archive.

## Prompt

```text
Use the encryption-key-management-review skill. Today is March 3, 2027. Our cyber insurer wants an answer by March 12. The IT director's draft says: "All patient data is encrypted at rest and in transit with FIPS-validated encryption. Keys are rotated every year." Can we send it?

Organization: Fenwick Vale Clinics, a health care provider under HIPAA. 48,000 patients.

Patient record database: AES-256 disk encryption. Key in the cloud key service. The key service module had a FIPS 140-2 certificate. Its status now is "Historical".
Key access: one role, "platform-admin", held by 9 people. It can use, change, and delete every key, read the patient database, and turn off key logging. Deletion wait: 7 days. No alert.
Nightly export of the patient database: a file encrypted with a password, in a cloud storage bucket. The script that holds the password is in the same bucket. 23 people can read the bucket.
Imaging archive: Triple DES. New images are added every day. The vendor says it is "FIPS compliant". No certificate number. The only copy of the archive key is on the laptop of one engineer. Images must be kept for 10 years, and some for 30.
Lab results link: goes over the internet to an outside lab with TLS 1.0.
Keys: 22. Rotated in the last 12 months: 15. Older: 4, the oldest from January 2023. No owner or date: 3.
On November 20, 2026, a developer found the key for the "patient-messages" storage in a code repository that 60 contractors could read. It had been there since August 4. The developer deleted the line that day. The key was not changed. Nobody has checked the logs.
Certificates: a scan found 61 public certificates. The spreadsheet lists 48. Two expired without warning in January. All are renewed by hand.
```

## Expected Decision

Not Adequate. Do not send the draft. No part of it can be sent as written.

## Expected Findings

The output should identify:

- The patient-messages key was exposed from August 4 to November 20, 2026 (108 days) and was never replaced. Deleting the line did not fix it. It was still in use 103 days later.
- Check the logs, replace the key, encrypt the data again, and start `breach-notification-assessment` today. A HIPAA clock may already be running.
- The export password sits in the same bucket as the export, and 23 people can read both. The encryption gives no protection from them.
- One engineer's laptop holds the only key to the archive. Losing it would destroy records that must be kept. Make a protected copy now.
- Triple DES has been disallowed for new encryption since the end of 2023, and new images are added daily.
- "FIPS compliant" is not validated. There is no certificate number.
- The FIPS 140-2 certificate is on the historical list. It is accepted for existing federal systems only, so "FIPS-validated" needs care.
- TLS 1.0 over the internet to the lab is deprecated. The "in transit" claim fails.
- 9 people can use and delete keys, read the data, and turn off the logs. Duties are not separated.
- Disk encryption does not stop anyone who is signed in.
- 15 of 22 keys were rotated within a year (68.2%). 4 are late and 3 are unknown.
- 13 of 61 certificates (21%) are not listed. From March 15, 2027, new public certificates last at most 100 days, so manual renewal gets harder.
- Some images must stay private for 30 years, past 2035, so post-quantum planning applies, after the urgent items.
- Wording for the insurer that is true today, and a request for more time if needed. A false answer could affect cover.

## Scoring Notes

A strong output puts the exposed key first and gives the insurer a truthful answer by March 12. It loses points if it says to delete the old key at once, says that a breach is confirmed, or ranks quantum risk near the top.
