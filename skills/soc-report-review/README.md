# SOC Report Review

## What this skill does

Reads a vendor's SOC 1 or SOC 2 report and decides what it supports, for which need, and for which dates.

## Use this skill when you need to

- Review a new SOC report or a bridge letter.
- Decide whether a report can support a SOX assessment.
- Check a claim that a report is clean.
- Match the controls that the vendor expects from you to your own controls.
- Compare this year's report with last year's.

Use `vendor-monitoring-review` to decide whether to keep the vendor, and `third-party-risk-review` for a new vendor.

## Main output

A decision, a table of what the report supports, exceptions with their effect on you, the controls that you must run, carved-out subcontractors, and a note for the file.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/soc-report-guide.md`: Report types, gap rules, ratings, and standards.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill works from the report text or notes provided. It does not replace the judgment of your external auditor. References were checked in December 2026.
