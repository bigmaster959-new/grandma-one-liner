"""Grandma's funniest one-line text, in at most 120 characters.

The line stacks three grandma priorities in one breath -- food is
ready, family news outranks everything, and a gentle guilt trip
about phone calls -- and opens with her triumph over the phone
itself.  The warmth carries the sting: she has mastered texting
faster than her grandchild has mastered calling, and she knows it.
At 113 characters it reads in a single glance, like a real text.
"""

from pathlib import Path

# The greeting plus her new skill: the whole joke's setup, and the
# reason this message exists at all.
GREETING = "Hi darling, I learned to text!"

# Two bulletins in grandma's order of importance: soup first,
# then the cousin's engagement, both delivered without ceremony.
BULLETINS = "Soup's ready, your cousin's engaged"

# The closing jab is affectionate rather than scolding -- she is
# not angry, she is simply winning at communication now.
JAB = "and this is still easier than you calling me"


def assemble_entry():
    """Join greeting, bulletins and jab into one text message."""
    parts = [GREETING, BULLETINS, JAB]
    for part in parts:
        if not part or part != part.strip():
            raise ValueError(f"part is empty or padded: {part!r}")
    return " ".join([parts[0], ", ".join(parts[1:])]) + "."


def check_entry(text):
    """Refuse anything that is not one clean line inside 120 chars."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} chars, limit is 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry spacing must be clean single spaces")
    if not text.startswith("Hi darling"):
        raise ValueError("entry must open in grandma's voice")
    if not text.endswith("calling me."):
        raise ValueError("entry must end on the gentle jab")
    return text


def main():
    entry = check_entry(assemble_entry())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


raise SystemExit(main())
