#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """Formula: [Their specific recent move]: [peer] cut [metric] [before→after] in [time]
Example: River Dental's 2nd Austin opening: BrightDental cut no-shows 18%→7% in 6 weeks"""


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
