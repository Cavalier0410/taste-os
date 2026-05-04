# TasteOS

[Chinese (Simplified)](README.zh-CN.md)

TasteOS is a taste layer for AI agents.

It turns repeated writing and Skill-output corrections into auditable style constraints, then applies confirmed constraints to future outputs. It is designed for people who keep rewriting generic AI answers until they finally match a preferred tone, structure, density, or diagnostic style.

## What It Does

- Applies confirmed writing and output-style preferences before final answers.
- Detects repeated similar style corrections.
- Proposes candidate memories instead of silently writing them.
- Stores rules in plain Markdown files.
- Keeps memory narrow, inspectable, editable, and portable.

TasteOS is not a general memory system. It should not store personal facts, secrets, task history, file-operation preferences, tool-execution rules, or project process rules.

## How It Works

```text
User correction
-> classify style signal
-> compare with pending signals
-> propose candidate memory after repeated similar corrections
-> store only after user confirmation
-> apply confirmed rules to later writing and Skill-output tasks
```

The key idea is simple:

```text
Do not remember everything. Compile repeated corrections into taste rules.
```

## Install

From this repository root:

```powershell
.\scripts\install.ps1
```

This copies `skill/taste-os` to:

```text
~/.codex/skills/taste-os
```

Restart Codex after installing so the new Skill list reloads.

## Optional Global Entry Rule

Add this to your global or project instructions if you want TasteOS to be applied automatically:

```text
When a task involves writing, copy, diagnostic text, content rewriting, naming, titles, summaries, or the wording/structure of another Skill's output, use the taste-os Skill before producing the final answer. If the user gives repeated similar style corrections, use TasteOS Learn Mode to propose a candidate memory before storing it.
```

## Usage Examples

Signals that can trigger Learn Mode:

```text
This is too AI.
Do not be so templated.
Still too generic.
Lead with the judgment instead.
Remember this style for future diagnosis outputs.
```

After repeated similar corrections, TasteOS asks:

```text
I noticed you have corrected "template-like generic output" more than once.
Should I add this TasteOS rule?

Candidate rule:
Lead with a concrete judgment and the problem's essence before giving suggestions.

Scope: skill-output
Not for: code review or tool execution
```

## Memory Files

```text
skill/taste-os/references/user-style.md
skill/taste-os/references/rejected-patterns.md
skill/taste-os/references/skill-output-preferences.md
skill/taste-os/references/feedback-log.md
skill/taste-os/references/memory-schema.md
```

The public template ships with empty memory files. Examples live in `examples/`.

## Validate

```powershell
.\scripts\validate.ps1
```

This runs the TasteOS reference linter and Python unit tests.

## Package

```powershell
.\scripts\package.ps1
```

This creates:

```text
dist/taste-os.zip
```

## License

MIT
