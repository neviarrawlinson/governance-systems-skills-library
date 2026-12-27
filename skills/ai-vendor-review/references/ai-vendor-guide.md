# AI Vendor Guide

Use the organization's own method when provided. Otherwise use these. They are defaults from this library, not legal requirements.

## Rating a Gap

| Rating | Meaning |
|---|---|
| Critical | Sensitive or customer data is already going to a model with no contract that protects it, or will within 7 days |
| High | Data could be used, seen, or lost in a way that you cannot undo, or a serious decision would rest on a claim with no proof |
| Medium | A gap that slows you down or adds cost, with another control in place |
| Low | Wording or paper |

Default ratings:

- Your content may train or improve models, and you cannot opt out or have not: High. Critical if sensitive data is going in now or within 7 days.
- The contract is silent on training: High.
- "De-identified" data may be used, with no definition or no ban on turning it back: High for sensitive data, Medium for other data.
- The model's supplier is not named or not on the subprocessor list: High.
- The feature is not in the scope of the SOC 2 report or certificate that the vendor points to: High when sensitive data is involved. Otherwise Medium.
- The accuracy figure is not from your kind of data: High when the output affects people. Otherwise Medium.
- The model can change with no notice: High when the output affects people or acts alone. Otherwise Medium.
- No administrator switch for the whole organization: High.
- No logs of use: Medium. High when it handles sensitive data.
- Prompts kept longer than 30 days with no reason: Medium. High when they hold sensitive data.
- Outputs left out of the vendor's promise to pay for claims: Medium. High when you publish or resell the outputs.
- No promise on AI incident notice: Medium. High when the vendor holds personal data.
- Your own customer contracts forbid it or need consent: High until solved.

## What Common Claims Prove

| Claim | What It Shows |
|---|---|
| "We don't train on your data" | Ask whether it is in the contract, whether it binds the model's supplier, and whether it covers feedback, outputs, and de-identified data |
| "Zero data retention" | Often applies only to one interface, or needs a request. Files, logs, and abuse checks can be separate. |
| "SOC 2 Type 2" | The controls of the systems in scope, for a period. It says nothing on accuracy, fairness, or training. |
| "ISO/IEC 42001 certified" | An AI management system, for the scope on the certificate. It is not a product test. Ask for the scope and the certifier. |
| "NIST AI RMF certified" | Nothing. NIST does not certify against it. "Aligned with" is a self-description. |
| "EU AI Act compliant" | Ask for which role and class, and which document. High-risk duties start on December 2, 2027 at the earliest. |
| "99% accurate" | One test, on one set of data. See `ai-testing-monitoring-review`. |
| "Human in the loop" | Ask who, with how much time, and what they see |
| "Private" or "secure" model | Ask where it runs, who can reach it, and whether customers share it |

## Terms to Ask For

- No training or improving of any model with inputs, outputs, files, or feedback, by the vendor or its suppliers. This includes de-identified data unless you agree in writing.
- A list of model suppliers, with 30 days' notice of a new one and a right to object.
- Notice before a change of model or version, with time to test. 30 days is this library's default.
- Keeping prompts and outputs no longer than needed, deletion on request, and proof.
- New AI features stay off until you switch them on.
- Notice of an AI incident that touches you, with facts, within 72 hours or sooner.
- A promise to pay for claims that the output copies protected work, with exclusions that you can live with.
- Test results on request, and a right to run your own tests.

Send the wording to `vendor-contract-security-review` and counsel.

## Rules That May Matter

Checked in December 2026. This area changes often.

| Rule | Why It Matters Here |
|---|---|
| EU AI Act, Article 53 | Since August 2, 2025, suppliers of general-purpose models must give technical information to those who build on them, have a copyright policy, and publish a summary of training content. Ask your vendor whether it received it. Some open models are partly exempt. |
| EU AI Act, Article 25 | The maker of a high-risk system and its suppliers must agree in writing on the information and access needed. You become the provider if you put your name on a high-risk system or change its purpose. |
| EU AI Act, Article 26 | From December 2, 2027, users of high-risk systems need the vendor's instructions, logs, and incident contact |
| Colorado SB 26-189 | From January 1, 2027, developers of covered technology must give users documents on intended use, limits, and human review |
| Banking, SR 26-2 and OCC Bulletin 2026-13 (April 17, 2026) | Replaced SR 11-7. A footnote says that generative and agentic AI are not in its scope, and that a bank's wider risk management should guide their use. Third-party risk guidance still applies. |
| Privacy law, HIPAA, and customer contracts | A model supplier that receives personal or health data may need its own agreement. Removing identities can itself need permission. |

## Frameworks

| Source | Reference |
|---|---|
| ISO/IEC 42001:2023 | A.10 suppliers and customers, A.7 data, A.8 information for users. From published guides, not the licensed text. |
| NIST AI RMF 1.0 | GOVERN 6 third-party software and data, MAP 4 third-party risks, MANAGE 3 third-party monitoring. A draft 2.0 of December 9, 2026 is not final. |
| NIST SP 800-53 Rev. 5 | SA-4 acquisition process, SA-9 external system services, SR-5 acquisition strategies, SR-6 supplier assessments, SR-8 notification agreements, CM-3 change control |
| NIST CSF 2.0 | GV.SC-05 supplier requirements, GV.SC-06 due diligence, GV.SC-07 supplier risks, GV.SC-10 end of the agreement, ID.RA-10 critical suppliers |
| OWASP Top 10 for LLM Applications, 2026 | LLM02 Sensitive Information Disclosure, LLM04 Supply Chain, LLM05 Data and Model Poisoning |

The EU text was read in the Official Journal. The SR 26-2 footnote was read through a tool that summarizes the published letter. The Colorado line and the OWASP names come from published summaries.
