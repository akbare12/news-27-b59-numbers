[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b59-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b59-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

# Friday 27 November 2026 — The World in One Day

One front page summing up Friday 27 November 2026: **37 stories, 5 regions**.

## The three biggest stories

1. **155 drones hit Ukraine overnight** — Russia fired 155 drones, including 83 jet-powered Shaheds; defences downed 110, 27 sites hit, 1 killed in Zaporizhzhia; power and rail hit in 9 regions. (Kyiv Post)
2. **EU summit fails: no budget, no €45bn loan** — after 12+ hours in Brussels, leaders failed to agree the 2028–2034 budget or a €45bn Ukraine loan; 24 of 27 backed it, 3 refused. (AP)
3. **Zelenskyy: calling Putin a friend is like befriending Hitler** — President Zelenskyy told the BBC that President Trump calling President Putin a friend is like treating Hitler as a friend in WWII. (BBC)

Also on the page: New Zealand hung at 65–65 (official count, 01:00 UTC / 14:00 NZDT — "No bloc reaches 66 — Opportunity (7) decides who governs"), China stocks +4.2%, Brent $97.71 on Hormuz tension, Congo Ebola past 12,000 cases, the Mecca joint defence pact, a Thanksgiving storm cutting power to ~1 million, and 22 more briefs — each with its source and a HOW SURE badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM). The day's only verified UTC stamp is the 01:00 NZ official count.

A red-border DATE CHECK box lists stories left out on purpose because they happened on earlier days (COP31 no deal 22 Nov, Macy's parade delay, Trump tariffs, Houthi Ras Tanura, SpaceX Starmind, Shenzhou-24, Cairo tanker — all 25 Nov) and what had not happened yet (NZ coalition outcome, the EU budget decision at the 17–18 Dec summit).

## How it is built

- `gen.py` renders `entry.png` (1024×1024, 201,725 bytes) at build time with PIL: drawn scenes, not photographs.
- `main.py` is standard-library only (os + shutil) and copies `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644, verifying the copy by size.
- `entry.png` is the image; `main.py` never draws or downloads anything.

## Sources

Kyiv Post · AP · BBC · RNZ · Reuters · AFP · Brief Daily · IISS · Electoral Commission NZ.

## Licence

MIT — see LICENSE.
