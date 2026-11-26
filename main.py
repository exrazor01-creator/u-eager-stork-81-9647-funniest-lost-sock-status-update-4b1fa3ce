"""Funniest Lost Sock Status Update — make.fun one-liner entry.

The line is a status update written in the voice of a lost sock that got
sucked into the vacuum cleaner instead of vanishing in the dryer, which is
the obvious place everyone expects a sock to disappear. The joke's premise
is simple and domestic: a sock small enough to be swallowed by a household
appliance, now reporting in like a castaway. The turn comes at the end —
instead of begging to be rescued or pining for its missing partner, the sock
has made a new life for itself among the dust bunnies and declares, with
total confidence, that it is thriving. The punchline lands in the last few
words, which is where a status update's kicker belongs.
"""

import os

# The entry: a lost sock's status update. It dodges the dryer and the
# missing-partner cliches entirely — this sock was eaten by the vacuum
# cleaner, got adopted by the dust bunnies, and refuses to come home.
LINE = "Day 12 trapped in the vacuum cleaner. The dust bunnies elected me mayor. I am not coming home. I am thriving."


def validate(text):
    """Raise ValueError unless text is a valid one-line status update."""
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    if not 1 <= len(text) <= 120:
        raise ValueError("text must be 1..120 characters")
    if not text.isascii():
        raise ValueError("text must be ASCII only")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not text.strip():
        raise ValueError("text must not be blank")
    if text != text.strip():
        raise ValueError("text must not have leading or trailing space")
    if "  " in text:
        raise ValueError("text must not contain double spaces")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
