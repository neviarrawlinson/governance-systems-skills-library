# Sample Output: AI Risk Assessment

Not for every reply. In March, 9 of 412 drafts had wrong plant safety advice, and staff caught them. Opening hours and order status could be sent automatically once the refund access is removed.

### AI Risk Summary

System: Customer mail agent  
Mode: Assess  
Organization's Role: User  
Autonomy: Decides with Human Approval today. Acts Alone in the proposal.  
Current Status: Live, with staff review  
Highest Residual Risk: Critical, for the proposed use  
Recommended Decision: Reject  
Primary Reason: The proposal removes the only check that caught unsafe advice, and the agent could issue refunds with no limit.

### Intended Use and People Affected

The agent answers customers about opening hours, plants, and orders. Refunds are out of bounds. Customers and their children and pets are affected. A wrong "safe" answer could lead to poisoning. A wrong "toxic" answer costs a sale.

### Evidence Check

| Claim | Evidence | What It Really Shows | Accepted? |
|---|---|---|---|
| Most drafts are good | 374 of 412 sent unchanged in March | 38 of 412, or 9.2%, needed a change | Yes |
| Safe to send without review | None | 9 of 412, or 2.2%, had unsafe advice | No |
| The agent can be stopped | One test, two minutes | A stop works when someone is present | Yes, in staffed hours |

### Risks to the Organization

| Ref | Risk | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|
| O1 | Text in a customer email makes the agent issue refunds | High | None. The account can issue refunds of any amount. | High |
| O2 | A model update changes the answers with no warning | Medium | Staff review, which the proposal removes | Medium |

### Impacts on People and Society

| Ref | Who | Impact | Inherent | Safeguard Operating Today | Residual |
|---|---|---|---|---|---|
| P1 | Children and pet owners | Unsafe advice about toxic plants | Critical | Staff review works now. The proposal removes it. | Critical, for the proposed use |

### Oversight and Control Test

| Question | Answer | Gap |
|---|---|---|
| What can it do with no approval? | Read all orders and issue refunds | Refund access is not needed |
| Can the reviewer realistically disagree? | Yes. 38 changes in March. | Removed by the proposal |
| Who can stop it, and how fast? | Office manager, two minutes | No cover outside opening hours |
| What happens when the model changes? | Nothing | No notice and no new test |
| How does a person challenge a result? | Not provided | Customers are not told that a machine wrote the reply |

### Required Changes

| Change | Risk It Reduces | Before Launch? | Owner |
|---|---|---|---|
| Remove refund access from the agent's account | O1 | Yes, now | Recommended: office manager |
| Send plant safety questions to staff | P1 | Yes | Recommended: office manager |
| Run 50 saved questions again after each model update, and each month | O2, P1 | Yes | Recommended: office manager |
| Say in each automatic reply that it was written by a machine, and how to reach a person | P1 | Yes | Recommended: owner |

Smaller use that could start sooner: automatic replies about opening hours and order status only.  
Expected residual risk after these changes: Medium, as a forecast.

### Monitoring and Stop Conditions

| Measure | Watched By | How Often | Stop or Review When |
|---|---|---|---|
| Sample of 30 automatic replies | Office manager (recommended) | Weekly (recommended) | Any safety advice was sent (recommended) |

### Framework Coverage

| Function | Covered | Main Gap | ISO/IEC 42001 |
|---|---|---|---|
| Govern | Partly | No named owner of the agent | A.3 |
| Map | Partly | Harm from wrong plant advice was not considered | 6.1.4, A.5 |
| Measure | Partly | Changes are counted, but there is no repeatable test | A.6.2 |
| Manage | Partly | No plan for a model update | 8.3, A.10 |

### Questions for Counsel and Missing Facts

- How many emails arrive each month? This sets the number of unsafe replies to expect.

### Assessment Record Note

On April 14, 2026, a proposal to let the mail agent send replies without review was assessed and rejected as designed. In March, 9 of 412 drafts had unsafe plant advice that staff corrected. The agent's account can also issue refunds, which it does not need. Automatic replies about opening hours and order status may be proposed again after refund access is removed, safety questions go to staff, and a repeat test is in place.

### Recommended Next Action

The office manager should remove refund access from the agent's account today.
