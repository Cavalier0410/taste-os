#!/usr/bin/env python3
"""Lightweight lint for TasteOS reference files.

This script intentionally avoids external YAML dependencies. It checks that
each memory block beginning with "- id:" contains the fields that make a
TasteOS memory actionable.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_FIELDS = {
    "id",
    "status",
    "confidence",
    "scope",
    "applies_to",
    "dimension",
    "rule",
    "avoid",
    "evidence_count",
    "source",
}


def iter_memory_blocks(text: str):
    current: list[str] = []
    for line in text.splitlines():
        if re.match(r"^\s*-\s+id\s*:", line):
            if current:
                yield current
            current = [line]
        elif current:
            if line.startswith("  ") or not line.strip():
                current.append(line)
            else:
                yield current
                current = []
    if current:
        yield current


def fields_in_block(block: list[str]) -> set[str]:
    fields: set[str] = set()
    for line in block:
        match = re.match(r"^\s*-?\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*:", line)
        if match:
            fields.add(match.group(1))
    return fields


def lint_file(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for index, block in enumerate(iter_memory_blocks(text), start=1):
        fields = fields_in_block(block)
        missing = sorted(REQUIRED_FIELDS - fields)
        if missing:
            first = block[0].strip()
            errors.append(f"{path}: block {index} ({first}) missing: {', '.join(missing)}")
    return errors


def resolve_root(argv: list[str]) -> Path:
    if len(argv) > 1:
        return Path(argv[1]).resolve()
    return Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv if argv is None else argv
    root = resolve_root(argv)
    references = root / "references"
    if not references.exists():
        print(f"TasteOS lint failed: missing references directory: {references}")
        return 1

    paths = sorted(references.glob("*.md"))
    errors: list[str] = []
    for path in paths:
        errors.extend(lint_file(path))

    if errors:
        print("TasteOS lint failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"TasteOS lint passed: checked {len(paths)} reference files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
