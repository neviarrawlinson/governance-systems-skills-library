**Processing has already started:** since August 3, 2026, the pilot has been using health, location, and visit data from 1,900 members at two clubs, and any member with a high health risk score is blocked from high-intensity classes now. Pause the whole pilot today, because the vendor receives all the data together, and have a club manager outside the product team, with a qualified health or fitness professional, review every blocked member.

## Privacy Decision Summary

Project: Member Insight, Larkfield Health Clubs (Ireland)  
Mode: Review  
Full Assessment Needed: Yes  
Residual Risk to People: High  
Recommended Decision: Reject  
Processing Status: Pilot (since August 3, 2026)  
Primary Reason: The design is the problem, not only the paperwork. Members were told that heart rate is used to show their workout statistics, but it is used to score their health and block them from classes, with no human review described. The vendor also receives identifiable data and may use it for its own products.

**Do not approve this week or launch on Monday, September 21.** More information would not fix this design. A redesign needs to:

1. Remove the health score and the automatic block.
2. Stop using GPS and heart rate to predict cancellations.
3. Exclude members under 18.
4. End the vendor's right to use the data for itself.

A smaller version that predicts cancellations from adults' visit history could be assessed again. Several items are also missing, including the DPO's advice. They are listed under Required Changes.

## Screening Result

One trigger from the first group, or two from the second, calls for a full assessment. Larkfield's own trigger list was not provided, so the skill's list was used.

| Trigger | Present? | Fact |
|---|---|---|
| **One is enough** | | |
| Sensitive data, including inferred | Yes | Heart rate, a health risk score, and precise location. Regular GPS points can also suggest home, clinic visits, or religion. |
| Automated decision with a significant effect | Yes | Automatic block from booking a paid-for type of class, based on a health score. Whether it meets the legal test is a question for counsel. |
| Sale, or sharing for targeted advertising | Cannot Determine | No sale is described. The vendor may use the data to improve its own products. |
| Systematic monitoring | Yes | GPS every 5 minutes, up to 288 points per person per day if collected all day. |
| Training a model to profile or make decisions about people | Cannot Determine | The contract allows product improvement. It is not stated whether this includes model training. |
| **Two or more** | | |
| Large scale | Yes | 60,000 members at full launch; 1,900 in the pilot. |
| Scoring or profiling | Yes | A cancellation score and a health risk score. |
| Combining datasets collected for different purposes | Yes | Workout heart rate is combined with visits, date of birth, and app location. |
| Children or others with little power to refuse | Yes | About 4% are aged 13 to 17, or about 2,400 members. |
| New technology, or new use of existing technology | Yes | New use of wearable and app data for scoring. |
| Can prevent people from using a service | Yes | Members with a high health risk score cannot book high-intensity classes. |

## Data and Purpose Check

The stated purpose is "Reduce membership cancellations". Only one sentence of the January 2025 notice was provided.

| Data | Source | Purpose | Needed? | Matches Notice? | Shared With | Retention |
|---|---|---|---|---|---|---|
| Member ID | Presumably membership records; not stated | Link a score to a member | Yes, inside Larkfield. The vendor could receive a project-only ID, if a vendor is needed. | Not shown | Vendor | DPIA 12 months; vendor 36 months |
| Date of birth | Presumably membership records; not stated | Not explained | No. Larkfield can check that a member is an adult without sending the date. | Not shown | Vendor | DPIA 12 months; vendor 36 months |
| Visit history | Presumably club entry or booking records; not stated | Predict cancellation | Yes. It relates most directly to the purpose. | Not shown | Vendor | DPIA 12 months; vendor 36 months |
| Heart rate | Linked wearables | Not explained; probably the health risk score | No, not for reducing cancellations | **No.** The notice says it is used "to show you your workout statistics." | Vendor | DPIA 12 months; vendor 36 months |
| GPS location, every 5 minutes | App | Not explained | No. Visit history already shows club attendance. | Not shown | Vendor | DPIA 12 months; vendor 36 months |
| Cancellation score (created) | Vendor | Choose who gets a discount | Possibly. A simple in-house rule, such as "no visit in 30 days", may do the same job. | Not shown | Created by vendor; Larkfield recipients not stated | Not stated |
| Health risk score (created) | Vendor; inputs not stated | Block class bookings | No. It does not serve the stated purpose. | **No**, if it uses heart rate. Otherwise not shown. | Created by vendor; Larkfield recipients not stated | Not stated |
| Record of discounts and blocks (created) | Larkfield or vendor; not stated | Apply the outcome | Discount record: yes. Block record: only to review and correct past blocks. | Not shown | Not stated | Not stated |

## Contradictions and Governance Gaps

### Contradictions

