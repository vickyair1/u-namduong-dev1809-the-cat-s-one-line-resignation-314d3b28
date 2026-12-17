"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

TEXT = (
    "Dear Management, I claim constructive dismissal and resign: "
    "every door closed, my bowl visibly empty, and my 6 a.m. "
    "grievances dismissed as yowling."
)


def check_gate(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "no leading/trailing whitespace or newline"
    assert 1 <= len(text) <= 200, "entry must fit the 1-200 character gate"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert text.strip(), "entry must not be only white space"
    assert len(text.encode("utf-8")) == len(text), "entry must be plain ASCII"


def main() -> None:
    check_gate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
