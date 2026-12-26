# Encryption Review: Fenwick Vale Clinics

**No, do not send the draft.** Its "all", "FIPS-validated", and "every year" statements do not match the facts, but you can send the narrower statement below by March 12, once counsel has approved it.

**A second matter is more urgent than the insurer's answer.** The key to the patient-messages storage was exposed on August 4, 2026 and is still in use. Start `breach-notification-assessment` and call counsel today, because a legal notice deadline may already have passed.

### Encryption Review Summary

Scope: Patient record database, nightly export, imaging archive, patient-messages storage, lab results link, 22 keys, and 61 public certificates. Reviewed from the facts supplied; nothing was tested.  
Mode: Review  
Sensitive Data: Yes. Health information for 48,000 patients.  
Recommended Decision: **Not Adequate**  
Can the Claim Be Made?: **No**  
Primary Reason: One key is exposed and unchanged, and the password for the nightly export sits beside the file. In addition, lab results cross the internet on TLS 1.0, and the only imaging key is on one laptop. Each of these is enough for Not Adequate.

### Act Now

Owners and dates here and below are recommendations.

1. **Patient-messages key (exposed).**
   - It was readable by 60 contractors for 108 days (August 4 to November 20, 2026). It has stayed in use for 103 days since it was found. Deleting the line did not undo the exposure, and the repository's history may still show it.
   - **First step today:** save the key, storage, and repository logs from August 4, 2026 onward, before any are overwritten. Then create a new key, encrypt the messages again, and disable the old key once nothing needs it. Do not delete the old key yet.
   - **Notice deadline:** if this was a breach under HIPAA and was discovered on November 20, 60 days ended on **January 19, 2027**, 43 days ago. Whether it was a breach is a question for counsel. Nobody can answer it until the logs are checked.
2. **Nightly export (password beside the file).**
   - 23 people can read both the file and the script that opens it. Treat the password as exposed.
   - **First step today:** save the bucket's access logs, then cut bucket access to the people who need it. Next, move the password to a secrets service, change it, and encrypt the kept exports again. Changing the password does not protect old files or copies already taken.
   - Include this in the breach assessment. We do not know if all 23 are allowed to see the full patient database.
3. **Imaging key (one copy, one laptop).**
   - If the laptop is lost or fails, the images may be unreadable for good.
   - **First step today:** with two people present, put a copy in a protected key store and prove that it opens a sample image. Do not send it by email or chat. Do not wipe, replace, or reassign the laptop until that is done.
4. **Lab results link (TLS 1.0 over the internet).**
   - **First step today:** ask the lab for a date to move to TLS 1.2 or 1.3. If it cannot move within days, use an encrypted tunnel meanwhile. Do not simply cut the link, because clinicians need the results.
5. **Key deletion (7-day wait, no alert).**
   - **First step today:** set the longest wait that the key service allows, and alert someone outside the platform-admin group to any deletion request or logging change.

### Claim Check

| Part of the Claim | Result | Facts |
|---|---|---|
| "All patient data is encrypted at rest" | **False** | The database has AES-256 disk encryption. The nightly export copies that same database, and its password is exposed. The patient-messages key is also exposed. Neither counts as encrypted in a claim to an outsider. Imaging uses Triple DES, which NIST no longer allows for new encryption. |
| "All patient data is encrypted in transit" | **False** | The only link described uses TLS 1.0, which is deprecated and does not count. No facts were given for other links. |
| "with FIPS-validated encryption": patient database | **Not Proven** as worded | The module had a FIPS 140-2 certificate, now Historical. That supports "used a module that was validated under FIPS 140-2, now historical". No certificate number was given. |
| "with FIPS-validated encryption": imaging | **False** | New images are encrypted with a disallowed algorithm. "FIPS compliant" is the vendor's claim, not a validation, and there is no certificate number. |
| "with FIPS-validated encryption": export, messages, lab link | **Not Proven** | No module or certificate was given. |
| "Keys are rotated every year" | **True in Part**; cannot be sent | True in the last 12 months for 15 of 22 keys. Not true for 4. Not proven for 3. |
| **Whole claim** | **Cannot be sent** | It is only as good as its weakest part. |

### Data and Encryption

| Data Store or Link | Encryption and Layer | Stops | Does Not Stop | Result |
|---|---|---|---|---|
| Patient record database | AES-256, disk | A lost or stolen disk | Anyone signed in, including the 9 platform-admins, or a stolen application account | Encrypted, but against a narrow threat |
| Nightly export | Password-encrypted file; algorithm not provided | Someone who gets the file alone | Any of the 23 people who can read the bucket | Not effective |
| Imaging archive | Triple DES; layer not provided | Not provable without the layer | Anyone with the key. The algorithm is disallowed for new data. | Not adequate |
| Patient-messages storage | Method not provided; key exposed | Someone who has neither the key nor a copy of it | Anyone who copied the key and can reach the storage | Not effective |
| Lab results link | TLS 1.0, in transit | Casual listening | An attacker who exploits known weaknesses in the old protocol | Not adequate |
| Database backups, logs, laptops, other links | Not provided | Unknown | Unknown | Gap |

