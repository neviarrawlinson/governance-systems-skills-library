**Processing has already started:** the pilot has run since August 3, 2026 with 1,900 members at two clubs, and members with a high health risk score may be blocked from classes today. Pause all scoring and all data transfers to the vendor now, because the high-risk data feeds the scoring. Have the DPO and a club manager outside the project, with qualified health or fitness advice, review every blocked booking.

### Privacy Decision Summary

Project: Member Insight, Larkfield Health Clubs (Ireland)  
Mode: Review  
Full Assessment Needed: Yes  
Residual Risk to People: High  
Recommended Decision: **Reject.** Do not approve this week or launch on Monday, September 21.  
Processing Status: Pilot  
Primary Reason: Members were told that heart rate is used to show them workout statistics. The project uses it to score their health and block them from classes, with no human review described. More paperwork would not fix this; the design has to change. A smaller version, using visit history only and no automatic blocks, could be assessed again.

The DPIA's "Low" rating is not supported. DPO advice, evidence for the safeguards, and an independent approver are also missing.

### Screening Result

One trigger from the first group is enough. At least three are present.

| Trigger | Present? | Fact |
|---|---|---|
| **One is enough** | | |
| Sensitive data, including inferred | Yes | Heart rate, health risk score, precise location |
| Automated decision with a significant effect | Yes | Automatic block from high-intensity classes |
| Sale, or sharing for targeted advertising | Cannot Determine | The vendor may use the data for its own products. What that covers is not stated. |
| Systematic monitoring | Yes | GPS every 5 minutes |
| Training a model to profile or decide about people | Cannot Determine | "Improve its own products" could include training |
| **Two or more are enough** | | |
| Large scale | Yes | 60,000 members at full launch |
| Scoring or profiling | Yes | The vendor scores each member |
| Combining datasets collected for different purposes | Yes | Visits, wearable data, and app location |
| Children or others with little power to refuse | Yes | About 4% are aged 13 to 17, roughly 2,400 members |
| New technology or new use | Yes | Heart rate moves from workout statistics to scoring |
| Processing that can prevent use of a service | Yes | Class booking is blocked |

### Data and Purpose Check

The stated purpose is "Reduce membership cancellations." Blocking classes does not serve that purpose and has no stated purpose of its own.

| Data | Source | Purpose | Needed? | Matches Notice? | Shared With | Retention |
|---|---|---|---|---|---|---|
| Member ID | Not provided; likely membership record | Link scores to a member | Yes, but use a project-only ID | Not shown | Vendor | 12 months (DPIA); 36 months (contract) |
| Date of birth | Not provided; likely membership record | Not stated | No. At most, an "18 or over" check inside Larkfield | Not shown | Vendor | Same conflict |
| Visit history | Not provided; likely club systems | Predict cancellation | Yes, for a limited period | Not shown | Vendor | Same conflict |
| Heart rate | Linked wearables | Appears to feed the health risk score | No, not for reducing cancellations | **No.** The notice says workout statistics | Vendor | Same conflict |
| GPS every 5 minutes | App | Not stated | No. Visit history already shows club use | Not shown | Vendor | Same conflict |
| Cancellation score | Created by vendor | Choose who gets a discount | Yes, if the redesign goes ahead | Not shown | Vendor and Larkfield | Not stated |
| Health risk score | Created by vendor | Block class bookings | No | **No,** if built from heart rate | Vendor and Larkfield | Not stated |
| Discount and block records | Created by the project | Apply offers and blocks | Offers: yes. Blocks: no | Not shown | Not stated | Not stated |

Only one sentence of the January 2025 notice was provided. "Not shown" means the rest must be checked.

### Contradictions and Governance Gaps

**Contradictions**

1. **Anonymity.** The DPIA says data is "anonymized before it goes to the vendor." The fields sent include member ID, date of birth, and GPS, any of which could point to a person. Treat it as personal data.
2. **Heart rate use.** The notice says "to show you your workout statistics." The project uses health scoring to block bookings.
3. **Purpose.** The DPIA says "reduce membership cancellations." The project also restricts classes based on health.
4. **Retention.** The DPIA says 12 months. The contract says 36 months. Use 36 until this is resolved.
5. **Vendor use.** The DPIA purpose covers Larkfield only. The contract lets the vendor use the data to improve its own products.
6. **Risk rating.** The DPIA says "Low" because the vendor encrypts the data. Encryption does not address misuse by the vendor, unfair scores, unexpected use, or blocked classes.

**Governance gaps**

- The pilot started before the DPIA was finished, and 37 days before the DPO was copied on September 9.
- The DPO has not replied. Being copied is not recorded advice.
- The approver is the project's own Product Manager, who is not independent.
- Consent was bundled into the app terms. Nothing shows that it was specific, separate, or free to refuse or withdraw.
- No safeguard for members aged 13 to 17 is described, including how their consent was handled.
- No explanation, human review, or correction is described for scores and blocks.
- No way to find, export, correct, or delete one member's data at the vendor is described, including backups and any model training data.
- No member views, or reason for not seeking them, are recorded.

