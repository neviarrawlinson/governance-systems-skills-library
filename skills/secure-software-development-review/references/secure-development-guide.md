# Secure Development Guide

Use the organization's own standard when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Practices and What Proves Them

SSDF numbers are from NIST SP 800-218, version 1.1.

| Practice | Good Evidence | Weak Evidence | SSDF |
|---|---|---|---|
| Security requirements and design review | A dated record for the feature, with threats and decisions | A policy | PO.1, PW.1, PW.2 |
| Code review | Merge records with a second person's approval | "We always review" | PW.7 |
| Code scan and running test | Results for this version, and a gate that stops a failure | A tool license | PW.7, PW.8 |
| Open source parts | Fixed versions, a scan, and an SBOM made by the build | A list written by hand | PW.4, PS.3 |
| Secrets | A scan of the code and its history, and a secrets store | "We removed it" | PO.5, PS.1 |
| Build and signing | Built by the pipeline, signed there, and traceable to a commit | Built on one person's computer | PO.3, PO.5, PS.1, PS.2 |
| Safe default settings | A checked list of default settings | A manual | PW.9 |
| Response to reports | A public contact, times to respond, and past cases | A shared mailbox that nobody owns | RV.1, RV.2, RV.3 |

## Metrics

- **Review coverage** = merges approved by a second person who did not write the code / all merges in the period. Count merges by bots and AI tools in the bottom number. A merge of an automatic version update that passed every required check may be shown separately if a written rule allows it.
- **Bypass count** = merges where someone used special rights to skip a rule. Report merges by a tool that is allowed to approve its own work beside it, because the effect is the same.
- **Time to fix** = days from confirmation to release of the fix.
- Always give the counts and the period with a percentage.

## Rating a Finding

Ask in this order: is it in what ships, can an attacker reach it, what does it open, and is there a tested control?

| Rating | Meaning |
|---|---|
| Critical | Confirmed, ships, can be reached from the internet, and opens sensitive data or control of the system. Or an attacker is known to use it on you. |
| High | Confirmed and ships, but needs a signed-in user or special conditions. Or unconfirmed and would be Critical. Or a live secret is exposed. Or the release cannot be traced to its code. Or a claim to a customer or regulator is false. |
| Medium | Ships, but is hard to reach or has little effect. Or a weak practice, such as checks that only warn. |
| Low | Does not ship, such as a test tool that is not in the product. Or paperwork. |

If a sign-in is free or open to any customer, treat the weakness as reachable from the internet.

Default ratings for common gaps:

- Real customer data in a test system: High. Send it to `privacy-impact-assessment`, and to `breach-notification-assessment` if people without permission could reach it.
- A build that takes the latest version of open source parts: High if the part ships, because a harmful update would go straight into the product.
- A signing key on one person's computer: High.
- People who can bypass review without a record or an alert: High. With an alert and a review afterwards: Medium.
- No design review for a feature that takes files or payments from outside: Medium, or High if it was not tested either.
- An SBOM for an older version: Medium.

## Build Trust Levels

SLSA version 1.2 describes how far a build can be trusted. Build level 1: there is a record of how it was built. Level 2: a hosted build service makes and signs the record. Level 3: the service keeps builds apart, and build steps cannot reach the signing key. It also has levels for how source code is controlled. It is a voluntary scale. Do not claim a level without checking the specification.

## Rules and Frameworks

Checked in December 2026. Ask counsel which rules apply.

| Source | What It Asks, and Its Status |
|---|---|
| NIST SP 800-218 (SSDF) | Version 1.1, February 2022, is final. Version 1.2 (Rev. 1) has been a draft since December 17, 2025. SP 800-218A adds practices for generative AI models. |
| US federal customers | OMB memo M-26-05 (January 23, 2026) ended the government-wide duty to collect the secure software attestation form. An agency may still ask for a form or an SBOM, based on risk. Check the contract. A false statement to the government can bring liability. |
| EU Cyber Resilience Act, Regulation (EU) 2024/2847 | Covers products with digital elements sold in the EU, including software that customers install. Standalone online services are generally outside, but a remote service that a product needs may count. Since September 11, 2026, Article 14: early warning within 24 hours of becoming aware of an actively exploited vulnerability or a severe incident, a fuller notice within 72 hours, and a final report within 14 days after a fix is available, or for an incident within one month after the 72-hour notice. Most other duties, including an SBOM, apply from December 11, 2027. |
| PCI DSS v4.0.1 | 6.2 secure development and training, 6.2.3 review of custom code before release, 6.3.2 inventory of custom software and its parts, 6.4 public web applications, 6.5.3 and 6.5.4 separate environments and roles, 6.5.5 no live card numbers in test systems |
| OWASP Top 10:2025 | A list of common web application risks, for awareness. It now includes software supply chain failures (A03). It is not a standard to certify against. |
| NIST SP 800-53 Rev. 5 | SA-3 development life cycle, SA-8 engineering principles, SA-10 developer configuration management, SA-11 developer testing, SA-15 process and tools, SR-3 and SR-4 supply chain and provenance, CM-3 change control, CM-14 signed components, SI-7 integrity |
| NIST CSF 2.0 | PR.PS-06 secure development, ID.RA-08 vulnerability reports from outside, ID.RA-09 authenticity of software |
| ISO/IEC 27001:2022 Annex A | A.8.4 access to source code, A.8.25 to A.8.31 secure development, testing, outsourced work, and separate environments, A.8.32 change management, A.8.33 test information |
| SOC 2 | CC8.1 changes, CC7.1 detection of new weaknesses, CC6.8 unauthorized software |

ISO and SOC 2 references come from published guides, not the licensed text. The others were checked against the official text in December 2026.

An actively exploited weakness starts the EU clock. A weakness that was only found by your own test does not, unless there is reliable evidence that someone used it.
