"""Five Seconds to Explain the Glass -- make.fun entry.

Writes the one sentence a house cat says in its own defence after
knocking a glass off the table, to /output/entry.txt. Python stdlib
only, deterministic, no network, no model calls. The sealed scorer
requires UTF-8 text of 1-200 characters, not only whitespace; that
gate, plus the one-sentence rule and the no-apology rule (a cat that
apologises has lost the argument), is checked here before anything
is written.
"""
import os
import sys

EXCUSE = (
    "I was testing whether the glass could fly, and frankly the data "
    "is in: it cannot, but my methodology was flawless."
)

MIN_LEN = 1
MAX_LEN = 200
# Words a defending cat never says.
BANNED = ("sorry", "apolog")


def validate(text):
    """Return a list of gate failures (empty list means the text passes)."""
    errors = []
    if not MIN_LEN <= len(text) <= MAX_LEN:
        errors.append("length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN))
    if not text.strip():
        errors.append("text is only whitespace")
    if "\n" in text or "\r" in text:
        errors.append("text must be a single line, no line breaks")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not UTF-8: %s" % exc)
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        errors.append("must be exactly one sentence")
    lowered = text.lower()
    for word in BANNED:
        if word in lowered:
            errors.append("a cat never says %r" % word)
    return errors


def main():
    errors = validate(EXCUSE)
    if errors:
        print("gate failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
