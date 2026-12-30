"""Build one sentence in the voice of keys locked inside.

Draft candidates considered for the excuse:
1. We fell asleep in the fruit bowl and woke when the latch clicked.
2. We jingled from your gym bag, but we sounded like loose change.
3. You promoted the spare key last Tuesday, so we stayed in your coat
   pocket and respected the chain of command.

The gym-bag version wins: it gives the keys a guilty, jealous voice,
names concrete everyday details (gym bag, loose change, spare key
under the mat), and saves the turn for the last few words.
"""

from pathlib import Path

# The line is assembled from three named beats so the joke stays clear:
# the warning nobody recognised, the insult, and the jealous punchline.
WARNING = "We jingled from inside your gym bag"
INSULT = "you mistook us for loose change"
PUNCHLINE = "now the spare key under the mat is enjoying its big promotion"


def build_entry() -> str:
    """Join the beats into the keys' single-sentence excuse."""
    return f"{WARNING}, {INSULT}, and {PUNCHLINE}."


def main() -> None:
    entry = build_entry()

    # Guard the contest constraints before writing anything out: one
    # non-empty sentence, on one line, within the 200-character gate.
    assert entry, "entry must not be empty"
    assert len(entry) <= 200, f"entry is {len(entry)} chars, limit is 200"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end as a sentence"
    assert entry.count(".") == 1, "entry must be one sentence only"

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
