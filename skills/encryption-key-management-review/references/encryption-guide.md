# Encryption and Key Management Guide

Use the organization's own standard when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## What Each Layer Stops

| Layer | Stops | Does Not Stop |
|---|---|---|
| Disk or volume | A lost or stolen disk | Anyone signed in to the running system |
| Database (transparent) | Copied database files and backups made by the database | Database administrators and stolen application accounts |
| Field or application | Database administrators and copied exports | A stolen application account that can decrypt |
| File or object storage | Loss of the storage hardware, and access without key permission if the key policy is separate | Anyone who has both permissions |
| In transit (TLS) | Listening and changes on the network | Anything before or after the link |
| Backup | Lost or copied backup media | Someone who can also reach the key |

A tool that decrypts automatically for a user protects nothing from that user.

## Key Handling

- Keep the key apart from the data: different account, different administrators, separate logs.
- No one person should be able to use a key, delete it, and erase the log of it.
- Two people are needed to export or destroy a key that protects critical data.
- Keep a tested way to recover keys for data that must be kept. A key that lives with one person is a single point of failure.
- Set the longest waiting period that the key service allows before a critical key is deleted, and send an alert.

## Rotation Defaults

NIST SP 800-57 Part 1 Rev. 5 suggests these limits on how long a key is used to protect new data. It is guidance, and risk can shorten it.

| Key | Suggested Limit |
|---|---|
| Symmetric key that encrypts data | Up to 2 years |
| Key that wraps other keys | Up to 2 years |
| Master key used to derive others | About 1 year |
| Private key that signs | 1 to 3 years |

- **Rotation rate** = keys rotated within the policy period / all keys in scope. Keys with unknown dates stay in the bottom number and count as not proven.
- Replace a key at once if it is exposed, or if someone who held a copy leaves. This does not wait for the schedule.
- Many key services keep old versions so that old data can be read. After an exposure, the old version is still a risk.

## Status of Algorithms and Modules

Checked in December 2026.

| Item | Status |
|---|---|
| AES with 128, 192, or 256 bits | Approved. NIST does not expect to replace it because of quantum computers. |
| Triple DES | NIST disallowed it for new encryption after December 31, 2023. Reading old data is allowed as legacy use. |
| SHA-1 | NIST plans to end all use by December 31, 2030. Already disallowed for most new signatures. |
| TLS 1.0 and 1.1 | Deprecated by the IETF in RFC 8996 (2021). Use TLS 1.2 or 1.3. |
| RSA, elliptic curve, and Diffie-Hellman | Allowed today at 112 bits of strength or more, such as RSA 2048. NIST IR 8547, final in October 2026, deprecates them after 2030 and disallows them after 2035. |
| Post-quantum standards | FIPS 203 (ML-KEM, key exchange), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA, signatures), August 2024 |
| FIPS 140-2 certificates | Moved to the historical list after September 21, 2026. US agencies may keep these modules in existing systems only. New systems need FIPS 140-3. |

NIST rules bind US federal agencies and those whose contracts say so. For others they are the usual benchmark. SP 800-57 Part 1 Rev. 6 and SP 800-131A Rev. 3 were drafts in December 2026.

**Collect now, decrypt later:** someone can record traffic today and open it when a quantum computer exists. This matters for data that must stay secret for many years. It affects key exchange, not signatures.

## Certificate Lifetimes

The longest lifetime allowed for a new public TLS certificate:

| Issued | Maximum |
|---|---|
| March 15, 2026 to March 14, 2027 | 200 days |
| March 15, 2027 to March 14, 2029 | 100 days |
| From March 15, 2029 | 47 days |

Renewal by hand becomes hard to keep up. Private certificates inside the organization are not covered by these limits.

## Issue Ratings

| Rating | Meaning |
|---|---|
| Critical | Sensitive data and its key are both confirmed as exposed, or the only key to critical data is already lost |
| High | Sensitive data has no effective encryption, a key is exposed, a key sits with the data, one person holds the only copy, or a claim to a customer, an insurer, or a regulator is false |
| Medium | Overdue rotation, old protocols on a trusted internal link, wide key access with good logs, or manual certificates |
| Low | Paperwork, or a gap that touches no sensitive data |

A disallowed algorithm on sensitive data rates High if the data can be reached from outside or the media leaves your control. Otherwise rate it Medium. If you do not know, use High and add "provisional". The decision can still be Not Adequate.

A deprecated protocol, such as TLS 1.0, that carries sensitive data over the internet rates High.

A file whose password sits beside it, open only to people inside the organization, rates High. It becomes Critical if logs show that someone without permission took both.

A module on the historical list rates Low, unless a law or a contract requires a current certificate. Then it rates High.

A group that can use the keys, delete the keys, and read the data rates High if nobody independent watches its actions.

## Rules and Frameworks

Checked in December 2026. Ask counsel which rules apply.

| Source | What It Asks |
|---|---|
| HIPAA Security Rule | Encryption at rest, 45 CFR 164.312(a)(2)(iv), and in transit, 164.312(e)(2)(ii). Both are "addressable": do it, or document why not and use a fair alternative. A 2025 proposal would make encryption required. It is not final, and is projected for July 2027. |
| HIPAA breach rules | Notice duties apply to "unsecured" health information. If the key was exposed too, the encryption may not count. Notice is due without unreasonable delay, and within 60 days of discovery, so an old exposure may already be late. Ask counsel today. |
| New York, 23 NYCRR 500.15 | Encrypt nonpublic information in transit over external networks and at rest, to industry standards. At rest only, and only where encryption is infeasible, the CISO may approve another control in writing, reviewed at least yearly. |
| FTC Safeguards Rule, 16 CFR 314.4(c)(3) | Encrypt customer information in transit over external networks and at rest. Where that is infeasible, use other controls that the Qualified Individual reviews and approves. |
| GDPR Article 32 | Names encryption as an example of a suitable measure, based on risk |
| PCI DSS v4.0.1 | 3.5.1 make stored card numbers unreadable. 3.5.1.2 disk encryption alone is not enough except on removable media. 3.6 and 3.7 protect and manage keys. 4.2.1 strong cryptography on open networks. 4.2.1.1 inventory of trusted keys and certificates. 12.3.3 review cipher suites and protocols at least every 12 months. |
| EU, Delegated Regulation 2024/1774 under DORA | Article 7: manage keys through their life, replace lost or exposed keys, and keep a register of certificates, at least for assets that support critical or important functions |
| NIST SP 800-53 Rev. 5 | SC-8 in transit, SC-12 key management, SC-12(1) availability if keys are lost, SC-13 cryptography, SC-17 certificates, SC-28 at rest |
| NIST CSF 2.0 | PR.DS-01 data at rest, PR.DS-02 data in transit, PR.DS-11 backups |
| ISO/IEC 27001:2022 Annex A | A.8.24 use of cryptography |
| SOC 2 | CC6.1 encryption and keys, CC6.7 data in transit |

ISO and SOC 2 references come from published guides, not the licensed text. The others were checked against the official text in December 2026. The July 2027 date for the HIPAA proposal comes from legal summaries.
