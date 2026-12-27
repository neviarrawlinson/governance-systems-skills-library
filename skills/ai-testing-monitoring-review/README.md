# AI Testing and Monitoring Review

## What this skill does

Shows what an AI test really proves, and whether anyone would notice if the system got worse in live use.

## Use this skill when you need to

- Write a test plan or a monitoring plan for an AI system.
- Judge a claim such as "98% accurate" or "it passed all our tests".
- Decide what to test again after a model or prompt change.
- Check whether live errors are measured and acted on.

Use `ai-risk-assessment` to decide whether the whole use is acceptable, and `ai-incident-review` when wrong outputs have already caused harm.

## Main output

One answer for testing, one for monitoring, and one for use now. Also the arithmetic, results by group, a gap review, a test plan, and a monitoring plan with stop points.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/testing-guide.md`: Formulas, sample sizes, default ratings, monitoring measures, and frameworks.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill reads results. It does not run tests. The default sample sizes and pass marks are this library's, not legal ones. References were checked in December 2026.
