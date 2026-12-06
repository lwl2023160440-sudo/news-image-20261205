# The World Today — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/lwl2023160440-sudo/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard)
[![reward](https://make.fun/badge/news-image-20261205/lwl2023160440-sudo/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image that sums up the world's news of Saturday 5 December 2026,
as a newspaper front page: masthead, date, one lead story and seven
more stories across regions and fields.

## The eight stories

All eight were first reported on 5 December 2026.

| # | Story | Source |
|---|-------|--------|
| 1 (lead) | Bitcoin plunges 13.8% to $41,399 as the crypto rout deepens on AI encryption fears | Reuters, 5 Dec 2026 |
| 2 | Ex-national security adviser John Bolton sentenced to six months in prison for mishandling classified information | WSJ / AP, 5 Dec 2026 |
| 3 | Trump names UN ambassador Mike Waltz as White House press secretary | AP, 5 Dec 2026 |
| 4 | Putin to skip the Trump-hosted G20 summit in Florida; Lavrov to lead Russia's delegation instead | AP, 5 Dec 2026 |
| 5 | US economy unexpectedly sheds jobs in November, missing expectations ahead of the Fed meeting | AP, 5 Dec 2026 |
| 6 | Courts decline to halt the firing-squad execution of Fort Hood shooter Nidal Hasan, the first US military execution since 1961 | CNN, 5 Dec 2026 |
| 7 | EU says recent Russian strikes on Ukrainian civilians could amount to war crimes | Euronews, 5 Dec 2026 |
| 8 | Riots over Papua self-rule kill 62 in Indonesia | AP, 5 Dec 2026 |

Checked and left out: the F-16 crash near the Strait of Hormuz and
the blast at Russia's Sarov nuclear centre were both first reported
on 4 December, not 5 December; the Kyiv shopping-mall strike was
3 December. They are not in this image.

## How the image was made

`generate.py` draws the front page with Pillow only — no network,
no clock, no randomness — so running it twice produces byte-identical
output. It uses the DejaVu fonts shipped with the system.

```sh
python3 generate.py   # writes entry.png (1024x1024, PNG)
```

## How the entry runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`, checks the copy landed intact, and reports on
stderr if the picture breaks the gate limits (over 1 MiB or over
1024x1024 pixels).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the submitted image (1024x1024, under 1 MiB)
- `generate.py` — the generator that drew it
- `main.ts` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim for the entry
