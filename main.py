"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

TEXT = (
    "Dear Management, I claim constructive dismissal and resign: "
    "every door closed, my bowl visibly empty, and my 6 a.m. "
    "grievances dismissed as yowling."
)


def main() -> None:
    assert "\n" not in TEXT, "entry must be one line"
    assert 1 <= len(TEXT) <= 200, "entry must fit the 1-200 character gate"
    assert len(TEXT.split()) <= 25, "entry must be at most 25 words"
    assert TEXT.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
