"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR,
falling back to a local entry.txt for testing). Standard library only.
"""

import os

LINE = "My smart fridge just emailed me: 'You've opened me 14 times today. I'm a fridge, not a therapist.'"


def resolve_out_dir() -> str:
    """Pick the output directory: $MAKEFUN_OUTPUT_DIR, then /output,
    then the current directory for local testing."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "."


def main() -> None:
    # Gate self-check: one line, 1-160 characters, not only whitespace.
    if not LINE.strip() or "\n" in LINE or len(LINE) > 160:
        raise ValueError("roast line fails the 1-160 char single-line gate")
    out_dir = resolve_out_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
