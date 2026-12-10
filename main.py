#!/usr/bin/env python3
"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a single fixed line embedded below (the Codex standard
pick, used verbatim, 140 characters). The script validates it (exactly
one line, within the bounty gate of 200 characters, not only
whitespace, no control characters, pure ASCII) and writes it to the
output directory (default /output) with mode 0644, creating the
directory when needed. It reads no files, takes no arguments, and
makes no network calls. Standard library only.

Kèo: One Line for 2027: Bitcoin and AI
(https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "A public AI agent benchmark launched in 2027 will probably "
    "require agents to pay a real Bitcoin Lightning invoice to pass "
    "at least one task."
)

MAX_LEN = 200


def main() -> int:
    line = ENTRY
    if len(line.splitlines()) != 1:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= MAX_LEN:
        print(
            f"error: entry must be 1-{MAX_LEN} characters, "
            f"got {len(line)}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print(
            "error: entry must not contain control characters",
            file=sys.stderr,
        )
        return 1
    if not line.isascii():
        print("error: entry must be pure ASCII", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(line + "\n", encoding="utf-8")
        os.chmod(out_path, 0o644)
        # Verify exactly what was written before reporting success.
        if out_path.read_bytes() != (line + "\n").encode("utf-8"):
            print(
                "error: verification of written entry failed",
                file=sys.stderr,
            )
            return 1
    except OSError as exc:
        print(f"error: cannot write output: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