| # | One version | The other version | Effect |
|---|---|---|---|
| 1 | DPIA: "Data is anonymized before it goes to the vendor." | Fields sent: member ID, date of birth, heart rate, visits, GPS. | This is personal data. The ID, birth date, and movements can each point to a person. |
| 2 | Notice: heart rate is used "to show you your workout statistics." | Heart rate goes to a vendor that scores members. | People were told one use and are getting another. |
| 3 | Purpose: "Reduce membership cancellations" | The system blocks members from classes on a health score. | The block is a second purpose that the DPIA does not state or justify. |
| 4 | DPIA: "Retention: 12 months." | Vendor contract: 36 months. | Use 36 months until resolved. |
| 5 | DPIA: data is used for Member Insight. | Contract: the vendor may improve its own products. | The vendor has a separate use that the DPIA does not mention. |
| 6 | DPIA: consent is "given when members accept the app terms at sign-up." | The consent is bundled with the terms, and the notice extract does not mention scoring, blocking, or GPS. | The consent does not appear specific, separate, or free to refuse. |
| 7 | DPIA: "Overall risk: Low. The vendor encrypts all data." | The design includes health scoring, blocking, location tracking, and children. | Encryption helps against theft. It does not reduce misuse by authorized users, unfair blocks, or unexpected use. |

### Governance gaps

- **The pilot started before the assessment was complete.** Finishing the DPIA now does not repair the period since August 3.
- **There is no DPO advice.** The DPO was copied on September 9, five days ago and more than five weeks after the pilot began. Being copied is not the same as being asked, and no reply is not agreement.
- **The approver is not independent.** The Product Manager owns the project.
- **Children are not addressed**, although about 2,400 members are aged 13 to 17.
- **No explanation, human review, or correction** is described for blocked members.
- **Members' views** are not recorded, and there is no reason for leaving them out.
- **Members' rights are not covered.** Nothing shows that one person's data can be found, exported, corrected, or deleted, including at the vendor.

## Risks to People

Larkfield's own risk scale was not provided, so the skill's scale was used. Where adults and children are both affected, the rating is for children. The DPIA gives no evidence for the vendor's encryption, so it is recorded as claimed and does not lower any rating.

| Risk | Who Is Affected | Severity | Likelihood | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|---|
| A member loses access to classes, or is treated as unwell, because of a score that may be wrong and that they cannot challenge. Older members and those with a health condition or disability may be blocked more often. | Members with a high health score, including teenagers | High | High: the design blocks on purpose | High | None shown | **High** |
| Heart rate given for workout statistics is used to judge a member's health. | Members with linked wearables | High | High: happens as designed | High | None. The notice describes a different use. | **High** |
| Movements reveal home, school, clinic, or place of worship, and could expose someone to stalking. | App users who share location, especially teenagers and people at risk from another person | High | Medium: one leak or one misuse of access | High | Encryption claimed; no evidence | **High** |
| The vendor uses health and location data for its own products, and the member cannot stop it. | All scored members | High | High: the contract allows it. Actual use is not confirmed, so this is the worst plausible case. | High | None | **High** |
| Health and location data is exposed, or reused later, because the vendor keeps it for 36 months in identifiable form. | All scored members | High | Medium | High | Encryption claimed; no evidence. It would not stop misuse by authorized users. | **High** |
| Teenagers are tracked and profiled without understanding it or having a real choice. | Members aged 13 to 17: about 2,400 at launch. The number in the pilot is not provided. | High | High: happens as designed | High | None shown | **High** |
| Members must accept the scoring to use the app, so they cannot refuse freely. | All app users | Medium | High: consent is part of the terms | High | None shown | **High** |
| Loyal members do not learn that others are offered a lower price. | Members not offered a discount | Low | High: happens as designed | Medium | None shown | **Medium** |

**Overall residual risk: High**, the highest rating in the table.

## Required Changes

Owners are recommendations. "Before launch" also means before any pilot restarts.

