**No, do not send it.** No part of the draft can be sent as written. Before you work on the wording, start a breach assessment today: the exposed patient-messages key was never replaced. Use the replacement wording below after counsel reviews it.

### Encryption Review Summary

Scope: Patient database, nightly export, imaging archive, patient-messages storage, lab link, 22 keys, public certificates  
Mode: Review  
Sensitive Data: Patient health information, 48,000 patients  
Recommended Decision: **Not Adequate**  
Can the Claim Be Made?: **No**  
Primary Reason: One key was exposed and is still in use, the export password sits beside the export, the only imaging key is on one laptop, and imaging and the lab link depend on methods that are no longer approved.

### Act Now

1. **Patient-messages key (exposed, not replaced).** 60 contractors could read it from August 4 to November 20, 2026 (108 days). It has stayed in use for 103 days since. Deleting the line did not undo this, and the repository history may still hold the key.
   - Start `breach-notification-assessment` and call counsel **today**. HIPAA notice is due without unreasonable delay, and within 60 days of discovery. If November 20 counts as discovery, day 60 was **January 19, 2027**. Counsel decides whether notice is owed.
   - Save the key-use, storage, and repository logs from August 4 onward, then check them.
   - Replace the key, encrypt the messages again, confirm nothing still needs the old key, then disable it. Do not delete it yet.
2. **Nightly export.** 23 people can get both the file and its password. Treat the password as exposed. Save the bucket logs, cut access, move the password to a secrets store, and change it. Protect or securely remove old exports, after checking retention duties and legal holds. Include this in the breach assessment.
3. **Imaging key.** Make a protected recovery copy today, held apart from the engineer and the archive, and test it. Do not wipe or replace the laptop first.
4. **Lab link.** Results cross the internet on TLS 1.0. Call the lab today to agree on a move to TLS 1.2 or 1.3.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
| "All patient data is encrypted at rest" | **True in Part** (cannot be sent) | Right for the database disk. Not effective for the export (password beside it) or messages (exposed key). Imaging uses disallowed Triple DES. Backups and laptops are not described. |
| "...and in transit" | **False** | The only link described uses TLS 1.0. It encrypts, but is deprecated and should not be presented as protection. |
| "with FIPS-validated encryption" | **Not Proven** | The key service certificate is Historical, which does not support "validated" alone. Imaging has only a vendor's "compliant" claim, with no certificate number. Nothing is shown for the other items. |
| "Keys are rotated every year" | **True in Part** (cannot be sent) | Right for 15 of 22 keys (68%) in the last 12 months. 4 are older and 3 have no owner or date. |

### Data and Encryption

| Data Store or Link | Encryption and Layer | Stops | Does Not Stop | Result |
|---|---|---|---|---|
| Patient database | AES-256, disk | A stolen disk | Anyone signed in, including platform-admin | Sound algorithm, weak key control |
| Nightly export | Password-encrypted file; algorithm not provided | Someone who gets only the file | The 23 people who can read the bucket | Not effective |
| Imaging archive | Triple DES; layer not provided | Someone without the key, for now | Anyone with the key; loss of the only key | Not approved for new images |
| Patient-messages | Not provided | Someone without the key | Anyone who copied the key and can reach the storage | Not effective |
| Lab link | TLS 1.0, in transit | Casual listening | Attacks on an outdated protocol | Not effective |

### Keys and Access

| Key or Group | Who Can Use, Change, or Delete It | Rotation | Recovery | Issue |
|---|---|---|---|---|
| All cloud key service keys | platform-admin, 9 people | See below | 7-day deletion wait, no alert | The same people can read the data, delete keys, and turn off the log |
| Export password | At least 23 people can read it | Not provided | Not provided | Stored with the data |
| Imaging key | One engineer | Not provided | None: only copy | Images must be kept 10 to 30 years |
| Patient-messages key | Readable by 60 contractors for 108 days | Not replaced | Not provided | Exposed and in use |

**Rotation:** 15 ÷ 22 = 68.2%. Not shown as rotated: 4 older + 3 unknown = 7 (31.8%). The oldest key, from January 2023, is about 4 years old. The guide's default limit for a data key is up to 2 years.

### Algorithms, Modules, and Certificates

| Item | In Use | Status | Action |
|---|---|---|---|
| AES-256 | Database | Approved | Keep |
| Triple DES | Imaging, including new images | Disallowed by NIST for new encryption after December 31, 2023; reading old data is allowed | Move new images to AES, then convert old ones |
| TLS 1.0 | Lab link | Deprecated (RFC 8996, 2021) | TLS 1.2 or 1.3 |
| Key service module | FIPS 140-2 certificate | Historical | Get the certificate number and the provider's FIPS 140-3 plan |
| Imaging module | "FIPS compliant" | Not validated on these facts | Ask the vendor for certificate number, version, and platform |
| Public certificates | 61 found, 48 listed | At least 13 unlisted; 2 expired in January; all renewed by hand | List them all and automate. New public TLS certificates are limited to 100 days from March 15, 2027. |

