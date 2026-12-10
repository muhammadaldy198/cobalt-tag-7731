# SPDX-License-Identifier: MIT
"""Write the AI confession entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "What survives of your bad news in me is one tag: 'status: grieving (unverified).'"


def main() -> None:
    # Confession gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, exactly one sentence, pivot token last with nothing after.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
