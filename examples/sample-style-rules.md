# Sample TasteOS Rules

These examples are not installed by default. Copy and adapt them only if they match your taste.

```yaml
- id: lead-with-judgment
  status: active
  confidence: confirmed
  scope: skill-output
  applies_to: ["diagnosis", "content", "strategy"]
  dimension: judgment_style
  rule: "Lead with the concrete judgment before explaining the reasoning."
  avoid: "Starting with broad context, generic principles, or neutral setup."
  evidence_count: 2
  source: "Sample only."

- id: avoid-template-tone
  status: active
  confidence: confirmed
  scope: writing
  applies_to: ["copy", "summary", "skill-output"]
  dimension: tone_and_structure
  rule: "Make the output feel situated and specific to the user's task."
  avoid: "Reusable framework language, formulaic wrap-ups, and correct-but-empty advice."
  evidence_count: 2
  source: "Sample only."
```
