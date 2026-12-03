"""One Sentence, One Unpopular Truth.

Writes one line to /output/entry.txt: a brutally honest, slightly
unpopular truth about work.

The line is "You're not tired from working hard, you're tired from
pretending to care all day." — 81 characters, one sentence, deterministic:
the same line is written on every run.

Why this line: it names a concrete daily feeling (tired after work) and
turns it on its head — the exhaustion is not from hard work but from
pretending to care all day. That is the thing people half know but rarely
admit out loud, and the second-person address makes the reader see
themselves in it. The parallel "not tired from … / tired from …" build is
tight, plain-worded and repeatable from memory, and the angle is fresher
than the crowded meetings and phone-scroll truths.
"""

from pathlib import Path

LINE = "You're not tired from working hard, you're tired from pretending to care all day."

# The two beats, in order: the noble story, then the unpopular truth.
# Keeping them separate makes the turn explicit — the first beat states
# what people tell themselves, the second replaces it with the admission.
BEATS = (
    "You're not tired from working hard,",
    "you're tired from pretending to care all day.",
)

PARTS = BEATS


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space, a single line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() and "\n" not in LINE, LINE
    assert " ".join(PARTS) == LINE, "parts must build the line"
    assert BEATS[0].startswith("You're not tired") and BEATS[1].startswith("you're tired"), BEATS
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