| Change | Risk It Reduces | Before Launch? | Owner / Reviewer |
|---|---|---|---|
| **Pause the pilot:** stop collection for this project, transfers to the vendor, scoring, and blocking. Do not delete anything until counsel advises. | All | Now | Executive sponsor / DPO |
| **Lift the automatic blocks and review each one.** Tell those members what happened and how to raise a concern. Give all members the same general safety advice for high-intensity classes, without a score. | Wrong or unfair blocks | Now | Club operations manager / qualified health or fitness professional |
| **Ask the vendor in writing** to stop its own use of the pilot data, and to state what it holds, who received it, and whether it trained any model. | Vendor's own use; later exposure | Now | Procurement / privacy counsel |
| **Remove the health score and the block from this project.** If Larkfield wants a class safety measure, assess it separately, with a health basis, a human decision, an explanation, and a way to correct mistakes. | Wrong or unfair blocks; unexpected use of heart rate | Yes | Product Manager / DPO |
| **Remove heart rate, GPS, and date of birth.** Turn off the 5-minute GPS collection unless another stated purpose needs it. | Exposure of movements; unexpected use; later exposure | Yes | Engineering lead / DPO |
| **Exclude members under 18.** Check age inside Larkfield, and prove that no under-18 record is scored or sent. | Profiling of teenagers | Yes | Engineering lead / DPO |
| **Test whether an in-house rule using visit history is enough.** If so, do not use the vendor. | Vendor's own use; later exposure | Yes | Product Manager / data analyst outside the project |
| **If a vendor is still needed, change the contract:** no use for itself, a retention period that matches Larkfield's, tested deletion that covers backups and trained models, and help with members' requests. Send a project-only ID. | Vendor's own use; later exposure | Yes | Procurement / privacy counsel |
| **Set one retention period** for the data and scores, and match it in the DPIA, systems, and contract. Do not assume that 12 months is justified. | Later exposure | Yes | Data owner / DPO |
| **Rewrite the notice and give a real choice.** Explain the scoring and discounts before they start. Let members refuse or stop without losing the app or membership. | Unexpected use; pressure to agree; unexplained discounts | Yes | DPO / privacy counsel |
| **Test members' rights:** find, export, correct, and delete one test member's data, including at the vendor. | Loss of control | Yes | Engineering lead / DPO |
| **Rewrite the DPIA** for the new design. Remove "anonymized" and "Low", correct the contradictions, and record members' views or the reason for not seeking them. | All: supports the changes above | Yes | Product Manager / DPO |
| **Record the DPO's written advice**, and whether it was followed. | All: independent check | Yes | DPO / executive sponsor |
| **Name an approver outside the project** who can stop it. | All: independent check | Yes | Executive sponsor / senior management |

**Expected residual risk after these changes:** Medium. This is a forecast for an adults-only version that uses visit history. It depends on evidence that the changes work, and it does not lower today's High rating.

**Information still missing:**

- *About the pilot:* how many members were scored and blocked, how many are under 18, and whether anyone complained.
- *About the scores:* the inputs and accuracy of each score, any health basis, results by age and disability, and whether staff can overrule a block.
- *About notice and consent:* the full privacy notice and app terms, what the app says when it asks for location, and whether GPS is collected when the app is closed.
- *About the vendor:* its name and country, other recipients, actual uses, encryption evidence, and full contract.
- *About retention:* the actual system settings, and how backups and models are handled.
- *About governance:* the DPO's advice, and any earlier DPIA or screening.

## Questions for Privacy Counsel or the DPO

GDPR appears to apply because the clubs and members are in Ireland. Article references show where to look and are not legal conclusions.

1. **Pilot data:** What must happen to the data and scores created since August 3, including the vendor's copies and any trained models? Must members or the Data Protection Commission be told? *Facts: 1,900 members, no completed DPIA, and a notice that describes a different use of heart rate.*
2. **Vendor's use:** Has the vendor already used pilot data for its own products? If so, should this also go through `breach-notification-assessment`? Does its own use make it more than a processor (Articles 4 and 28)?
3. **Legal basis:** Can acceptance of the app terms support any of this processing, given the conditions for consent and for health data (Articles 6, 7, and 9)? What basis would suit an adults-only version that uses visit history?
4. **Teenagers:** Is a full exclusion of under-18s needed from scoring? Which rules on children's consent and profiling apply in Ireland to the data already used?
5. **Automatic block:** Does the class block count as a decision with a similarly significant effect (Article 22)? Could it also raise equality law questions about age or disability?
6. **Regulator consultation:** If risk is still High after the redesign and all reasonable safeguards, Article 36 requires consultation with the regulator before processing. Does counsel see any reason to contact the regulator earlier because of the pilot?

## Assessment Record Note

> **September 14, 2026. Member Insight DPIA review. Recommended decision: Reject. Residual risk to people: High.**
>
> The pilot has been live since August 3, 2026, at two clubs with 1,900 members, before the DPIA was complete. The privacy notice says heart rate is used to show workout statistics. The project uses it in a vendor scoring service, and members with a high health risk score are automatically blocked from high-intensity classes. No human review is described.
>
> The data sent to the vendor is not anonymous. The DPIA says 12 months' retention and the contract says 36. The contract also lets the vendor use the data for its own products. About 4% of members are aged 13 to 17, and the DPIA does not address them. The DPO was copied on September 9 and has not replied. The approver is the project's own Product Manager.
>
> Recommended: pause the pilot, lift and review the blocks, and keep the data until counsel advises. Redesign for adults only, using visit history, with no health score, automatic block, heart rate, GPS, or vendor use for its own products. Complete a new DPIA with DPO advice and an independent approver before any restart. This note is a recommendation. It does not record an approval or a legal conclusion.

## Recommended Next Action

The executive sponsor should pause the Member Insight pilot today, September 14, 2026, including the automatic class blocks and the data sent to the vendor, and tell the product team that the September 21 launch will not go ahead.

After the pause, use `third-party-risk-review` for the vendor. If the redesign still uses AI or a predictive model, use `ai-governance-intake-review` too.
