# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Chenyuwa/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Chenyuwa/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A program that sums up 3 December 2026's world news in one 1024×1024 image: a newspaper-style page with a cover lead story, two medium stories and four compact stories, using public-domain photographs embedded as base64 in photos.py.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wvwe5r9v&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

## The image

`main.py` (Python 3, Pillow only) renders a 1024×1024 editorial news page and writes it to `output/entry.png`. No network access, no clock, no randomness: all news text is hard-coded in `main.py`, the photographs are embedded as base64 in `photos.py`, and Pillow writes no timestamps into the PNG, so two runs write identical bytes.

Verification (2026-12-03, local run, v4): ran twice, byte-identical. SHA-256: `504ce3d89ba0e37e07638e09332e6545763c79a2ebc40d853588ef15db96eb71`. Size: 653,872 bytes (limit 1 MiB), dimensions 1024×1024.

## The seven stories

All seven were reported on Thursday 3 December 2026 and cross-checked against at least two independent sources. Nothing is invented and nothing is from after 3 December. A daily paper reports the previous day's events, so a few items happened on 1–2 December and were confirmed/reported on 3 December.

1. Russian strikes kill at least 24 across Ukraine; German embassy in Kyiv damaged — AFP via CNA, BBC
2. Warren Buffett dies at 96 — WSJ, CNN
3. Xi meets Kim in Beijing on first state visit — Kyodo News
4. Rubio warns war could spread into NATO territory — Reuters
5. 224 die as migrant boat capsizes off Mauritania — BBC, Vatican News
6. November: first month 2°C above pre-industrial levels — Copernicus via Washington Post
7. China extends 30-day visa-free entry to 2028 — Beijing Municipal Government / Ministry of Foreign Affairs

## Photos

All seven photographs are from Wikimedia Commons and are public domain or CC0 (representative photos on each story's theme, not photos of the events themselves — the Commons library has no freely licensed photo of the 3 December events themselves). Sources are listed in the original build notes; the photos are embedded in `photos.py` so the program needs no network at run time.
