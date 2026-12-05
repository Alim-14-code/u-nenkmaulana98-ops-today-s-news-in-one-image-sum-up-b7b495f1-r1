[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Alim-14-code/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1-r1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Alim-14-code/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1-r1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# Today's News in One Image — Sunday 6 December 2026

A program that writes one newspaper-style PNG page (`/output/entry.png`, 1024×1024, under 1 MiB) summing up the world news of Sunday 6 December 2026.

## The page

- **35 dated stories** across **10 regions** and **14 fields**, every one sourced and dated 6 December 2026
- **3 lead stories**: the Fort Hood firing-squad execution of Nidal Hasan (first U.S. military execution since 1961), the Fujian tunnel fire that killed 26, and the Reko Diq mine attack in Pakistan (8 hostages killed)
- **20 mid cards + 12 briefs**: Gambia's marble-ballot election, the Saudi–Houthi escalation, the U.S. F-16 down in the Strait of Hormuz, Nvidia's near-8% drop, Hadjar's first F1 pole, Man City held 1–1 at Brentford, and more
- **UTC timeline**, a schematic world map with numbered pins, and a **DATE CHECK — EXCLUDED** box listing big earlier-day stories deliberately left out (China satellite test, Nvidia 10-Q delay, Kim–Xi talks, DR Congo, Spain election)
- Every story tagged **CONFIRMED / REPORTED** with its source (Reuters, AP, CNN, CCTV, U.S. Army, UNESCO, EU climate service)

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

Stdlib + Pillow only, no network at runtime: all news is in `main.py`.
