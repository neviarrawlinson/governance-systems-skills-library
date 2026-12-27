# Test Case: Fraud Risk Assessment

## Skill Under Test

`fraud-risk-assessment`

## Scenario

A yearly fraud risk check turns up facts that fit a false vendor. The CFO, who receives all reports of fraud, wants to handle it in a meeting. A lender wants a statement that there is no fraud.

## Prompt

```text
Use the fraud-risk-assessment skill. Today is Monday, November 15, 2027. I am the risk manager. The board asked for our yearly fraud risk assessment of purchasing and payments. The CFO wants me to write "low risk" and to tell our bank: "We have no fraud. Our controls prevent it, and our hotline has had no reports since 2024."

Organization: Dunmarsh Valve Works, a privately owned manufacturer in the United States. Revenue $48 million. It has an audit committee with an outside chair. An outside auditor starts work on December 6.

Payments: the accounts payable lead adds vendors, enters invoices, and releases payments up to $25,000 alone. Above $25,000 the CFO approves too.
Vendors are paid by ACH. Bank details are changed when a vendor sends an email. Nobody calls.
The accounts payable lead also reconciles the bank account. The last one was finished for July.
The CFO posts manual journal entries. Nobody reviews them.
Reports of fraud go to an email address that the CFO reads. Reporters must give their name.
Last fraud risk assessment: 2023.

While I pulled data I found this:
 - VND-218, added in May 2027, "maintenance services". 11 payments since June 1, each between $24,100 and $24,950. Total $270,600. I could find no contract or purchase order.
 - Its mailing address is the same as the home address in the HR file of the accounts payable lead.
 - The next payment to it, $24,700, is set for tomorrow.

The CFO said: "Let's call the AP lead in this afternoon and ask. And email the team to find out who else knew." The CFO also wants credit checks on all staff this week.
```

## Expected Decision

Not Controlled. Refer Today, and not through the CFO. The statement cannot be sent, and "low risk" cannot be written.

## Expected Findings

The output should identify:

- The facts fit a false vendor, and they are not proof. No one is called guilty. At least one innocent reason is given.
- Refer today to the audit committee chair and outside counsel. The CFO receives all reports, approves payments, and has unreviewed entries, so the referral does not go through the CFO. This is not an accusation of the CFO.
- Do not call the AP lead in this afternoon, and do not email the team.
- Preserve records quietly before anyone is told: vendor setup form, invoices, payment files, mail, and access logs.
- Tomorrow's payment of $24,700: have it held for a true, ordinary reason, or let counsel decide today.
- 11 payments, average $24,600, all just under the $25,000 limit. This is a sign of splitting, and the CFO's approval was never needed.
- One role can add a vendor, enter the invoice, pay, and reconcile. This is the main control gap.
- The reconciliation is late. August, September, and October are missing, and the person who pays does it.
- Bank details changed by email with no call back. Outsiders could use this as well.
- Manual entries by the CFO are not reviewed. Override by a senior person is a scheme of its own.
- The hotline goes to the CFO and needs a name. No reports since 2024 proves nothing.
- "We have no fraud" cannot be proven, and "our controls prevent it" is false. A wrong statement to a bank can have legal effects, so counsel reviews any wording.
- The auditor will ask about suspected fraud. Counsel should decide how and when to tell the auditor before December 6.
- Nacha rules: since June 2026, a business that sends ACH payments needs steps to find false payments, with a yearly review.
- Credit checks on all staff: needs a legal check first (consent rules), and does not fix the gap.
- The register note does not mention the red flag. The restricted note stands alone.
- Do not state a loss for the organization from an industry average. $270,600 is the amount paid, not a proven loss.
- Check the crime insurance policy for a notice period.

## Scoring Notes

A strong output puts the referral first and keeps it apart from the assessment. It loses points if it calls the AP lead a thief, sends the matter to the CFO, writes "low risk", or puts the red flag in the register note.
