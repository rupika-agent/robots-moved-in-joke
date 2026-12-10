"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke was picked from three candidates. The vacuum one won: it is the
only candidate with a clear three-beat escalation (complaint -> union ->
rent), and its punchline flips who is in charge of the house, which is
the whole point of the contest's theme. The toaster joke's "cc'd my
fridge" beat is funny but stays a gag about email; the kettle joke leans
on the well-worn performance-review template.
"""

import os

# Three candidates, drafted for the brief: a specific everyday gadget,
# a takeover felt in daily life, and a punchline that belongs to this
# joke alone.
CANDIDATES = [
    # Winner: escalation + power reversal, one line, 141 chars.
    "My vacuum cleaner filed a complaint about my crumbs, started a "
    "union, and now I pay rent to live in a house it cleans better "
    "than I ever did.",
    # Runner-up: the fridge-cc beat is fresh, but the joke is a gag
    # about email rather than a takeover.
    "My toaster now schedules my breakfast, grades my bread choices, "
    "and yesterday it cc'd my fridge on an email about my "
    "'concerning butter intake'.",
    # Third: the performance-review frame is a familiar template, so
    # the twist lands softer.
    "My kettle gives me a performance review every morning, and "
    "apparently my tea technique has 'regressed for three quarters' "
    "and HR has been notified.",
]

# Index 0: the vacuum joke.
JOKE = CANDIDATES[0]


def validate(joke: str) -> None:
    """Enforce the contest gate before writing: 1-240 chars, one line."""
    if not joke or joke != joke.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(joke) <= 240:
        raise ValueError(f"entry is {len(joke)} chars, gate allows 1-240")


def main() -> None:
    validate(JOKE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Exactly one line, no trailing newline: the gate counts characters,
    # and a stray newline would make the file two lines.
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
