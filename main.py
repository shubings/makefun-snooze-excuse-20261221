"""One-line excuse for hitting snooze, addressed to the alarm.

Joke construction: instead of begging for sleep in the abstract, the
speaker pleads to finish a very specific dream task — explaining
lateness to the boss. The twist is that waking up does not cancel the
awkward conversation, it merely moves it from dream to real life, so
five more minutes is framed as the cheaper venue for the same meeting.
The alarm is treated as a negotiator who can grant a short extension.
"""

import os

LIMIT = 200

ENTRY = (
    "Please, five more minutes — in my dream I was finally explaining "
    "to my boss why I'm late, and if I wake up now I'll have to do it for real."
)


def output_path():
    """Return where entry.txt belongs in this environment."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return os.path.join(chosen, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def validate_entry(text):
    """Revision pass: reject blank or padded text before writing."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no padding")
    if len(text.split()) < 3:
        raise ValueError("entry is too short to land as a joke")
    return text


def main():
    validate_entry(ENTRY)
    assert 0 < len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars exceeds limit {LIMIT}"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    destination = output_path()
    os.makedirs(os.path.dirname(os.path.abspath(destination)), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as outfile:
        outfile.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
