# Monitoring Guide

Use the organization's own standard when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Which Systems Are Critical

Treat a system as critical if any of these is true: it holds sensitive data, moves money, controls who can sign in, faces the internet and leads to one of these, or protects the others, such as endpoint protection, email security, backup, and the log system itself. Ask the owner if you are not sure. A guest wireless network that is separate from everything else is normally not critical.

## Key Events

| Where | Events That Matter Most |
|---|---|
| Sign-in service | New administrator, MFA changed or removed, many failures then a success, sign-in from an unusual place |
| Cloud accounts | Administrator actions, public access switched on, new keys, logs switched off, reads of sensitive storage |
| Main business systems | Large exports, changed permissions, changed bank details, access outside a person's work |
| Servers and laptops | Endpoint protection alerts, new services, protection switched off |
| Email | New forwarding rules, sign-ins, reported phishing |
| Network edge and remote access | Remote sign-ins, changes to rules |
| Backup | Deleted backups, changed schedules |
| Log system | A source that goes silent, changed rules, deleted logs |

Each record should show what happened, when, where, from where, the result, and who.

## Default Targets

| Alert | A Person Opens It Within | At Which Hours |
|---|---|---|
| Critical, such as a new unknown administrator or signs of ransomware | 1 hour | All hours. A person on call is enough. |
| High | 4 hours | All hours for critical systems. Otherwise the next working morning. |
| Medium | 2 working days | Working hours |
| Low | Reviewed in a weekly summary | Working hours |

A silent source on a critical system should raise an alert within 24 hours. Test at least one serious attack path every quarter. Every High and Critical alert should be opened.

## How Long to Keep Logs

If nothing else applies, keep security logs for 12 months, with the last 3 months searchable. Three calendar months can be 92 days, so 90 days can fall short. Some attacks are found many months later. Check these as well.

| Source | What It Asks |
|---|---|
| PCI DSS v4.0.1 | 10.5.1: at least 12 months, with the latest 3 months ready for analysis. 10.4.1: daily review of key logs. 10.4.1.1: by automated means. 10.7: failures of key security controls are detected and dealt with quickly. |
| HIPAA Security Rule | 45 CFR 164.312(b): record and examine activity in systems with electronic health information. 164.308(a)(1)(ii)(D): review it regularly. 164.316(b)(2)(i): keep required documentation for 6 years. The rule does not say that raw logs are part of that, so ask counsel. Records of the reviews are the safer thing to keep for 6 years. |
| New York 23 NYCRR 500.6 | The regulator's text: 5 years for records that rebuild material financial transactions, and 3 years for security audit trails. Another published copy shows 5 years for both, so confirm. 500.14(b): Class A companies also need endpoint detection and central logging with alerts. |
| US federal agencies | OMB M-26-14 (May 22, 2026) replaced M-21-31. Logs must be searchable for at least 6 months and can be brought back for 12 months. Reach each maturity level by dates that run from CISA's reference architecture, reported as published on August 20, 2026. It does not bind private companies, except through a contract or when they run a system for an agency. |
| CIS Controls v8.1 | 8.10: at least 90 days. 8.11: review weekly or more often. 8.9: central collection. 8.4: matching clocks. 8.12: logs from service providers. Voluntary. |
| A dispute or an investigation | A legal hold comes before every period. Use `records-legal-hold-review`. |

## Rating an Issue

| Rating | Meaning |
|---|---|
| Critical | An alert or a log may show an attack in progress and nobody has looked. Or a critical system that faces the internet shows nothing at all, and there are signs of misuse on that system or on an account that can reach it. |
| High | A critical system would be attacked without anyone knowing. Or a false claim went to a customer, insurer, or regulator, or is about to. |
| Medium | Detection would be late or incomplete. Or logs are kept for less time than a rule or contract asks, with no sign that they are needed now. |
| Low | Little effect, or paperwork. |

Default ratings for common gaps:

- A serious alert that nobody opened within the target: High. Critical if it may show control by a stranger.
- Many alerts that nobody opened, with no serious one known among them: Medium. High if their severity is not known.
- A critical system that sends nothing, or went silent without anyone knowing: High.
- Nobody to act at night or at weekends: High if critical systems run then.
- A test of a serious attack with no alert, or with an alert that nobody acted on: High.
- Administrators can delete the only copy of the logs: High. If a protected second copy exists: Low.
- Retention shorter than a rule or contract asks: Medium. High if an investigation needs logs that will be deleted before it can save them.
- Clocks that differ by more than one minute: Medium.
- Passwords, card numbers, or health details in logs without need: High.
- Shared administrator accounts, so that a log shows no person: Medium. High on a critical system.
- A system that is not critical and sends nothing: Low.

## Rules and Frameworks

Checked in December 2026. If the review is more than six months later, confirm dates before you rely on them. Ask counsel which rules apply.

| Source | What It Covers |
|---|---|
| NIST SP 800-92 | The 2006 log management guide. Revision 1 has been a draft since October 2023. |
| NIST SP 800-53 Rev. 5 | AU-2 events, AU-3 content, AU-5 logging failures, AU-6 review, AU-8 time stamps, AU-9 protection, AU-11 retention, AU-12 generation, SI-4 monitoring, IR-5 incident tracking |
| NIST CSF 2.0 | PR.PS-04 logs, DE.CM-01 networks, DE.CM-03 people, DE.CM-06 service providers, DE.CM-09 computers and software, DE.AE-02 analysis, DE.AE-03 linking sources, DE.AE-06 telling the right people |
| Best Practices for Event Logging and Threat Detection (August 2024, Australia, CISA, and partners) | An approved policy, central access, protected storage, and a detection strategy. It says that default retention is often too short. |
| ISO/IEC 27001:2022 Annex A | A.8.15 logging, A.8.16 monitoring, A.8.17 clocks, A.5.25 assessing events |
| SOC 2 | CC7.2 monitoring, CC7.3 evaluating events |

ISO and SOC 2 references, and PCI DSS wording, come from published guides, not the licensed text. NIST references were checked against NIST's published catalogs. The date of CISA's reference architecture comes from a vendor's summary.
