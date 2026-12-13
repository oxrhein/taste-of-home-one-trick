"""Taste of Home: One Line, One Trick.

Writes one home recipe line to entry.txt in the output directory:
a named dish (Grandma's rendang) and the single trick that makes it
taste like home (no timer -- stir only when the coconut oil splits).
The line is built for the judge's order: mouth-watering first (dark,
glossy oil, a street that smells it), humour second (the neighbour's
knock as the doneness test), and a specific, doable trick throughout.
"""

import os

# The entry: one line, 160 characters, inside the 1-200 gate; the
# em dash is part of the line and counts as a single character.
LINE = (
    "Grandma's rendang trick was no timer: stir only when the coconut "
    "oil splits dark and glossy and the whole street smells it — "
    "the neighbour's knock meant dinner."
)


def output_dir() -> str:
    """Return the kit output directory, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_line(text: str) -> None:
    """Guard the gate rules locally: one line, 1 to 200 characters."""
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only white space"


def main() -> None:
    check_line(LINE)
    directory = output_dir()
    # Create the output directory if needed; never delete it, since the
    # grader mounts it and removing it breaks the run.
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
