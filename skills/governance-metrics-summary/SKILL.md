---
name: governance-metrics-summary
description: Turns operational governance data into leadership-ready metrics, trends, risks, exceptions, and action-oriented summaries. Use when summarizing CAB metrics, change volume, emergency changes, delayed closures, RCA actions, audit requests, evidence status, policy exceptions, or GRC program health.
---

# Governance Metrics Summary

## Purpose

Use this skill to convert raw governance data into a concise executive-ready summary that supports decisions, accountability, and process improvement.

Use `board-risk-reporting` to present measures to a board, and `security-awareness-training-review` to check training and phishing figures.

## Review Criteria

### Metric Context
- What period is covered?
- What process or program is being measured?
- Who is the intended audience?

### Core Metrics
- What are the counts, trends, categories, and status breakdowns?
- Are production, emergency, high-risk, delayed, rejected, or exception items separated?

### Risk Signals
- What patterns suggest control weakness, operational risk, compliance exposure, or process friction?
- Are there repeat offenders, aging items, missing approvals, or incomplete documentation?

### Executive Summary
- What should leaders know in 30 seconds?
- What decision, escalation, or action is needed?
- What is improving, worsening, or stable?

### Action Plan
- What are the top follow-up actions?
- Who owns them?
- What should be tracked next?

## Expected Output

Executive snapshot, metric table, trend observations, risk/exception callouts, and recommended actions.

## Status Standards

- On Track: No overdue, expired, or unauthorized items need leadership attention.
- Needs Attention: Control gaps are recurring but contained, and no key control is shown to be failing.
- At Risk: Approvals, exceptions, or corrective actions have lapsed, or a key risk measure is worsening materially.

If the requester asks for a conclusion that the data does not support, say so and offer wording that it does support.

## Required Output Format

Return the review in this structure:

### Executive Governance Metrics Summary

Reporting Period:  
Status: On Track / Needs Attention / At Risk  
Primary Risk Theme:  
Leadership Decision Needed:

### Key Metrics

| Metric | Count | Interpretation |
|---|---:|---|
|  |  |  |

Check that categories reconcile to the total. If they do not, report the difference instead of adjusting a number.

### Trends and Insights

List the most important patterns. Describe something as improving or worsening only when a prior period is provided.

### Exceptions

List the items that need leadership visibility.

### Recommended Actions

| Action | Owner | Timing |
|---|---|---|
|  |  |  |

### Data Gaps

List missing or inconsistent data that limits the conclusions.

## Operating Guidance

- Be practical, direct, and decision-oriented.
- Identify material gaps instead of rewriting every detail.
- Separate governance blockers from minor documentation improvements.
- Do not invent approvals, evidence, owners, dates, or risk acceptance.
- Where information is missing, state what is missing and why it matters.
- Keep final notes usable in Jira, Confluence, audit workpapers, or leadership summaries.

## Reference Files

Before finalizing the output, read `references/checklist.md` and confirm that each item is addressed or listed as a gap.