NIST rules bind US federal agencies and those whose contracts say so. Here they are a benchmark, unless your policy or another contract requires them.

### Issues and Actions

Owners and dates are recommendations.

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Patient-messages key exposed | High; Critical if the data was also exposed | Never replaced, logs unchecked | Act Now 1 | Security lead; privacy officer for breach assessment | Start Mar 3; new key Mar 5 |
| Export password beside file | High; Critical if logs show someone without permission took both | 23 people can open it | Act Now 2 | Cloud lead | Mar 5 |
| Only imaging key on one laptop | High | One loss could make the archive unreadable | Act Now 3; then move to a managed key service | Imaging lead | Copy Mar 3; move Mar 31 |
| Lab results on TLS 1.0 | High | Patient data over the internet | Upgrade and turn off TLS 1.0. If the lab cannot, use another secure route. | Network lead | Mar 12 |
| Inaccurate draft to insurer | High | Parts are false or unproven | Replace it. Check whether earlier answers said the same. | IT director, counsel | Mar 10 |
| platform-admin powers | High | 9 people, no independent watch shown | Split key, data, and log duties. Send logs elsewhere, add alerts, set the longest deletion wait, require two people to delete. | Cloud lead | Alerts, wait Mar 5; split Mar 31 |
| Triple DES on imaging | High (provisional) | Outside access is unknown | Encrypt new images with AES. Convert old ones and verify before retiring the old key. | Imaging lead, vendor | Plan Mar 19; new images Apr 30 |
| 7 keys overdue or undated | Medium | Rotation not shown | Assign owners, find dates and uses, then rotate | Security lead | Mar 31 |
| Manual certificates | Medium | Unlisted items, expiries, shorter lifetimes | Full list with owners, then automated renewal | Network lead | List Mar 12; automate Apr 30 |
| Key service module Historical | Low; High if a law or contract requires a current certificate | Certificate status | Check the policy wording and the provider's plan | IT director | Mar 10 |

### Long-Term Secrecy

New images kept 10 years run to 2037, and some for 30 years to 2057, so they pass 2035. AES is not expected to need replacing because of quantum computers. The public-key methods on the lab link and any imaging links are not provided. Next step: after the fixes above, list those links and ask vendors for their ML-KEM (FIPS 203) plans.

### Statement That Can Be Made Today

For the insurer, after review by counsel and your broker:

> "As of March 3, 2027, our patient record database uses AES-256 disk encryption, with keys in a cloud key service. That service used a module validated under FIPS 140-2; the certificate is now historical. We do not claim that all our encryption is FIPS-validated.
>
> A current review found gaps. Our imaging archive uses Triple DES, one external link carrying lab results uses TLS 1.0, and the password for a nightly database export is stored with the export. Fifteen of 22 encryption keys were rotated in the last 12 months. Four are older, and three have no confirmed date. Key access and recovery also need improvement. In November 2026 we found an encryption key in a code repository, and its replacement and the review of possible access are not yet complete. We are preparing a dated plan to correct these gaps and can share it."

Update it if facts change before sending. If the insurer's form asks yes or no whether all patient data is encrypted, or whether encryption is FIPS-validated, do not answer an unqualified "yes".

### Missing Information

- Do the logs show use of the messages key, or downloads of the export, by anyone without permission?
- Could the contractors reach the messages storage? Is the key still in the repository history or in copies?
- What exactly does the insurer ask, and does the policy or any contract require current FIPS validation or incident notice?
- Can the imaging archive be reached from outside, or does its media leave your control?
- How are database backups, laptops, and other links encrypted?
- Does anyone independent watch platform-admin?

### Encryption Record Note

> March 3, 2027. Encryption review, Fenwick Vale Clinics. Decision: Not Adequate. The draft insurer statement was not supported. Main findings: patient-messages key exposed August 4 to November 20, 2026 and not replaced; export password stored with the export; only imaging key on one laptop; Triple DES on imaging; TLS 1.0 on the lab link; 9 platform-admins with combined key, data, and log powers; 15 of 22 keys (68%) rotated in 12 months. Breach assessment and counsel review recommended the same day. No legal conclusion was reached.

### Recommended Next Action

The IT director should hold the draft and call the privacy officer and counsel **today** to open the breach assessment, while the security lead saves the logs and starts replacing the patient-messages key.
