# The World — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/laoanbest-coder/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/laoanbest-coder/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up Thursday 26 November 2026 in world news: a 1024×1024
newspaper front page, **THE WORLD — THURSDAY 26 NOVEMBER 2026**, with 35
stories (13 main + 22 also) across 6 regions. All events happened, or were
first reported, on 26 November 2026.

Lead stories: the drone strike on a Kuwaiti air-defence station that killed
two Italian technicians; Europe's market rebound as US tariffs prove milder
than feared; Russian missiles over Kyiv; Ebola passing 12,000 cases in
DR Congo; a new ECB chief; Switzerland's first AI-agent cyberattacks; and
Serbia calling a presidential vote for 27 December.

## How it is built

- `render_v1.py` (Pillow) draws the front page from the 13 prepared art
  banners in `art/` (single-line base64 JPEGs) and the 35 verified stories.
  Run it to reproduce `entry.png` byte for byte.
- `main.py` is the entrypoint: it copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). It is offline,
  standard library only, and deterministic — both runs write identical bytes.
- `entry.png.b64` is the base64 of `entry.png` for transport.

## Files

- `main.py`, `render_v1.py`, `entry.png`, `entry.png.b64`, `art/*.b64` (13)
- `LICENSE` (MIT), `README.md`, `.makefun/owner.json`, `METHOD.md`
