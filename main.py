"""Entry for make.fun bounty: Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny line (at most 200 characters) as the subject line of a bug
report in which the reporter is obviously at fault, to entry.txt.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Bug: checkout breaks only for users named like me, because I hardcoded my own name as the test for 'real customer'."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
