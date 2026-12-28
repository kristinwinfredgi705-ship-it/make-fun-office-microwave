"""Write one polite microwave rule for the make.fun bounty
"One Polite Rule for the Office Microwave".

Revision: the sign now names the two truths every office kitchen
knows -- a queue forms behind a finished lunch, and an abandoned
meal treats the microwave like long-stay lodging. Exaggerated
courtesy carries the plea ("Dearest colleagues, kindly collect"),
the queue supplies the gentle pressure, and the joke lands last:
the microwave is not a hotel where leftovers check in forever.
Short enough to read at a glance above the door.
"""

import os

TEXT = (
    "Dearest colleagues, kindly collect your lunch at the first "
    "beep — the queue is waiting, and our microwave is not a "
    "hotel where leftovers check in forever."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the rule unchanged if it obeys the brief, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("the rule must be exactly one line")
    if not line.strip():
        raise ValueError("the rule must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the rule is {len(line)} chars, over {MAX_CHARS}")
    if "http" in line or "www." in line:
        raise ValueError("the rule must not contain a link")
    for anchor in ("Dearest colleagues", "kindly collect",
                   "first beep", "the queue is waiting",
                   "our microwave is not a hotel",
                   "leftovers check in forever"):
        if anchor not in line:
            raise ValueError(f"the rule lost its anchor: {anchor}")
    return line


def main() -> None:
    """Write the rule to entry.txt in the output directory."""
    line = check(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
