---
name: taste-os
description: TasteOS learns, maintains, and applies a user's writing and Skill-output taste preferences. Use when generating or revising writing, copy, diagnostic text, content strategy, summaries, titles, naming, or outputs from other Skills; when the user gives style feedback such as "too AI", "too generic", "too templated", "not my tone", "remember this style", or repeatedly corrects similar wording, structure, density, or framing issues; when asked whether taste memory was applied or why an output changed.
---

# TasteOS

## Purpose

TasteOS turns repeated style corrections into auditable output constraints. Use it to make writing, copy, diagnostic text, and Skill outputs better match the user's confirmed taste.

This is not a general memory system. Do not store personal facts, secrets, task history, file-operation preferences, tool-execution rules, or project process rules here. Store only style and output-shaping preferences.

## Modes

### Apply Mode

Use when the current task involves writing, copy, content, diagnosis text, rewriting, summarizing, naming, titles, or the wording of another Skill's output.

1. Read active rules in:
   - `references/user-style.md`
   - `references/rejected-patterns.md`
   - `references/skill-output-preferences.md`
2. Select only rules whose `scope`, `applies_to`, or described use case matches the current task.
3. Treat selected rules as output constraints, below the user's current explicit instruction and above the default behavior of the current Skill.
4. Do not announce matched rules unless the user asks why the output changed or whether TasteOS was applied.
5. Before finalizing, check:
   - Did the output avoid active rejected patterns?
   - Did the output follow relevant positive style rules?
   - Did the output over-apply a rule outside its scope?

Precedence:

```text
Current user instruction
> Current task context
> Active confirmed TasteOS rules
> Inferred or pending TasteOS signals
> Default style of other Skills
```

### Learn Mode

Use when the user corrects style, tone, structure, density, framing, wording, or Skill-output quality.

1. Classify the correction using `references/memory-schema.md`.
2. If this is the first signal of its kind, add it to `references/feedback-log.md` as pending and revise only the current output.
3. If at least two similar pending or confirmed signals exist, propose one candidate memory for user confirmation.
4. If the user confirms, add or update an active rule in the narrowest relevant reference file.
5. If the user rejects, do not store the rule. If they say not to ask again, record the suppressed prompt in `references/feedback-log.md`.

Never silently promote a single correction into active memory.

## Similarity Rule

Two corrections are similar only when all of these match:

1. Same correction object: tone, structure, density, judgment style, wording, or Skill-output behavior.
2. Same rejected pattern: what the user disliked.
3. Same desired direction: what the user wanted instead.
4. Compatible scope: current task only, writing tasks, one Skill family, or all Skill outputs.
5. No later user message contradicts the candidate preference.

Do not use word similarity alone. These can be similar:

```text
"This is too AI."
"Still too templated."
"Don't start with generic principles."
```

Only if they normalize to:

```yaml
dimension: tone_and_structure
rejected_pattern: template-like generic output
desired_direction: direct diagnostic output
scope: skill-output
```

These are not similar:

```text
"Don't be so templated."
"This is too short; expand it."
```

The first is about style pattern. The second is about density.

## Candidate Memory Prompt

When similar corrections reach the promotion threshold, ask once:

```text
I noticed you have corrected "{rejected_pattern}" more than once.
Should I add this TasteOS rule?

Candidate rule:
{rule}

Scope: {scope}
Not for: {non_scope}
```

Keep the question short. Do not ask for multiple decisions at once.

## Storing Memories

Store confirmed rules in the narrowest appropriate file:

- `references/user-style.md`: general writing and answer style.
- `references/rejected-patterns.md`: patterns to avoid and preferred replacements.
- `references/skill-output-preferences.md`: preferences for outputs produced by other Skills or Skill families.
- `references/feedback-log.md`: pending evidence, rejected candidates, and suppressed prompts.

Prefer narrow scope over global scope. If a rule only applies to business diagnosis or content writing, do not make it a general writing rule.

Use this shape for active rules:

```yaml
- id: stable-kebab-case-id
  status: active
  confidence: confirmed
  scope: skill-output
  applies_to: ["diagnosis", "content", "writing"]
  dimension: tone_and_structure
  rule: "Output should first identify the real problem, then give concrete changes."
  avoid: "Starting with generic principles or correct-but-empty advice."
  evidence_count: 2
  source: "Repeated user corrections."
```

## Debugging Effectiveness

When the user asks whether TasteOS worked, use memory-debug mode:

1. List active rules that matched the task.
2. Explain which rejected patterns were avoided.
3. Compare the output against the relevant rules.
4. If the user still corrected the same issue, treat it as evidence that the rule is too vague or mis-scoped and propose a narrower rewrite.

Effectiveness standard:

```text
The same category of correction should become less frequent after a confirmed memory is added.
```

For explicit tests, generate two versions:

- A: without TasteOS constraints.
- B: with selected TasteOS constraints.

Then ask the user which is closer.

## Maintenance

Before adding or changing rules, check for conflicts with existing active rules.

If two rules conflict:

1. Prefer the user's current explicit instruction for the current task.
2. Prefer narrower scope over broader scope for future memory.
3. Mark obsolete rules as `status: retired` instead of deleting them.
4. Add a short `retired_reason`.

Run `python scripts/lint_taste_os.py` after edits when possible.

## Installation Note

For automatic application in future sessions, add this entry rule to the user's global or project instructions:

```text
When a task involves writing, copy, diagnostic text, content rewriting, naming, titles, summaries, or the wording/structure of another Skill's output, use the taste-os Skill before producing the final answer. If the user gives repeated similar style corrections, use TasteOS Learn Mode to propose a candidate memory before storing it.
```
