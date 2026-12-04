"""The One-Sentence Office Joke-Off.

Writes one original one-sentence office joke to entry.txt.
Standard library only.
"""

import os

JOKE = (
    "HR said our open-door policy means I can raise any concern, "
    "as long as I do it quietly, in writing, and never again."
)


def output_path():
    """Return the path of the entry file the grader reads."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def validate(text):
    """Check the joke meets the gate: 1-199 chars, one sentence."""
    stripped = text.strip()
    if not 1 <= len(stripped) <= 199:
        raise ValueError("joke must be 1-199 characters, got %d" % len(stripped))
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("joke must be exactly one sentence")
    return stripped


def main():
    text = validate(JOKE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
