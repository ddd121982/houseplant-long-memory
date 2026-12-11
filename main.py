"""The Houseplant's Long Memory.

One line, 1 to 200 characters: the note a neglected houseplant leaves for
the person who forgot to water it. Polite on the surface, cutting
underneath, with one concrete detail: drooping leaves, a fortnight —
and no explanation of the joke.
"""

import os

MESSAGE = (
    "Lovely of you to remember me — my leaves have only been drooping "
    "for a fortnight, no rush at all."
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-200 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"message must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
