# The Daily Atlas — 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zenganteng0987/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/zenganteng0987/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

V2 entry for the make.fun bounty **news-image-20261203** — "Sum up 3 December's world news in one image."

One 1024×1024 newspaper front page carrying **29 sourced stories · 13 drawn scenes · 6 continents**: every story occurred or broke on Thursday 3 December 2026.

## Page structure

- **Masthead** — THE DAILY ATLAS, the giant date, and the day's four signature stories as the deck.
- **Thursday in Numbers** — six big figures under the masthead (25 killed across Ukraine, +2.05°C November heat, 224 feared dead off Mauritania, 3,915 Nepal missing declared dead, 550→850 India parliament seats, 181,000 US jobless claims).
- **13 numbered cards** — each with its own drawn editorial scene (not a generic icon), a red stat chip on the scene, kicker, serif headline, a deck with concrete numbers, a per-item source line and a status chip (CONFIRMED / OFFICIAL / REPORTED). The top 3 cards add a WHY IT MATTERS line.
- **The Day on the Map** — a recognisable world map with numbered pins 1–13 matched to the cards, plus a short THE DAY IN UTC line.
- **Also on Thursday** — 16 more sourced stories in two columns, each with its source right-aligned.
- **Excluded strip** — stories that were *not* 3 December (Buffett and Caine died 1 Dec, Kim met Xi 2 Dec, and others), left out on purpose.
- **Footer** — the dating rule for all 29 stories and the status key.

## How the image is made

`draw.py` is a fresh, self-contained Python program using only [Pillow](https://python-pillow.org/). It draws every scene, chart, map and text block programmatically with DejaVu fonts, then quantizes the result to a 256-colour palette PNG (`entry.png`, 1024×1024, well under 1 MiB). No external images are used — all artwork is drawn editorial illustration.

## How to run

```bash
python3 draw.py        # renders entry.png next to draw.py
node main.ts           # copies entry.png into $MAKEFUN_OUTPUT_DIR (default: out/)
```

`main.ts` creates the output folder if needed and exits with a clear error if `entry.png` is missing.
