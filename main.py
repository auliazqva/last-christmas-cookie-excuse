#!/usr/bin/env python3
"""Last Cookie Excuse: a one-line comedy bout.

Judge brief, in order: (1) it must work as an excuse for eating the
last Christmas cookie, (2) really funny on the first read through a
clear surprising turn, (3) original, not a stock line or a familiar
joke with a cookie swapped in, (4) short and well timed, punchline
last, nothing spare, (5) family-friendly plain English, no brands.
The judge has a low tolerance for cheap puns, so no pun candidates
survive scoring here at all.

Workshop: 15 candidates, each scored 0-10 on excuse, funny,
original and tight (family-friendly is a pass/fail gate every
candidate below passes). Stock excuses are penalised hard on
originality however serviceable they are: Santa ate it, the dog did
it, an elf took it, quality control, and the lonely cookie have all
been told at every Christmas table already, so they start near the
bottom and cannot win on tightness alone.

Playoff among the four non-stock leaders:
- Gingerbread witness protection vs. fair democratic split: the
  gingerbread man is the fresher picture, but "I panicked" is a
  weaker excuse than preventing nine relatives fighting over one
  cookie, so the split line takes that pair on criterion 1.
- Plate-washing hero vs. bathrobe Santa: the plate line is tight
  and shameless, but it could excuse eating anything; the bathrobe
  line only works for the cookie left out for Santa, so it wins on
  excuse and on Christmas-cookie logic.
- Final, democratic split vs. bathrobe Santa: the split line is
  clever, the bathrobe line is funnier on first read -- a concrete
  1 a.m. image and a shameless claim of office. Funny outranks
  original in the brief, so the bathrobe line wins.

Revision: the winning draft was "You said leave it for Santa;
nobody said Santa couldn't be me in a bathrobe at 1 a.m." It argues
a loophole instead of confessing, and "nobody said" spends words
before the picture arrives. Revised to state the setup plainly,
name the last cookie outright (criterion 1, no inference needed),
keep the bathrobe and the hour as the specific shameless details,
and move the turn to the final three words: "accepted the
position" claims Santa's job rather than apologising for the
cookie. The revised line is the one scored highest below and the
only line this program writes, to /output/entry.txt.
"""

import os

# (line, excuse, funny, original, tight)
CANDIDATES = [
    # Stock excuses: penalised hard on originality.
    ("Santa ate it. I saw the crumbs on his beard and everything.", 6, 3, 0, 7),
    ("The dog ate it, and he looks very sorry, which proves it.", 6, 3, 0, 7),
    ("An elf took it. They are small, fast, and above the law.", 6, 4, 1, 7),
    ("Quality control. Someone had to check the last one was safe.", 7, 3, 0, 7),
    ("It looked lonely on that plate, so I kept it company.", 5, 3, 1, 8),
    # Non-stock candidates.
    ("It had one sprinkle and a lopsided star; I ate it before Grandma saw her favourite fail.", 7, 6, 7, 6),
    ("Grandma counted twelve. I ate one so she could recount and feel sharp again.", 7, 6, 7, 8),
    ("I ate it to keep the dog innocent. He has a record; we cannot afford another trial.", 7, 7, 6, 7),
    ("The Advent calendar ended, so I promoted the last cookie to December 26.", 5, 6, 8, 8),
    ("It was shaped like a reindeer and stared like it knew what I did to the other eleven.", 6, 7, 7, 7),
    ("I ate it so the plate could finally be washed. Some of us care about this house.", 7, 7, 8, 8),
    ("The gingerbread man begged for witness protection after watching eleven cookies vanish. I panicked.", 7, 8, 9, 6),
    ("One cookie, nine relatives: I ate it to spare Christmas the horror of a fair democratic split.", 8, 7, 8, 7),
    ("It was the last one, so eating it was the only way to stop everyone asking who ate the last one.", 8, 7, 6, 6),
    ("You left the last cookie for Santa. I put on a bathrobe at 1 a.m. and accepted the position.", 9, 9, 8, 9),
]

WEIGHTS = (3, 3, 2, 2)  # excuse and funny first, per the brief


def gate_ok(line):
    """The sealed gate: UTF-8 text, 1 to 120 characters, one line."""
    if not 1 <= len(line) <= 120:
        return False
    if not line.strip() or line != line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    line.encode("utf-8").decode("utf-8")
    return True


def score(candidate):
    line, excuse, funny, original, tight = candidate
    if not gate_ok(line):
        return -1
    return sum(w * s for w, s in zip(WEIGHTS, (excuse, funny, original, tight)))


def rank_key(candidate):
    line, excuse, funny, _original, _tight = candidate
    return (score(candidate), excuse, funny, -len(line))


def main():
    assert len(CANDIDATES) == 15, "workshop must hold 15 candidates"
    assert all(gate_ok(c[0]) for c in CANDIDATES), "a candidate breaks the gate"
    ranked = sorted(CANDIDATES, key=rank_key, reverse=True)
    assert score(ranked[0]) > score(ranked[1]), "winner must win outright"
    line = ranked[0][0]
    assert gate_ok(line), "winning line failed the 1-120 character gate"
    assert 1 <= len(line) <= 120
    os.makedirs("/output", exist_ok=True)
    # Exactly the line: no trailing newline, nothing else judged.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
