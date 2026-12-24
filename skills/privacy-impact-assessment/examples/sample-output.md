# Sample Output: Privacy Impact Assessment

### Privacy Decision Summary

Project: Appointment text reminders, Oakhollow Dental  
Mode: Assess  
Full Assessment Needed: Yes  
Residual Risk to People: Medium  
Recommended Decision: Hold  
Processing Status: Not Started  
Primary Reason: The privacy officer has not been consulted. The treatment type must also be removed, because a reminder does not need it and anyone who sees the phone could read it.

### Screening Result

| Trigger | Present? | Fact |
|---|---|---|
| Sensitive data | Yes | Type of treatment. A dental appointment also reveals that the person is a patient. |
| Children or others with little power to refuse | Yes | Child patients are included, through a parent's number |
| Large scale | No, by this review's judgment | About 9,000 patients in four clinics |
| Automated decision, sale, monitoring, or model training | No | None described |

One trigger from the first list is enough for a full assessment.

### Data and Purpose Check

| Data | Source | Purpose | Needed? | Matches Notice? | Shared With | Retention |
|---|---|---|---|---|---|---|
| First name | Patient record | Address the message | Yes, helpful when a family shares a number | Yes | Texting vendor | 30 days |
| Mobile number | Patient record | Send the message | Yes | Yes | Texting vendor | 30 days |
| Appointment time and clinic name | Scheduling system | Remind the patient | Yes | Yes | Texting vendor | 30 days |
| Type of treatment | Scheduling system | None stated | **No** | Not clearly. The form mentions appointments, not treatment details. | Texting vendor | 30 days |

### Contradictions and Governance Gaps

- Contradictions: None found between documents. The treatment type does not fit the stated purpose, which is only to remind.
- Governance gap: The privacy officer has not been consulted, and no approver is named.

### Risks to People

| Risk | Who Is Affected | Severity | Likelihood | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|---|
| Someone else reads the treatment type on a shared or visible phone | Patients, including children | Medium | Medium | Medium | None | Medium |
| A text goes to an old or wrong number | Patients who changed numbers | Medium | Medium | Medium | None described | Medium |
| The vendor exposes or reuses messages | All patients | Medium | Low | Low | Contract ban on own use, and 30-day deletion | Low |

### Required Changes

| Change | Risk It Reduces | Before Launch? | Owner / Reviewer |
|---|---|---|---|
| Remove the treatment type from the data feed, not only from the message text | Exposure of health information | Yes | Recommended: scheduling system administrator |
| Confirm the mobile number at each visit | Texts to the wrong person | Yes | Recommended: clinic managers |
| Record the privacy officer's advice | Approval without required review | Yes | Privacy officer |
| Test that STOP works and stays in effect | Loss of control | Yes | Recommended: project lead |

Expected residual risk after these changes: Low. This is a forecast.  
Information still missing: the privacy officer's advice, the approver, and how mobile numbers are kept current.

### Questions for Privacy Counsel or the DPO

1. Is the wording on the patient form enough for text messages under the rules that apply, including telephone consumer protection rules?
2. If a child's parents live apart, which number may receive the text?

### Assessment Record Note

The appointment reminder project was assessed before launch. It would send patient contact and appointment details to a texting vendor under a signed business associate agreement. The treatment type is not needed for a reminder and must be removed. Residual risk to people is Medium as designed, and is expected to be Low after the required changes. Privacy officer advice is not yet recorded. The project is on hold until that advice is recorded.

### Recommended Next Action

The project lead should remove the treatment type from the vendor data feed, then send the revised design to the privacy officer for advice and approval.