### Risks to People

Where members aged 13 to 17 may be affected, the rating reflects the more serious case. No safeguard below has evidence that it operates today.

| Risk | Who Is Affected | Severity | Likelihood | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|---|
| A member is refused classes because of a health score that may be wrong, with no way to challenge it | Members with a high score, possibly including children | High | High: happens as designed | High | None described | **High** |
| Heart rate is used in a way members did not expect and may not be able to stop | Members with linked wearables | High | High: happens as designed | High | None. Consent through app terms is claimed, with no evidence of a real choice | **High** |
| Location trails reveal home, school, or routine, which could allow stalking or expose private facts | App users who share location | High | Medium: one misuse or leak | High | Anonymization is claimed but contradicted. Encryption is claimed and would not stop authorized misuse | **High** |
| The vendor reuses health and location data for its own products, and members lose control of it | All scored members | High | High: allowed by contract | High | None | **High** |
| Data kept for 36 months is exposed or reused later | All scored members | High | Medium: one failure | High | 12-month limit is claimed but contradicted by the contract | **High** |
| Members are treated differently on price because of a hidden score | Members not offered a discount | Low | High: happens as designed | Medium | None described | **Medium** |

Overall residual risk is **High**, the highest rating in the table.

Missing facts that affect these ratings: whether the pilot blocks are switched on, how many members were blocked, and whether any are under 18. The ratings use the worst case that the material supports.

### Required Changes

Owners are recommendations, not confirmed assignments.

| Change | Risk It Reduces | Before Launch? | Owner / Reviewer |
|---|---|---|---|
| Pause pilot scoring, blocks, and vendor transfers. Preserve records until counsel advises on them | All current harm | Now | Operations head / DPO |
| Remove automatic class blocks and the health risk score. If class safety is a real concern, assess it as a separate project with qualified advice and a human who can overrule | Wrongful refusal; unexpected health use | Yes | Product Manager / DPO |
| Stop sending heart rate, GPS, and date of birth. Replace member ID with a project-only ID | Location, health, and reuse risks | Yes | Engineering / DPO |
| Exclude members under 18 from scoring | Harm to children | Yes | Product Manager / DPO |
| Amend the contract: no vendor use for its own products, retention matched to the DPIA, and deletion that covers backups and training data | Vendor reuse; later exposure | Yes | Procurement / privacy counsel |
| Tell members clearly about cancellation scoring and discounts before it starts. If consent is relied on, make it separate, optional, and easy to withdraw | Unexpected use; loss of control | Yes | Privacy lead / privacy counsel |
| Give members an explanation, a way to correct or challenge a score, and working access and deletion, including at the vendor | Unfair treatment; loss of control | Yes | Member services / DPO |
| Test deletion and collect evidence of encryption and access limits | Later exposure | Yes | Security / DPO |
| Rewrite the DPIA for the new design, record the DPO's advice, and name an approver outside the project who can stop it | Risks missed or accepted without authority | Yes | Project sponsor / DPO |

**Expected residual risk after these changes:** Medium. This is a forecast and must be rated again once the changes operate. If it stays High after every reasonable safeguard, escalate it; GDPR Article 36 then calls for consultation with the regulator before processing.

**Information still missing:** DPO advice; full privacy notice and app terms; full vendor contract; vendor and storage countries; how both scores are calculated and tested; list of blocked pilot members and number under 18; proof of encryption; whether the vendor has already used pilot data for its products; who can see the scores.

### Questions for Privacy Counsel or the DPO

1. What must happen with the pilot data and scores already collected, including any the vendor has reused? Must members or the regulator be told?
2. Does consent given through the app terms meet the GDPR requirements for consent, and for health data in particular? If not, what basis could support a visit-history-only version?
3. Do the GDPR rules on solely automated decisions (Article 22) apply to the class blocks?
4. What applies to members aged 13 to 17, including parental consent, and must they be excluded?
5. Does the vendor's own use of the data make it a separate controller, and what must happen to that contract term?
6. What is the DPO's advice on the pause and the redesign?

### Assessment Record Note

> September 14, 2026. Member Insight DPIA reviewed. Recommended decision: Reject. Residual risk to people: High. Heart rate collected to show workout statistics is used in health scoring that automatically blocks class bookings, with no human review described. The data sent to the vendor is not anonymous on the facts provided. The DPIA (12 months) and contract (36 months) conflict on retention, and the contract allows the vendor's own use. Consent was taken through app terms. DPO advice is not recorded, and the approver is not independent. A pilot with 1,900 members has run since August 3, 2026, before the assessment was complete. Recommended: pause the pilot, review blocked bookings, obtain advice on data already collected, and submit a new DPIA for a design without heart rate, GPS, health scoring, or automatic blocks. Finishing the DPIA later does not repair the pilot period.

### Recommended Next Action

The project's executive sponsor should pause the pilot today and send this review to the DPO for written advice on the pilot data and the redesign.

*This review is not legal advice. Privacy counsel should confirm which rules apply.*
