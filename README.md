# The Daily Atlas — 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/zenganteng0987/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/zenganteng0987/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A dense newspaper front page summing up Thursday 3 December 2026 world
news in one image: **39 stories · 6 regions**.

- 12 main story cards, each with a drawn scene, a headline, a deck with
  concrete numbers, and a source label.
- A Story Locator world map marking all 12 main stories.
- A "The Day in UTC" strip, a "By the Numbers" strip, and a "Date Check"
  strip naming what was deliberately left out because it is not
  3 December news.
- An "Also" section with 27 more stories from 3 December.

## How it is made

`entry.png` (1024×1024) is drawn entirely by `draw.py` with Pillow — flat
shapes, DejaVu fonts, no external images and no image-generation tools.

## Run

```sh
node --experimental-strip-types main.ts
```

`main.ts` copies the `entry.png` sitting next to it into the output
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable
(default `out`), creating that directory if needed.
