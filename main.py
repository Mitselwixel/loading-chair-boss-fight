"""One loading-screen tip for surviving everyday adult life.

Written in loading-screen voice: second person, fake helpful, one
sentence. The bedroom chair is where laundry goes to be postponed,
and every game player knows what a postponed fight does while you
ignore it. It levels up. One shirt a day is the escalation, and it
is the last thing the line says.

The entry is written to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), which is what the bounty gate reads.
"""

import os

ENTRY = (
    "Tip: Laundry left on the chair becomes tomorrow's boss fight, "
    "gaining one shirt per day."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
