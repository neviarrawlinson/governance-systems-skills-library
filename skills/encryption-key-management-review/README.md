# Encryption and Key Management Review

## What this skill does

Checks whether encryption protects the data that matters, who can use the keys, and whether a claim such as "everything is encrypted" is true.

## Use this skill when you need to

- Check a claim about encryption for a customer, an insurer, or an auditor.
- Review a key management policy or design.
- Check key rotation, recovery, and access.
- Deal with a key that may be exposed.
- Prepare for shorter certificate lifetimes or post-quantum cryptography.

Use `breach-notification-assessment` at once if a key and its data may both be exposed.

## Main output

A decision, urgent steps, each part of the claim checked, what each layer stops, key access and rotation, status of algorithms and certificates, and wording that can be used today.

## Files

- `SKILL.md`: Claude-compatible skill instructions.
- `examples/sample-input.md`: Example request.
- `examples/sample-output.md`: Example skill output.
- `references/encryption-guide.md`: Threats, defaults, status dates, ratings, and rules.
- `references/checklist.md`: Supporting checklist that the skill reads before finalizing.

## Limits

This skill works from the records provided. It does not test systems, and it does not give legal advice. Never paste a real key or password into it. References were checked in December 2026.
