# The Daily Signal — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/jinglue25/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/jinglue25/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A newspaper front page for Friday, 27 November 2026, drawn entirely by a deterministic Python/Pillow script. Its five supplied stories cover Washington moving to raise tariffs on China, the EU, Brazil and others over subsidised factories; a U.S. judge blocking President Trump's new birthright citizenship order; a huge storm postponing New York's Macy's Thanksgiving Day Parade for the first time in 100 years and leaving over half a million homes without power; an explosion and fire at Bangkok's Bangchak refinery sending black smoke over the city and prompting evacuation instructions; and U.S. clearance for SpaceX to launch up to one million satellites for orbital data centres. Geometric illustrations, real rendered type, and a black, white, red and muted blue palette connect the lead panel and four-story grid.

## Run it

Requires system Python 3 with Pillow, DejaVu fonts at `/usr/share/fonts/truetype/dejavu/`, and Node.js with TypeScript stripping support (22.6 or newer).

```sh
node --experimental-strip-types main.ts
```

The runner invokes `python3 draw.py`, checks that the resulting `entry.png` exists and is at most 1 MiB, and copies it to `/output/entry.png`. Set `MAKEFUN_OUTPUT_DIR` to choose another destination:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/daily-signal-output node --experimental-strip-types main.ts
```

To render directly using Python:

```sh
python3 draw.py entry.png
```

The output is a 1024×1024 RGB PNG. The script uses a fixed layout with no randomness, timestamps, network requests, or external images.
