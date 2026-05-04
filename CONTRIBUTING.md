# Contributing

Thanks for improving TasteOS.

## Guidelines

- Keep the Skill body concise.
- Keep public memory files empty unless they are examples.
- Put sample preferences in `examples/`, not in `skill/taste-os/references/`.
- Do not add personal data, private preferences, or real user feedback to fixtures.
- Prefer narrow, auditable rules over broad personality claims.

## Development

Run validation before submitting changes:

```powershell
.\scripts\validate.ps1
```

If you change the memory schema, update:

- `skill/taste-os/references/memory-schema.md`
- `skill/taste-os/scripts/lint_taste_os.py`
- `tests/test_lint_taste_os.py`
