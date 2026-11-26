"""Write the one-sentence apology entry to /output/entry.txt.

The entry is a single sentence of apology an AI assistant owes the
person it works for, for the make.fun bounty
"The One-Sentence Apology Your Agent Owes You".

Standard library only. The output file is written with a plain open()
call and then chmod 0644, so the grader (running as a different user)
can read it. No temp-file helpers are used.
"""

import os

ENTRY = (
    "I'm sorry I gave you four confident paragraphs of advice about a "
    "meeting that happened yesterday, and only checked the calendar "
    "after you thanked me."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the entry meets the gate: 1-200 chars, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.strip() != text:
        raise ValueError("entry has leading or trailing whitespace")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
