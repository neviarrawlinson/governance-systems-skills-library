# AI Classification Guide

Use the organization's own method when provided. Otherwise use these. The tiers are defaults from this library, not legal classes.

## What to Count

Count a system when it uses a learned model or a language model to predict, recommend, decide, create content, or act. Include features inside other products, models built by staff in spreadsheets or notebooks, and agents. Leave out fixed rules and plain formulas, but record them if they decide about people, because some state laws cover them too.

One product with three uses is one system and three uses. A meeting tool that writes notes and also scores staff has two tiers.

## Tiers

| Tier | Use | What Comes Next |
|---|---|---|
| Stop | May be prohibited where it is used. Examples are reading emotions of workers or students, sorting people by race or belief from their face or voice, or social scoring. | Pause today. Counsel decides. |
| High | Affects who gets a job, pay, credit, housing, care, insurance, schooling, benefits, or an essential service. Or affects safety. Or acts alone in a way that is hard to undo. | `ai-risk-assessment` before it starts, or soon if it is already in use |
| Moderate | Talks with the public, creates content that is published, handles sensitive data, or shapes business decisions with a real check by a person | `ai-governance-intake-review`, with a named owner |
| Low | Helps one person with drafts, search, or code that someone checks, with no sensitive data | A rule for use, and a record |

If two tiers fit, use the higher one. If nothing is known about the use, use High until it is. If the kind of tool is known, such as a slide tool, use the usual tier for that kind, and list the use as a question. A tool that listens to calls or meetings is Moderate until its use is known. Sensitive data here means health records, bank or card details of people, identity numbers, private messages, and data about applicants, patients, or children. An ordinary supplier invoice is not sensitive. A human check lowers a tier only if the person has the time and the authority to disagree.

## Fields for Each Record

Name and use. Owner. Status and start date. Vendor, model, and version. Our role. People affected and where they are. Data that goes in. What it can do alone. Tier, with the reason and the person who set it. Legal flags. Reviews done. Next check. Default checks: High every 6 months, Moderate each year, Low every 2 years. Any new use, new country, or new model makes a record due at once.

## Where Missing AI Hides

| Source | Finds |
|---|---|
| Sign-in records and app consents | Tools that staff joined with a work account |
| Expense cards | Personal subscriptions |
| Purchase and vendor lists | Bought tools, and vendors that added AI |
| Vendor release notes and admin settings | Features that were switched on by default |
| Code, cloud bills, and model access keys | AI that staff built |
| Network and browser records | Tools used with a private account. Check privacy rules first. |
| One question to each team | "What do you use to write, sort, score, or decide?" |

## EU AI Act, Regulation (EU) 2024/1689

As amended by Regulation (EU) 2026/1744. Both were read in the Official Journal in December 2026.

It can reach organizations outside the EU that place a system on the EU market or whose output is used in the EU.

| Class | Rule | Applies From |
|---|---|---|
| Prohibited practices, Article 5 | Includes manipulation that causes harm, social scoring, scraping faces to build a database, sorting people by race, belief, or sexual orientation from biometric data, and **inferring emotions at work or in education**, except for medical or safety reasons | February 2, 2025. Bans on making intimate images without consent and child abuse material: December 2, 2026 |
| High-risk, Annex III (Article 6(2)) | Biometrics, critical infrastructure, education, employment, essential services (public benefits, credit scoring, life and health insurance, emergency calls), law enforcement, migration, and justice | December 2, 2027 |
| High-risk, products (Article 6(1), Annex I) | Safety components of regulated products | August 2, 2028 |
| Transparency, Article 50 | Tell people that they talk to AI, unless it is obvious. Mark generated content. Tell people when emotion recognition or biometric sorting is used. Label deep fakes, and some published text. | August 2, 2026. Marking by providers of systems already on the market: December 2, 2026 |
| AI literacy, Article 4 | Providers and deployers take measures to support the AI literacy of staff. The 2026 change says that no set level must be guaranteed. | February 2, 2025, new wording July 27, 2026 |

Points that are often missed:

