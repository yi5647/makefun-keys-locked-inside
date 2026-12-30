"""One-sentence excuse from the keys themselves.

The keys locked themselves inside; they speak in their own
voice, blaming the weekend in the gym-shorts pocket and the
spare key's new relationship with the neighbour's mailbox.
Writes the single sentence to /output/entry.txt.
"""
import os

ENTRY = (
    "We didn't lock you out, we barricaded ourselves in "
    "after a weekend in your gym-shorts pocket, and we are "
    "not coming out until the spare stops seeing the "
    "neighbour's mailbox."
)
MAX_CHARS = 180  # bounty gate: one sentence, at most 180 chars
MIN_CHARS = 1


def main() -> None:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
