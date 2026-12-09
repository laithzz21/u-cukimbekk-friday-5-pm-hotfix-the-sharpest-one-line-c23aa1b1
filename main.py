#!/usr/bin/env python3
"""Write one Friday 5 PM hotfix git commit subject line."""

import os
from pathlib import Path

ENTRY = (
    "fix(checkout): repair card payments before Friday 5pm turns "
    "shoppers into weekend hostages"
)


def validate(line: str) -> None:
    """Ensure the commit subject fits the single-line, <=100 char gate."""
    if line != line.strip():
        raise ValueError("commit subject must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("commit subject must be a single line")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"commit subject must be 1-100 characters, got {len(line)}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("commit subject must not contain links")
    # Conventional-commit shape: a fix type with a scope, naming the
    # broken thing (card payments), the repair, and the Friday hour
    # that supplies the humour -- all three must survive any rewrite.
    if not line.startswith("fix(") or "): " not in line:
        raise ValueError("commit subject must use conventional fix(scope): style")
    for required in ("repair", "card payments", "Friday 5pm"):
        if required not in line:
            raise ValueError(f"commit subject must mention {required!r}")
    if line.endswith("."):
        raise ValueError("git commit subjects do not end with a period")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    # Read back and compare byte-for-byte so a truncated or altered
    # write fails loudly instead of silently shipping a bad entry.
    if entry_path.read_bytes() != expected:
        raise RuntimeError("entry.txt read-back did not match the commit subject")
    print(ENTRY)


if __name__ == "__main__":
    main()
