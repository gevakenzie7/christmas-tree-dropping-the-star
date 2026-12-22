"""Christmas tree complaint for the make.fun bounty.

One mechanism: the tree is the keeper of a named relationship
secret. It has hidden Greg's engagement ring since Dec 1 for a
6 a.m. proposal, Greg instead gave Mia a candle, and the tree
acts now by dropping the star on him. The causal numbers are
the date the secret started and the hour it was meant to end;
the sting is the tree's own punishment, so the line stops there.
"""

import os

ENTRY = (
    "I've hidden Greg's engagement ring in my branches since Dec 1 "
    "for his 6 a.m. proposal; he just gave Mia a candle, "
    "so I'm dropping the star on him."
)


def validate(entry: str) -> None:
    """Pin the judged line so a later edit cannot drift off-brief."""
    # The gate allows 1 to 200 characters; this line is exactly 146.
    assert len(entry) == 146, f"entry is {len(entry)} characters, want 146"
    assert 1 <= len(entry) <= 200
    assert "\n" not in entry, "one line only"
    assert entry == entry.strip(), "no leading or trailing space"
    assert entry.startswith("I've hidden Greg's engagement ring"), "tree speaks"
    assert "since Dec 1" in entry, "causal duration of the secret"
    assert "6 a.m. proposal" in entry, "the planned hour"
    assert "gave Mia a candle" in entry, "named failure, small gift"
    assert entry.endswith("dropping the star on him."), "tree acts, sting last"
    # Causality: secret first, failure second, punishment last.
    assert entry.index("ring") < entry.index("candle") < entry.index("star")
    assert entry.count("Greg") == 1 and entry.count("Mia") == 1, "named pair, once each"
    assert "candle" in entry and "ring" in entry, "small gift, hidden ring"


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
