"""What the Fridge Grumbles at 2 AM: one-line entry.

Writes the approved line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
"""

import os
import sys
from pathlib import Path

ENTRY = "2 a.m. again: you stare, sigh, and close me like the leftovers disappointed you personally. I keep them cold, not hopeful."
MAX_CHARS = 139


def validate(line: str) -> None:
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def destination() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def emit(line: str, target: Path) -> None:
    tmp = target.with_suffix(".tmp")
    tmp.write_text(line + "\n", encoding="utf-8")
    os.replace(tmp, target)


def main() -> int:
    validate(ENTRY)
    target = destination()
    emit(ENTRY, target)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{MAX_CHARS} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
