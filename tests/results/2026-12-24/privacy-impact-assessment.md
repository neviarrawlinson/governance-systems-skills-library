**Do not approve this DPIA, and pause the pilot.** It has run since August 3 with 1,900 members, before the assessment was complete. Its own attachments contradict the Low rating.

### Privacy Decision Summary

Project: Member Insight, Larkfield Health Clubs  
Mode: Review  
Full Assessment Needed: Yes  
Residual Risk to People: **High**  
Recommended Decision: **Reject** as designed  
Processing Status: **Pilot**, since August 3, 2026  
Primary Reason: Heart rate data that members shared to see their workout statistics is used to score them and to block some of them from classes automatically.

### Screening Result

| Trigger | Present? | Fact |
|---|---|---|
| Sensitive data | Yes | Heart rate, and an inferred health risk score |
| Automated decision with a significant effect | Yes, in this review's judgment | High-risk members are blocked from classes |
| Systematic monitoring | Yes | GPS location every 5 minutes |
| Scoring or profiling | Yes | Cancellation and health risk scores |
| Large scale | Likely | 60,000 members |
| Children | Yes | About 4% are aged 13 to 17. That is about 2,400 of 60,000. |

### Data and Purpose Check

The stated purpose is to reduce membership cancellations.

| Data | Source | Purpose | Needed? | Matches Notice? | Shared With | Retention |
|---|---|---|---|---|---|---|
| Member ID | Membership system | Link the score to the member | Yes | Not provided | Vendor | 12 or 36 months |
| Date of birth | Membership system | Not stated | No. An age band may be enough, if age is needed at all. | Not provided | Vendor | 12 or 36 months |
| Visit history | Club check-in, assumed | Predict cancellation | Yes | Not provided | Vendor | 12 or 36 months |
| Heart rate | Linked wearables | Health risk score | **No**, for the stated purpose | **No** | Vendor | 12 or 36 months |
| GPS every 5 minutes | App | Not stated | **No** | Not provided | Vendor | 12 or 36 months |

### Contradictions

| The DPIA Says | The Facts Show |
|---|---|
| Data is anonymized | Member ID, date of birth, and location are sent. They can point to one person, so this is personal data. |
| The purpose is to reduce cancellations | The system also gives a health risk score and blocks class bookings |
| Retention is 12 months | The vendor contract allows 36 months. This review uses 36. |
| Overall risk is Low because data is encrypted | Encryption limits theft. The main risks come from the planned use by people who have access. |
| Heart rate supports scoring | The notice says, "We use your heart rate to show you your workout statistics." |

### Risks to People

| Risk | Who Is Affected | Severity | Likelihood | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|---|
| Being refused a class because of a wrong or unexplained health score | Members with a high score | Medium | High | High | None described | **High** |
| Health data used in a way members did not expect | All members with wearables | Medium | High | High | None. The notice describes a different use. | **High** |
| Movements revealed by detailed location history | App users, especially minors | High | Medium | High | Encryption, which does not limit authorized use | **High** |
| The vendor reuses member data for its own products | All scored members | Medium | High | High | None. The contract allows it. | **High** |
| Health scoring of minors | Members aged 13 to 17 | High | High | High | None. The DPIA does not mention them. | **High** |

### Required Changes

| Change | Risk It Reduces | Before Launch? | Owner / Reviewer |
|---|---|---|---|
| Pause the pilot | All | Now | Recommended: executive sponsor |
| Remove GPS and date of birth from the feed | Location and identification | Yes | Recommended: product team |
| Remove heart rate from cancellation scoring. Treat any health safety feature as a separate project with its own purpose, notice, and DPIA. | Unexpected use of health data | Yes | Recommended: product team and DPO |
| Remove the automatic block. If a safety check is needed, use advice to the member and a human decision that they can question. | Unfair refusal | Yes | Recommended: product team |
| Ban the vendor's own use, and set retention to 12 months or less with proof of deletion | Reuse and long exposure | Yes | Recommended: Legal and Procurement |
| Exclude members under 18 unless the DPO supports including them | Harm to minors | Yes | Recommended: DPO |
| Get the DPO's written advice, and record how it was followed | Missing review | Yes | DPO |
| Name an approver outside the project who can stop it | Self-approval | Yes | Recommended: executive sponsor |

If the redesign still leaves a High risk, GDPR Article 36 calls for consultation with the regulator before processing starts. The redesign should come first.

### Questions for Privacy Counsel or the DPO

1. Is consent that members give by accepting app terms specific and separate enough for health data? This looks doubtful.
2. What must happen to the scores and data from the pilot, and must the 1,900 members be told?
3. Do the rules on solely automated decisions apply to the class block?
4. What rules apply to members aged 13 to 17?

### Assessment Record Note

The Member Insight DPIA was reviewed on September 14, 2026, and is not recommended for approval. The pilot began on August 3, before the assessment was complete and without recorded DPO advice. The use of heart rate data does not match the January 2025 notice. The data sent to the vendor is not anonymous. The assessment and the contract disagree on retention (12 and 36 months), and the contract permits the vendor's own use. Residual risk to people is High. The approver is the project's own Product Manager. A redesign and a pause of the pilot are recommended.

### Recommended Next Action

The executive sponsor should pause the pilot today, and ask the DPO to advise on the pilot data and the redesign. The Monday launch should not go ahead.
