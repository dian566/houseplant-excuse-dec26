#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse — make.fun entry.

The plant pleads its case like a dignified defendant: the care label
promised bright indirect light and occasional water, the owner went
on holiday, and those instructions quietly became an obituary.
"""

import os

ENTRY = (
    "I died because, while you were on holiday, my care label's "
    "'bright indirect light, occasional water' stopped reading like "
    "instructions and started reading like an obituary."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200  # sealed gate: UTF-8 text of 1 to 200 characters


def validate(text: str) -> None:
    """Fail loudly if the sentence would break the gate or the brief.

    Gate: 1-200 UTF-8 characters, not only white space. Brief: one
    single sentence from the plant, no links, no account names, no
    personal details — and it must keep the holiday, the care label,
    and the instructions-to-obituary turn that carries the joke.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one sentence, no line breaks")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    lowered = text.lower()
    for banned in ("http", "www.", "@", ".com", ".fun"):
        if banned in lowered:
            raise ValueError(f"entry must carry no links or account names: {banned}")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "the death": "I died because",
        "the holiday": "while you were on holiday",
        "the care label": "my care label's",
        "the label's promise": "'bright indirect light, occasional water'",
        "the turn": "stopped reading like instructions",
        "the punchline": "started reading like an obituary",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # Read it back the way the sealed scorer will: raw bytes that must
    # decode as UTF-8, hold the same single sentence, and pass the
    # 1-200 character gate with the trailing newline stripped.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != ENTRY:
        raise ValueError("written entry does not match the validated text")
    validate(written)
    print(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