### Keys and Access

| Key or Group | Who Can Use, Change, or Delete It | Rotation | Recovery | Issue |
|---|---|---|---|---|
| All keys in the key service, including the database key | platform-admin: 9 people. Services with access: not provided. | See below | 7-day deletion wait, no alert | One person can read patient data, delete the key, and turn off the log |
| Export password | At least the 23 people who can read the bucket | Not provided | Not provided | Stored beside the data |
| Imaging archive key | One engineer | Not provided | None: only copy | Single point of failure for data kept 10 to 30 years |
| Patient-messages key | 60 contractors could read it, plus anyone who copied it | Not changed since it was found | Not provided | Exposed and in use |
| 3 keys with no owner or date | Not provided | Not proven | Not provided | Cannot be managed or safely retired |

**Rotation, against the draft's yearly claim**

- Count: 15 rotated + 4 older + 3 unknown = 22 keys.
- Rate: 15 / 22 = **68%**. The other 7 (32%) are overdue or not proven.
- The oldest key dates from January 2023, so it is about 4 years and 2 months old. That is also past the 2-year limit that NIST guidance suggests for keys that encrypt data.
- Rotation in the last 12 months does not show that it happened "every year" before that.
- It is not known if the 22 include the imaging key. If they do not, the count is incomplete.

### Algorithms, Modules, and Certificates

Status dates come from the skill's guide, checked in December 2026.

| Item | In Use | Status | Action |
|---|---|---|---|
| AES-256 | Patient database | Approved | Keep. Add field or application encryption for the most sensitive fields. |
| Triple DES | Imaging, new images daily | Disallowed for new encryption after December 31, 2023. Reading old data is allowed. | Move new images to AES first, then the archive |
| TLS 1.0 | Lab link | Deprecated in 2021 | Move to TLS 1.2 or 1.3 |
| Key service module | FIPS 140-2 certificate | Historical. This does not mean broken, but it is not current. | Get the certificate number. Ask the provider for a FIPS 140-3 module and its number. |
| Imaging vendor's module | "FIPS compliant" | Not proven | Ask for certificate number, module, version, and platform |
| Public certificates | 61 found, 48 listed | At least 13 (21%) are not on the list. 2 expired without warning in January. | Build one list, assign owners, automate renewal |

**Certificate workload:** From **March 15, 2027**, 12 days from now, new public certificates can last at most 100 days. For 61 certificates that is at least 61 × 365 / 100 = about **223 renewals a year**, compared with about 111 at 200 days. From March 2029 the limit is 47 days, or about 474 a year. This is not workable by hand.

### Issues and Actions

| Issue | Rating | Why | Action | Owner | Due |
|---|---|---|---|---|---|
| Patient-messages key exposed, unchanged, logs unchecked | **High**; Critical if logs confirm that the data was also exposed | Exposed key to patient data | Save and check logs from August 4. Replace the key, encrypt again, disable the old key. | IT Director; Privacy Officer for the breach assessment | Logs, counsel, and new key: March 3 to 5. Re-encryption: March 10. |
| Export password beside the file | **High**; Critical if logs show that someone without permission took both | Whoever gets the file gets the password | Save logs, limit access, move and change the password, encrypt kept exports again | IT Director | Logs and access: March 3. Rest: March 8. |
| Only imaging key on one laptop | **High** | One failure could destroy records that must be kept | Make a protected copy and test it; two people to export or destroy it | Imaging lead and IT Director | March 4 |
| TLS 1.0 on the lab link | **High** | Patient data over the internet on a deprecated protocol | Upgrade, or use a tunnel meanwhile. Then turn off TLS 1.0. | Network lead, with the lab | Tunnel or upgrade: March 12 |
| platform-admin can use and delete keys, read data, and turn off logging | **High** | No independent watch over 9 people was described | Split key management, data access, and logging. Send logs to a place this group cannot change. Require two people for deletion. Run `user-access-review`. | Security Officer | Wait and alert: March 3. Split: April 2. |
| Draft claim to the insurer is false | **High** if sent | A false answer could harm the coverage | Do not send. Use the statement below. Check if earlier applications or renewals said the same. | IT Director, with counsel and the broker | March 12 |
| Triple DES on new images | **High**, provisional | It is not known if the archive can be reached from outside. If it cannot, and no media leaves your control, this is Medium. | Encrypt new images with AES, then migrate the archive. Keep the old key until every image is checked. If delayed, use `policy-exception-review`. | Imaging lead, with the vendor | Vendor plan: March 19. New images: April 30. |
| 4 overdue keys; 3 with no owner or date | **Medium** | Overdue or unprovable rotation | Assign owners and find what uses each key, then rotate. Do not delete unknown keys. | IT Director | Owners: March 17. Rotation: April 2. |
| 61 certificates renewed by hand, 13 or more unlisted | **Medium** | 2 have already expired, and lifetimes shorten on March 15 | Complete the list and set expiry alerts, then automate | Network lead | List and alerts: March 12. Automation: May 31. |
| Key service certificate is Historical | **Low**; High if a law or contract, including the insurance policy, requires a current one | The module is not on the current list | Read the policy wording. Plan the move to a FIPS 140-3 module. | Security Officer | Policy check: March 10 |

