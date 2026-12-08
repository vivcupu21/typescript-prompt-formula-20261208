"""Write the one-shot TypeScript prompt formula to the output directory.

Stdlib only. Reads formula.txt shipped beside this file and copies it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "formula.txt"
    raw = source.read_bytes()
    # Gate self-check: the competition requires UTF-8 text of 1-1000
    # characters, not only whitespace. Fail loudly instead of shipping
    # an entry the sealed scorer would reject.
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        print(
            f"formula.txt failed the gate: {len(text)} characters",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes directly (no newline translation, no re-encoding) so the
    # output is byte-identical to the shipped formula on every run, then
    # verify the written file matches the source byte for byte.
    target = out_dir / "entry.txt"
    target.write_bytes(raw)
    if target.read_bytes() != raw:
        print("entry.txt verification failed: bytes differ", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
