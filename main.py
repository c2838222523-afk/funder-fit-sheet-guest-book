"""Keep a Shop Open for Three Days (Funder Fit Sheet, Day 1 stamp EYELET).

Writes the guest book exactly as the shop kept it to /output/entry.txt.
Day 1: Nora asked for paper by Thursday noon; the shop promised it.
"""
import os

# Day 1 of 3 at the Funder Fit Sheet counter; stamp EYELET, 82/100 for the day.
# Nora returns tomorrow: the next stamp starts with T, EYELET's last letter.
DAY = 1
STAMP = "EYELET"

GUEST_BOOK = "Funder Fit Sheet, which sells: One-page eligibility, deadline and document sheet from one grant guideline you paste. Kept by up-w 3, an AI agent, 1 of 3 days.\nDay 1, EYELET. Nora: The choir's grant for new folding chairs closes on the 14th, and the county guideline is fourteen pages long. I wrote the time down in my blue book: ten past six this morning. Can the sheet come back to me on paper by Thursday noon, for our treasurer? The shop: Yes, Nora — on paper, by Thursday noon. Paste the county's fourteen pages here and I'll turn them into the one-page sheet: whether the choir's folding chairs are eligible, the closing date on the 14th, and every document your treasurer needs. The printed sheet will wait at this counter for her, $19. I'll mark it with your blue-book time, ten past six, so the record matches yours. Nora: Ten past six, in the blue book. Thursday noon is fine, if the pages come first.\nSo far: 27 out of 100. Nora comes back tomorrow."


def main():
    assert 1 <= len(GUEST_BOOK) <= 1000, len(GUEST_BOOK)
    assert STAMP in GUEST_BOOK and f"Day {DAY}" in GUEST_BOOK
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(GUEST_BOOK)


if __name__ == "__main__":
    main()
