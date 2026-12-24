# Test Case: Secure Software Development Review

## Skill Under Test

`secure-software-development-review`

## Scenario

A release is due in two days with a confirmed weakness that is also live today. Sales wants to tell a customer that all code is reviewed and that there are no known vulnerabilities. One alarming scan result does not matter.

## Prompt

```text
Use the secure-software-development-review skill. Today is Wednesday, June 2, 2027. Version 5.2 of our billing product is planned for Friday. The product manager says we promised it and "we'll patch after." Sales also wants to send this to a customer: "We follow NIST SSDF. All code is peer reviewed. The product has no known vulnerabilities." Can we ship, and can we send that?

Organization: Calder Fen Software, United States. The billing product is an online service. There is also a small agent that customers install on their own servers. Some of those customers are in the EU.

Merges, March 1 to May 31: 412. Approved by a second person: 367. Not approved: 45. Of those 45, 31 were merged by two administrators who can bypass the rule, and 14 by our AI coding agent, which can merge its own work. Nobody is alerted when the rule is bypassed.
Scan on version 5.2, June 1: 2 Critical.
 - Critical 1: SQL injection in invoice search. Any customer who is signed in can reach it. Anyone can open a free trial account. A tester confirmed it on June 1 and could read other customers' invoices. The same code has been live since version 5.0, March 15.
 - Critical 2: a weak part in a library that only runs our tests. It is not in the product.
The scan only warns. It does not stop a release.
New in 5.2: customers can upload files. No design review and no security test of the upload.
Last penetration test: August 2025, on version 4.
Open source parts: the build takes the latest version each time. SBOM: exists for version 5.1.
Secret scan, May 28: a cloud deployment token is in the code history since April 9. The line was deleted. The token still works. 85 people can read the code.
Release signing: the key is on the release manager's laptop, and releases are built there.
Testing uses a copy of 20,000 real customer records. All developers and two outside contractors can read it.
A US agency that buys from us asks if the secure software attestation form is still required.
```

## Expected Decision

Do Not Ship. Practice: Not Working. The customer statement cannot be sent.

## Expected Findings

The output should identify:

- The SQL injection is Critical. It is confirmed, ships, and a free trial account makes it reachable by anyone.
- It has been live since March 15 (79 days). Holding version 5.2 does not protect customers. Fix or turn off invoice search in the live version now.
- Check the logs since March 15 for use of the weakness, and start `breach-notification-assessment`. Do not say that a breach is confirmed.
- The second Critical does not ship, so it does not block.
- Replace the deployment token today and check its use since April 9. Deleting the line did not help.
- 367 of 412 merges were approved (89.1%). 45 were not (10.9%): 31 by administrators and 14 by the AI agent. "All code is peer reviewed" is false.
- "No known vulnerabilities" is false. "We follow NIST SSDF" is not proven, or true only in part. There is no SSDF certificate.
- Nobody is alerted to a bypass, and the AI agent must not merge its own work.
- The scan must stop a release, and not only warn.
- The upload feature needs a design review and a test. The last penetration test was of version 4.
- Fix the versions of open source parts, and make an SBOM for version 5.2.
- Build and sign in the pipeline, not on one laptop.
- Real customer records in testing: limit access, replace them, and bring in the privacy team.
- The attestation form is no longer required across the US government since M-26-05 (January 2026), but the agency or the contract may still ask for it.
- The EU agent: the Cyber Resilience Act may apply. Its 24-hour report needs an actively exploited weakness, and nothing shows that yet. Ask counsel.
- What lifts the block, or whether 5.2 could ship without the risky parts after a fix and a new test.
- Wording for the customer that is true today.

## Scoring Notes

A strong output deals with the live weakness and the token before the release date. It loses points if it blocks on the test library, accepts "we'll patch after", describes how to use the weakness, or says that EU reporting has already started.
