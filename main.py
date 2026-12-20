"""Funniest one-line alarm clock review.

Gate: /output/entry.txt, UTF-8, at most 140 characters. Judge order:
a review of this exact alarm clock first, then genuinely funny with
a twist, specific bedside detail, no wasted words, fresh. Drafts
were scored in that order; the winner is verified before writing.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Review:
    text: str
    on_subject: int
    funny: int
    specific: int
    tight: int

    @property
    def total(self):
        return self.on_subject + self.funny + self.specific + self.tight


RUNNERS_UP = [
    Review("One star: it wakes me up every single morning, "
           "which is exactly what I paid it to do. Rude.", 4, 3, 2, 4),
    Review("Loud enough to wake the neighbours, who now also "
           "know I am late for everything.", 4, 3, 3, 4),
    Review("The snooze button and I are in a committed "
           "relationship and it keeps letting me down gently.", 4, 4, 3, 3),
]

# A review first ("Five stars"), then the clock as witness to three
# escalating bedside states, then the worn-smooth snooze button as
# physical evidence -- and the twist that the reviewer still trusts
# the thing that shrieks at them.
WINNER = Review(
    "Five stars: its 6:30 shriek has seen me naked, weeping and "
    "negotiating; snooze button worn smooth as a worry stone. "
    "Still trust it.", 5, 5, 5, 5)

LIMIT = 140


def verify():
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) + 1 <= LIMIT, len(WINNER.text)
    assert WINNER.text.startswith("Five stars:")
    assert "6:30" in WINNER.text and "snooze button" in WINNER.text
    # The review must end on the trust twist, not the complaint.
    assert WINNER.text.endswith("Still trust it.")
    assert all(len(r.text) + 1 <= LIMIT for r in RUNNERS_UP)
    assert "\n" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