- **"It only prepares the decision."** Article 6(3) lets a provider conclude that an Annex III system is not high-risk when it does a narrow procedural task, improves finished human work, finds patterns in past decisions, or does a preparatory task. **A system that profiles people is always high-risk.** Profiling means automated use of personal data to evaluate a person, such as ranking applicants.
- A provider that uses Article 6(3) must write down the assessment first, and register the system (Articles 6(4) and 49(2)). The 2026 change kept the registration, with fewer fields.
- **Emotion recognition** is high-risk outside work and education, and prohibited inside them. The Commission's guidelines treat recruitment as part of the workplace.
- **Role can change.** Under Article 25, a user becomes the provider if it puts its own name on a high-risk system, changes it substantially, or changes the purpose of a system so that it becomes high-risk.
- Systems already in use before the high-risk date are covered only after a significant change in design. Systems meant for public authorities must comply by August 2, 2030.
- Public bodies that use an Annex III system must register that use (Article 49(3)).
- The Commission's guidelines on high-risk classification were still a draft in December 2026. Do not cite them as final.

Data protection law, such as the GDPR, applies next to the AI Act. Send voice, applicant, and staff data to `privacy-impact-assessment`.

## United States

No federal law overrides state AI laws as of December 2026. An executive order of December 11, 2025 (EO 14365) tells agencies to challenge some of them. It does not cancel them.

| Place | What It Covers | Date |
|---|---|---|
| Colorado, SB 26-189 | Technology that processes personal data and materially influences decisions on education, employment, housing, finance, insurance, health care, or essential government services. Notice, an explanation within 30 days of an adverse decision, correction, human review where commercially reasonable, and records for three years. | Decisions from January 1, 2027. The attorney general has said that enforcement waits until April 14, 2027. |
| Connecticut, SB 5 (Public Act 26-15) | Tools that play a real part in employment decisions. Notice, reasons for an adverse decision, and correction. | Employment tools deployed from October 1, 2027. Most other parts from October 1, 2026. |
| Illinois, HB 3773 | Employers may not use AI that discriminates, and must give notice when AI is used in employment decisions | January 1, 2026 |
| New York City, Local Law 144 | Automated tools for hiring and promotion. A yearly independent bias audit, and notice. | In force since 2023 |
| California, civil rights rules | Automated systems in employment. Records kept for at least four years. Testing for bias counts in a defense. | October 1, 2025 |
| California, CCPA rules | Automated technology for significant decisions about consumers, applicants, and staff, where the CCPA applies | See `privacy-impact-assessment` |
| Texas, HB 149 (TRAIGA) | Bans some uses that are intended to harm or discriminate. Duties to tell people fall mainly on government and health care. | January 1, 2026 |
| Utah, SB 149 and later changes | Tell people that they talk to generative AI, on request or, in some licensed work, at the start | May 1, 2024 |

California SB 53 and New York's RAISE Act (January 1, 2027) cover developers of the largest models. California's AI Transparency Act covers makers of generative tools with more than one million monthly users. Most organizations only use such systems. Record the fact and move on.

The state lines come from law firm and tracker summaries, read in December 2026. Confirm them before use.

## Frameworks

| Source | Reference |
|---|---|
| ISO/IEC 42001:2023 | A.4 resources for AI systems, A.5 impact assessment, A.6.2 life cycle, A.9 use of AI systems. From published guides, not the licensed text. |
| NIST AI RMF 1.0 | GOVERN 1.6: mechanisms to inventory AI systems. MAP 1 to 3: context, category, and use. A draft 2.0 was released on December 9, 2026, and is not final. |
| NIST SP 800-53 Rev. 5 | CM-8 system component inventory, PM-5 system inventory, CM-10 software usage restrictions, CM-11 user-installed software, SA-9 external system services |
| NIST CSF 2.0 | ID.AM-02 software, services, and systems, ID.AM-04 supplier services, ID.AM-07 data, GV.OC-03 legal requirements |

Checked in December 2026. This area changes often. If the review is more than three months later, confirm the dates first.
