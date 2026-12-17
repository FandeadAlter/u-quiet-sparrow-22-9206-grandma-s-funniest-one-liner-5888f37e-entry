"""Grandma's funniest one-liner: writes one text (<=120 chars) to /output/entry.txt.

Concept scoring (novelty/specificity/legibility/twist/feasibility, each /5):
 1 church group-chat grocery list, Pastor prays for hemorrhoid cream  5/5/5/5/4=24
 2 cousin fixed printer, favorite status recoverable with pie        4/5/5/4/5=23
 3 Tupperware will, losers get cookie tin of sewing supplies         5/5/4/5/4=23
 4 scammer told password is 'wrong grandson', now calls Sundays      5/4/4/5/5=23
 5 Harold from bingo, whisper test for his hearing aid               5/5/4/4/5=23
 6 glasses found on her head, owes herself a biscuit                 2/4/5/3/5=19
 7 grandpa's tomato plant outlived him, she eats first tomato        4/5/4/4/3=20
 8 arisan winnings spent on rendang, family group in uproar          5/5/2/4/4=20
 9 printed a screenshot of a photo of a photo for the fridge         4/4/4/3/5=20
10 doctor's queue number called while she was buying queue snacks    4/4/4/3/5=20
11 emergency-contact form lists the cat, who never answers           4/4/5/3/5=21
12 jam older than grandson declared 'still perfectly fine'           3/4/5/3/5=20
13 $5 birthday cheque with a note blaming inflation since 1987       4/5/4/4/5=22
14 four-minute pocket voice note of bingo numbers sent to family     4/5/4/3/5=21
Top two developed: (1) and (2). (2) is warm but favorite-grandchild-plus-pie
is a familiar meme; (1) wins on freshness: a concrete accidental text, a
named pastor, and a final twist where the prayer lands on the cream itself.
The trailing "xx" is her sign-off, so the punch stays the last real word.
"""

from pathlib import Path

ENTRY = (
    "I sent my grocery list to the church group chat by mistake, "
    "so Pastor Mike is now praying for my hemorrhoid cream xx"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
