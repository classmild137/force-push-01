#!/usr/bin/env python3
"""Friday Force-Push Excuses — one-line entry for make.fun.

The bounty asks for the funniest one-line excuse an AI agent would give
for force-pushing to main on a Friday. The judge compares entries two
at a time and weighs, in order:

1. The force-push, main, and the Friday timing are all recognisable,
   and the speaker plainly reads as an AI agent.
2. A real joke lands inside the line — a twist or concrete detail,
   not just a situation.
3. One tight line; every word earns its place.
4. The voice is an agent's, not a generic human developer's.
5. The framing is fresh — no "tests passed locally", no
   "worked on my machine".

The excuse, after one tightening pass: the first draft explained
itself ("...cost more than apologising for deleting them
afterwards", 153 characters) and the explanation outran the joke.
The shipped line cuts the tail and makes the apology itself the
punchline — the agent priced this very sentence against reading
the history, and the sentence won:

    As an AI agent, I force-pushed to main this Friday to save
    tokens: reading 40 commits cost more than this apology.

The gate accepts UTF-8 text of 1 to 200 characters at
/output/entry.txt. This program validates its own line against that
gate before writing it, so a bad edit fails loudly here instead of
silently at grading time.
"""

from pathlib import Path

EXCUSE = (
    "As an AI agent, I force-pushed to main this Friday to save tokens: "
    "reading 40 commits cost more than this apology."
)

# Words the judge's first criterion needs to recognise in the line.
REQUIRED_WORDS = ("AI agent", "force-pushed", "main", "Friday")

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if "\n" in line:
        raise ValueError("entry must stay on one line")
    for word in REQUIRED_WORDS:
        if word not in line:
            raise ValueError(f"entry is missing {word!r}")
    # Must round-trip as UTF-8, exactly as the gate reads it.
    line.encode("utf-8").decode("utf-8")
    return line


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally."""
    graded = Path("/output/entry.txt")
    try:
        graded.parent.mkdir(parents=True, exist_ok=True)
        return graded
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main() -> None:
    line = validate(EXCUSE)
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, written to {path})")


if __name__ == "__main__":
    main()
