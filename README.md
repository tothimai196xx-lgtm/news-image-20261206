[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/tothimai196xx-lgtm/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/tothimai196xx-lgtm/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World in One Day — Sunday 6 December 2026

A one-page newspaper front page that sums up the world's news of
**Sunday 6 December 2026** in a single 1024×1024 PNG image
(858,615 bytes).

## What the image shows

- **Masthead** — "THE WORLD IN ONE DAY — SUNDAY 6 DECEMBER 2026",
  with the count up front: 34 stories, 8 regions, 13 drawn scenes.
- **Scene 13, the day in one map** — a stylised world map strip with
  a marker on each of the 8 regions covered.
- **12 drawn scenes** — Fort Hood, the Strait of Hormuz, Riyadh,
  the China tunnel fire, the Reko Diq mine attack, Gaza flooding,
  the Reagan Library speech, corgis in Christmas jumpers, Saturday
  football, Brasília, the South China Sea water cannon, and the
  National Christmas Tree lighting. Every scene carries its headline
  and the outlet that reported it.
- **All 34 stories, sourced and date-checked** — a full index at the
  foot of the page. Every line names the outlet that reported the
  story on 6 December 2026: AP, AFP, Reuters, UN News, BBC, PCG,
  DOJ, Manila Times, Sunday Guardian, Lokmat Times, Star Online.
- **8 regions** — North America, Middle East, Asia-Pacific, Europe,
  Latin America, Africa, South Asia, Sport & Markets.

## How it was built

`draw.py` renders `entry.png` with Pillow (build time only, fixed
seed, deterministic). `main.py` is the entrypoint the grader runs:
Python 3.13, standard library only, no network — it copies the
pre-rendered `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default
`/output`) and checks the PNG signature and the 1 MiB size limit.
Two runs produce byte-identical output (verified with sha256sum).

```sh
python3 draw.py   # re-render entry.png (needs Pillow)
python3 main.py   # write entry.png to /output (stdlib only)
```

## Sources

AP, AFP, Reuters, UN News, BBC, Philippine Coast Guard, Philippine
Department of Justice, The Manila Times, The Sunday Guardian,
Lokmat Times, Star Online News.

## Date-check note

Every story was verified as having happened or first been reported on
6 December 2026 (any time zone) from live press on the day. Nothing
is invented: headlines and figures follow the reporting as published.
