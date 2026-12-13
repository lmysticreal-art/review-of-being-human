"""Funniest One-Line Review of Being Human — make.fun entry.

Writes one single-sentence product review of being a human to
/output/entry.txt. Deterministic: no randomness, no network, no clock.
The same review is written on every run.
"""

import os

MESSAGE = (
    "18 years of tutorial, no save points, and my brain still replays "
    "something stupid I said in 2011 \u2014 2 stars."
)


def check_message(text: str) -> None:
    """Fail loudly instead of writing a review that breaks the gate:
    one sentence, at most 25 words, 1 to 180 characters, and closing
    with a star rating that is part of the joke."""
    words = text.split()
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("review must be exactly one sentence")
    if len(words) > 25:
        raise ValueError("review must be at most 25 words")
    if not 1 <= len(text) <= 180:
        raise ValueError("review must be 1 to 180 characters")
    if "star" not in words[-1]:
        raise ValueError("review must close with a star rating")


def main() -> None:
    check_message(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
