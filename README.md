# The Friday Ledger — 27 November 2026 in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Dansam97/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Dansam97/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up the world's news of **Friday 27 November 2026**.

The lead story is the great storm that hit America's Pacific Northwest on Thanksgiving — Macy's 100th parade in New York delayed for the first time, 500,000+ homes and businesses without power, hundreds of flights cancelled, ~80 million people travelling. Six panels cover Trump's new tariffs on China, India and the EU; Russia's ballistic-missile strike on Kyiv; the Bangkok refinery fire; the fuel-tanker fire near Cairo (31+ dead); the EU's €1.6tn budget plan and Ukraine funding; and UK net migration falling to its lowest in nearly 30 years. A ticker strip carries the rest of the day: Saudi Arabia intercepting two Houthi missiles bound for Riyadh, Kim Jong Un vowing more nuclear weapons, Ramaphosa winning his bid to scrap the impeachment report, India's Constitution Day, Sooryavanshi's 204 off 53 balls, the beaver supermoon, and the USA hosting the 2031 Women's World Cup.

## How it works

`draw.py` draws the front page with PIL (build time only) into `entry.png` (1024×1024, under 1 MiB). `main.py` — standard library only — copies that image to `$MAKEFUN_OUTPUT_DIR/entry.png` byte for byte, so both grader runs write identical bytes.

```sh
python3 draw.py                                   # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=p62m1pd8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
