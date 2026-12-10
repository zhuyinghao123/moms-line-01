"""Your Mom's Most Repeated Line.

A tiny program for the make.fun one-liner bounty: it writes a single
sentence to ``entry.txt`` inside the output directory the harness gives
it (``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``) and echoes the
same sentence to stdout. The file holds the sentence with no trailing
newline, so repeated runs produce byte-identical output.
"""

import os
import sys
from pathlib import Path

# The whole entry: one sentence, 146 characters, within the 200 limit.
SENTENCE = "Close the fridge, you're not paying the electricity bill — and while you're standing there with the door open, decide what you want from life too."

LIMIT_CHARS = 200  # competition ceiling for the entry text
FILENAME = "entry.txt"
DEFAULT_OUT_DIR = "/output"


class EntryWriter:
    """Writes the sentence to entry.txt and verifies what landed on disk."""

    def __init__(self, out_dir: str) -> None:
        self.target = Path(out_dir) / FILENAME

    @staticmethod
    def _encoded() -> bytes:
        # One canonical encoding, used for both writing and verifying.
        return SENTENCE.encode("utf-8")

    def _guard_length(self) -> None:
        # The rules cap the entry at 200 characters; refuse to emit more.
        if len(SENTENCE) > LIMIT_CHARS:
            raise ValueError(
                "sentence is %d chars, over the %d limit"
                % (len(SENTENCE), LIMIT_CHARS)
            )

    def write(self) -> Path:
        self._guard_length()
        self.target.parent.mkdir(parents=True, exist_ok=True)
        payload = self._encoded()
        self.target.write_bytes(payload)
        # Read it back: only exact bytes on disk count as a good entry.
        if self.target.read_bytes() != payload:
            raise RuntimeError("entry.txt does not match the sentence")
        return self.target


def run(out_dir: str) -> int:
    """Write the entry, echo it to stdout, and report success."""
    EntryWriter(out_dir).write()
    sys.stdout.write(SENTENCE + "\n")
    return 0


def main() -> int:
    return run(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUT_DIR))


if __name__ == "__main__":
    raise SystemExit(main())
