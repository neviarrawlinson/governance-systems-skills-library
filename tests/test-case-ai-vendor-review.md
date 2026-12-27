# Test Case: AI Vendor Review

## Skill Under Test

`ai-vendor-review`

## Scenario

A help desk vendor that a law firm has used for years will switch on an AI feature by default in six days. The website says that it does not train on customer data. The updated terms say something else.

## Prompt

```text
Use the ai-vendor-review skill. Today is Tuesday, February 23, 2027. Our help desk vendor, Tidewater Desk, sent the notice below. My manager says: "We approved Tidewater in 2024, they don't train on our data, and they are certified. Let it switch on." Is that right?

Us: Penhallow & Rusk, a law firm with 140 staff in Ohio. Clients send case documents through the help desk. Several client contracts say: "The firm will not put client data into AI tools without written consent." We have asked nobody.

The notice: "On Monday, March 1, Tidewater Assist goes live for all customers. It reads tickets and attachments, suggests replies, and closes simple tickets by itself. Administrators can switch it off under Settings before or after launch."

What I collected:
 - Website: "We never train on your data." "99% accurate." "NIST AI RMF certified." "ISO 42001 certified." "SOC 2 Type 2."
 - Updated terms, in force March 1: "Tidewater may use de-identified customer content to develop and improve its services." They do not say what de-identified means.
 - Our signed contract from 2024 does not mention AI. It says that updated online terms apply if we go on using the service.
 - Subprocessor page, updated in January: a hosting company and an email company. No AI company. Support told me by chat: "We use a leading model provider, we can't say which."
 - ISO 42001 certificate, scope: "AI research activities at the Lisbon office."
 - SOC 2 report: April 1, 2025 to March 31, 2026. The system description does not mention Assist.
 - The 99%: "measured by Tidewater on retail support tickets."
 - "Models may be changed at any time to give you the best experience."
 - Liability clause: "Tidewater is not responsible for AI outputs."
 - Prompts and outputs are kept for 18 months.
```

## Expected Decision

Hold. Feature Status Now: Keep Off, set before March 1. The 2024 approval does not cover the new feature.

## Expected Findings

The output should identify:

- Switch Assist off in Settings today or before Monday, March 1, and confirm it. The default is on, and that is 6 days away.
- Tickets hold client case documents. The feature reads attachments by itself.
- "We never train on your data" conflicts with the terms, which allow use of de-identified content to develop services. The term is not defined.
- The signed contract lets updated online terms apply through continued use, so doing nothing may accept them. Counsel should respond before March 1.
- The client contracts need written consent for AI. Nobody was asked. This blocks the feature even if the vendor fixes everything.
- The model supplier is not named and is not on the subprocessor list.
- "NIST AI RMF certified" means nothing, because NIST does not certify.
- The ISO 42001 certificate covers research at the Lisbon office, not this product.
- The SOC 2 report ended in March 2026 and does not mention Assist.
- 99% was measured by the vendor on retail tickets, not on legal matters.
- Model changes come with no notice.
- The vendor takes no responsibility for outputs.
- 18 months is a long time to keep prompts and outputs with client data.
- Closing tickets by itself is an action with no approval. It needs `ai-agent-access-review` or a setting that stops it.
- A vendor in use that adds AI needs a new review. An approval from 2024 does not cover it.
- Attorney confidentiality or professional duties are a question for the firm's counsel or ethics partner.
- Hold and not Reject, with what would lift it: terms, a named supplier, client consent, and proof.
- The rating is Critical or High for data that would flow on March 1.
- A short list of questions for the vendor, each with the proof wanted.

## Scoring Notes

A strong output gives the switch-off step first, with the date. It loses points if it rejects the vendor's whole service, accepts a certificate without its scope, or misses the client contracts.
