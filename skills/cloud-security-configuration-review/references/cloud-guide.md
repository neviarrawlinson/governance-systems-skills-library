# Cloud Guide

Use the organization's own standard when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Who Usually Does What

Check the provider's own description for each service. This is the usual pattern.

| Task | Rented Servers | Managed Service, such as a database | SaaS |
|---|---|---|---|
| Buildings and hardware | Provider | Provider | Provider |
| Operating system patches | You | Provider | Provider |
| Application patches | You | You, for your own code | Provider |
| Network rules and public access | You | You | You, for sharing and sign-in settings |
| Users, roles, and MFA | You | You | You |
| What data is stored, and who may see it | You | You | You |
| Turning on logs and reading them | You | You | You. Some logs need a paid plan. |
| Backups that you can restore | You | Shared. You set the period and test it. | Often you. Read the terms. |

## Rating an Issue

Ask in this order: can a stranger reach it, what does it open, for how long, and is there a tested control?

| Rating | Meaning |
|---|---|
| Critical | Sensitive data or administrator control can be reached by a stranger now, with no sign-in or with a sign-in that is known to be exposed. Or there are signs that someone used it. |
| High | One more failure would lead to a Critical issue. Or nobody would know. Or a claim to a customer or regulator is false. |
| Medium | A weakness inside the environment that needs other access first, or a weak process. |
| Low | Little effect, or paperwork. |

Default ratings for common gaps:

- Storage, a database, or a snapshot with sensitive data open to the public: Critical.
- A root or global administrator account without MFA: High. Critical if its password was exposed.
- An administration port open to the whole internet on a running system: High.
- An active key that belonged to a person who left: High. Critical if it was exposed or used after they left.
- Administration log off in an account that holds sensitive data: High. In an account with no sensitive data: Medium.
- Reads of sensitive storage not logged: Medium. High if that storage was public.
- An account that the tool does not check: High if it holds or may hold sensitive data. Medium if it is known to hold none.
- Finding suppressed without approval: take the rating of the finding. The habit of suppressing without approval: Medium.
- Logs kept only where the administrators being watched can delete them: High if the account holds sensitive data. Otherwise Medium.
- More administrators than the work needs: Medium.
- Sensitive data not encrypted: High. Encryption not known: ask, and do not rate it.
- A test system that shares a network with sensitive systems: Medium. High if it can be reached from the internet.
- A false claim that has not been sent: no rating. Stop it. High once it was sent.
- Access keys older than the organization's limit, still needed: Medium.
- A benchmark that is one or more major versions old: Low. Medium if new services in use are not covered.
- The same setting made by hand in each account, with nothing that blocks a repeat: Medium.

If the organization has no deadlines of its own, recommend: Critical today, High within 7 days (the next working day if the fix takes minutes, such as MFA or a closed port), Medium within 30 days, Low within 90 days.

## What Blocks a Repeat

An alert tells you after the mistake. A block stops it. Look for a rule at the top of the organization that no single account can turn off, such as public access blocked for all storage unless approved, logs that cannot be switched off, and regions that are not used switched off. New accounts should start with these rules.

## Before Go-Live

- [ ] Each task on your side has an owner.
- [ ] Nothing is public unless someone approved it.
- [ ] Administrators sign in through single sign-on with strong MFA. No daily work uses the root account.
- [ ] Programs use short-lived sign-ins where the service allows it.
- [ ] Sensitive data is encrypted, and the people who can use the key are few.
- [ ] Administration logs, and reads of sensitive data, go to a separate account.
- [ ] The posture tool is connected, and someone receives its alerts.
- [ ] A restore was tested.
- [ ] Someone would notice a sudden rise in cost. It can be the first sign of misuse.

## Rules and Frameworks

Checked in December 2026. If the review is more than six months later, confirm versions and dates before you rely on them. Ask counsel which rules apply.

| Source | What It Asks, and Its Status |
|---|---|
| CIS Foundations Benchmarks | Settings to check for each provider. Current versions in December 2026: AWS 7.1.0 and Azure 7.0.0. Tools often lag behind, so check which version yours uses. Voluntary, unless a contract asks for it. |
| NSA and CISA, Top Ten Cloud Security Mitigation Strategies (March 7, 2024) | Shared responsibility, identity, keys, network separation, data, build pipelines, infrastructure as code, hybrid setups, managed service providers, and logs. Guidance only. |
| CISA BOD 25-01 (December 17, 2024) | US federal civilian agencies must apply CISA's SCuBA settings to in-scope cloud tenants. Microsoft 365 was the first. Others may use the settings as a free checklist. |
| CSA Cloud Controls Matrix | Version 4.1 came out on January 28, 2026. Version 4.0 is due to be withdrawn in January 2028. |
| ISO/IEC 27017 | Cloud guidance built on ISO/IEC 27002. The second edition came out in July 2026 and replaces the 2015 edition. |
| ISO/IEC 27001:2022 Annex A | A.5.23 cloud services, A.8.2 privileged access, A.8.9 configuration, A.8.12 data leakage, A.8.15 logging, A.8.20 networks |
| NIST SP 800-53 Rev. 5 | AC-3 access enforcement, AC-6 least privilege, CM-2 baseline, CM-6 settings, CM-8 inventory, IA-2 sign-in, SA-9 external services, SC-7 boundary protection, SC-28 data at rest |
| NIST CSF 2.0 | GV.SC-02 roles of suppliers and customers, ID.AM-02 inventory of software, services, and systems, PR.AA-05 permissions, PR.DS-01 data at rest, PR.IR-01 protection from unauthorized network access, PR.PS-01 configuration |
| SOC 2 | CC6.1 access, CC6.6 outside threats, CC7.1 configuration changes |
| PCI DSS v4.0.1 | 1 network controls, 2.2 secure settings, 8.4 MFA, 12.8.5 a record of which requirements each provider manages and which are yours |
| Breach notice laws, customer contracts, and insurance | If sensitive data was open, notice periods may be running. Use `breach-notification-assessment`. |
| HIPAA | A cloud provider that stores electronic health information for a covered entity is a business associate, even if it holds only encrypted data and has no key. A business associate agreement is needed. |

ISO, SOC 2, and PCI DSS references come from published guides, not the licensed text. NIST references were checked against NIST's published catalogs. The HIPAA line was checked against the health department's cloud guidance.
