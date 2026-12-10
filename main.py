"""Your Mom's Most Repeated Line: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout. The file holds the sentence exactly, with
no trailing newline, so the entry is byte-identical on every run.
"""

import os
from pathlib import Path

SENTENCE = "Close the fridge, you're not paying the electricity bill — and while you're standing there with the door open, decide what you want from life too."


def write_entry(out_dir: str) -> Path:
    """Write the sentence to entry.txt under out_dir and return its path.

    Reads the file back after writing and refuses to report success
    unless the bytes on disk are exactly the sentence, so a failed
    or partial write can never pass as a good entry.
    """
    path = Path(out_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE, encoding="utf-8")
    if path.read_text(encoding="utf-8") != SENTENCE:
        raise RuntimeError(f"entry.txt mismatch after writing {path}")
    return path


def main() -> int:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