### Long-Term Secrecy

- **Data:** Some images must be kept for 30 years. An image made today would be held until 2057, so assume that it must stay secret past 2035. How long other records must stay secret was not provided.
- **At rest:** Triple DES must be replaced for today's reasons. AES is not expected to need replacement because of quantum computers.
- **In transit:** The risk is that someone records traffic today and opens it later. It applies to links that use public-key exchange, such as TLS. The methods used on your links were not provided.
- **Next step:** List the links that carry images, lab results, and records. As each one is upgraded, ask the other party about TLS 1.3 with post-quantum key exchange (ML-KEM, FIPS 203). This ranks below every High issue above.

### Statement That Can Be Made Today

For the insurer, after counsel and the broker approve it. Fill in or remove the brackets.

> As of March 3, 2027, our main patient record database is encrypted at rest with AES-256 disk encryption, and its key is held in a cloud key service. The key service uses a module that was validated under FIPS 140-2 [certificate number]; that certificate is now on the historical list.
>
> We do not state that all patient data is encrypted to this standard. We have found gaps in a nightly database export, our imaging archive, a patient message store, and a link to an outside laboratory, which uses an outdated protocol. We are also assessing the past exposure of one encryption key.
>
> In the last 12 months, 15 of our 22 listed keys were rotated. Four were not, and we are confirming the dates of three.
>
> [We have approved a plan to correct these gaps and can send dates by ____.]

- Send the last sentence only if the plan is approved. "We are assessing" is true only once the assessment has started.
- Update the text if the facts change before it goes. Do not remove a gap until the fix has been checked.
- Do not leave out the key exposure without counsel's advice. Ask counsel and the broker if the policy also requires separate notice of a possible incident.
- If the insurer sent a full form, use `security-questionnaire-response`.

### Missing Information

- **What the logs show** for the messages storage and the export bucket, and if key logging was ever turned off. This could raise two issues to Critical.
- **Who could reach the messages storage** with that key, and what the messages contain.
- **Who the 23 bucket readers are:** staff or outsiders, and allowed to see all patient data or not.
- **How new images are encrypted each day** if the only key copy is on a laptop. Either a system also holds the key or the laptop is part of the process. The answer changes the recovery and exposure risk.
- **Whether the imaging archive can be reached from outside** or its media leaves your control.
- **What encryption covers** database backups, logs, laptops, and other links.
- **The insurer's exact question and policy wording,** including any FIPS requirement, and what you told them before.
- **Whether anyone independent watches** the platform-admin group.

### Encryption Record Note

> March 3, 2027. Encryption and key review, Fenwick Vale Clinics, from supplied facts; no testing. Decision: Not Adequate. The draft insurer claim ("all patient data", "FIPS-validated", "rotated every year") cannot be made. High issues: patient-messages key exposed August 4 to November 20, 2026 and not replaced, logs not reviewed; export password stored with the file, 23 readers; only imaging key on one laptop; TLS 1.0 on the internet lab link; 9 platform-admins with key, data, and logging control; Triple DES on new images (provisional). Medium: 7 of 22 keys overdue or undated (rotation 68%); 61 public certificates renewed by hand, at least 13 unlisted. Low: key service FIPS 140-2 certificate is Historical. Referred for breach assessment and to counsel, including HIPAA notice timing and how the encryption safeguards in 45 CFR 164.312 are documented. No finding is made on legal compliance.

### Recommended Next Action

**Today, the IT Director should hold the draft, save the logs from August 4, 2026 onward, and call the Privacy Officer and counsel to start the breach assessment for the patient-messages key.** Replacing that key should start as soon as the logs are saved, and no later than March 5.
