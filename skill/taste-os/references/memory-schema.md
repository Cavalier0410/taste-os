# TasteOS Memory Schema

Use this schema to normalize style feedback before deciding whether two corrections are similar.

## Feedback Classification

Each correction signal should be reduced to these fields:

```yaml
raw_feedback: "User's actual correction."
dimension: tone | structure | density | judgment_style | skill_output | wording | format
rejected_pattern: "What the user disliked."
desired_direction: "What the user wants instead."
scope: current_task | writing | skill-output | skill:<name> | domain:<name>
evidence_strength: weak | medium | strong
```

## Similarity Test

Treat two signals as similar only when:

- `dimension` matches or one is a narrower form of the other.
- `rejected_pattern` describes the same failure.
- `desired_direction` points to the same change.
- `scope` is compatible.
- No user message contradicts the preference.

If unsure, do not propose memory yet. Log the signal as pending.

## Evidence Strength

Use `strong` when the user says:

- "Remember this."
- "Always do this."
- "Do not do this again."
- "Use this style going forward."

Use `medium` when the user clearly corrects a style issue:

- "This is too AI."
- "Do not be so templated."
- "This is too generic."
- "Lead with the judgment instead."

Use `weak` when the feedback may be task-specific:

- "Make this one shorter."
- "Expand this paragraph."
- "Try another wording."

## Promotion Rule

Promote to a candidate memory only when:

- One strong signal explicitly asks for memory; or
- Two medium or strong similar signals appear; or
- Three weak similar signals appear across related writing tasks.

Even after promotion, ask the user before storing as active.

## Rule Quality Checklist

A good TasteOS memory is:

- Specific enough to change output.
- Scoped narrowly enough to avoid polluting unrelated tasks.
- Written as a behavior constraint, not a vague personality label.
- Paired with an `avoid` field.
- Backed by `evidence_count`.

Weak rule:

```yaml
rule: "Do not be AI-like."
```

Better rule:

```yaml
rule: "Lead with a concrete judgment and the problem's essence before giving suggestions."
avoid: "Generic setup paragraphs, broad principles, and correct-but-empty summaries."
```
