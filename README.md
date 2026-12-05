# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/meluhian/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/meluhian/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Friday 4 December 2026 in one image: 33 dated stories across 6 continents — the F-16 downed over the Strait of Hormuz, Kyiv's day of mourning for 13 killed, the Papua riot toll reaching 62, the AI-stock rout from Seoul to New York, US payrolls down 6,000, and the RBI's surprise half-point hike to 6.00%.

The front page is drawn programmatically with Pillow (flat editorial illustrations, crisp text, no photos): a navy masthead, a numbers strip, a UTC timeline, 3 hero stories and 10 pictured stories with WHY IT MATTERS, a world map with pins, 20 more briefs, and a DATE CHECK footer listing the stories left out because they happened on 3 December or earlier.

## Run it

```sh
python3 main.py
```

`main.py` copies `entry.png` (1024x1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` (or `/output`), after checking the PNG magic, size and dimensions. No network, no randomness: the same input always produces the same output bytes.

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261204). Referral: https://make.fun/r/25ekr143</sub>
