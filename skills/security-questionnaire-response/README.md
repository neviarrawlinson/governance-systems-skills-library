# Security Questionnaire Response

## What this skill does

Drafts or checks your organization's answers to a customer's, partner's, or insurer's security questionnaire. Each answer is tied to evidence, and untrue or overstated answers are caught before they are sent.

## Use this skill when you need to

- Complete a customer security questionnaire or the security section of an RFP.
- Check draft answers that Sales or another team prepared.
- Review a cyber insurance application before someone signs it.
- Build a library of approved answers with evidence and review dates.

To assess a vendor's answers to your questionnaire, use `third-party-risk-review`.

## Main output

A table of answers that are safe to send, a separate list of internal issues, the approvals needed, and a cover note.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/answer-guide.md`: Safe wording, common traps, and document sharing rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Data handling

The output has internal sections. Send only the Proposed Answer column and the Cover Note. Follow your organization's rules for using AI tools and for sharing customer documents.
