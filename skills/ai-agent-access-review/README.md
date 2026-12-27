# AI Agent Access Review

## What this skill does

Checks what your AI agents and their connectors can read, do, and spend, and whether a mistake or a trick would be stopped.

## Use this skill when you need to

- Connect an AI agent or assistant to mail, files, code, or payments.
- Review agent permissions, tokens, or tool lists.
- Approve a connector or an MCP server.
- Check a claim such as "a human approves everything".

Use `user-access-review` for people's accounts, and `ai-risk-assessment` for whether an agent is good enough for its use.

## Main output

A decision for each agent, what to switch off today, a register, access compared with need, a check of approvals, and the target access to build.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/agent-access-guide.md`: Default ratings, action levels, connector checks, and frameworks.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill reads what you provide. It does not test an agent or a connector. Do not paste keys or tokens. References were checked in December 2026.
