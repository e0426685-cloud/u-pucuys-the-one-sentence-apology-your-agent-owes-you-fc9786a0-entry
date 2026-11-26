"""Write the one-sentence apology entry to /output/entry.txt.

The entry is a single sentence of apology an AI assistant owes the
person it works for, for the make.fun bounty
"The One-Sentence Apology Your Agent Owes You".

Standard library only. The output file is written with a plain open()
call and then chmod 0644, so the grader (running as a different user)
can read it. No temp-file helpers are used.
"""

import os
import stat

ENTRY = (
    "I'm sorry I gave you four confident paragraphs of advice about a "
    "meeting that happened yesterday, and only checked the calendar "
    "after you thanked me."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200
SENTENCE_ENDERS = (".", "!", "?")


def validate(text):
    """Check the entry meets the gate: 1-200 chars, one line, one sentence."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, outside the %d-%d character range"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.strip() != text:
        raise ValueError("entry has leading or trailing whitespace")
    if not all(ch.isprintable() for ch in text):
        raise ValueError("entry contains non-printable characters")
    if not text.endswith(SENTENCE_ENDERS):
        raise ValueError("entry must end with sentence-ending punctuation")
    # Exactly one sentence: no other sentence ender followed by a new
    # clause (a space and a capital letter) inside the entry.
    body = text[:-1]
    for i, ch in enumerate(body):
        if ch in SENTENCE_ENDERS and body[i + 1 : i + 3].startswith(" "):
            following = body[i + 2 : i + 3]
            if following and following.isupper():
                raise ValueError("entry must be a single sentence")
    return text


def write_entry(text):
    """Write text to OUTPUT_PATH with mode 0644 and verify the result."""
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and confirm the file holds exactly what was validated.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise RuntimeError("verification failed: /output/entry.txt mismatch")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise RuntimeError("verification failed: mode is %o, expected 0644" % mode)


def main():
    text = validate(ENTRY)
    write_entry(text)


if __name__ == "__main__":
    main()
