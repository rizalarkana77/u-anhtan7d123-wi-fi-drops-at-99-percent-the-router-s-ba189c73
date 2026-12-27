# SPDX-License-Identifier: MIT
"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

Deterministic, standard library only. Validates the line
(one line, at most 180 characters, the 99% moment and every
specific beat intact), then writes it to entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "At 99% you plugged in an ethernet cable to 'help.' "
    "I carried 4.7 GB alone through two walls and a microwave, "
    "so no, I will not share the credit with a wire."
)

# Every anchor is a beat the joke cannot lose.
# The wire arrived at 99 percent and still wants top billing.
# Credit stays with the radio that carried the whole download.
ANCHORS = ("99%", "ethernet cable", "4.7 GB", "two walls",
           "microwave", "share the credit", "wire")


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > 180:
        raise ValueError(f"entry is {len(line)} chars, limit is 180")
    for anchor in ANCHORS:
        if anchor not in line:
            raise ValueError(f"missing anchor: {anchor!r}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
