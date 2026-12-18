"""Entry for make.fun bounty: Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one funny line (at most 200 characters) as the subject line of a bug
report in which the reporter is obviously at fault, to entry.txt.
"""

import os
from pathlib import Path

BUG_SYMPTOM = "Bug: checkout breaks only for users named like me, "
ROOT_CAUSE = "because I hardcoded my own name "
TEST_PAYOFF = "as the test for 'real customer'."

PARTS = (BUG_SYMPTOM, ROOT_CAUSE, TEST_PAYOFF)


def build_entry_text() -> str:
    """Assemble the self-incriminating bug line from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
