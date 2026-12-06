# The Monday World — Monday, 7 December 2026

[![make.fun · news-image-20261207](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/AndryXSad/news-image-20261207/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/AndryXSad/news-image-20261207/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

A one-page newspaper front page that sums up the world's news of **Monday, 7 December 2026** in a single image — entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202).

> **DRAFT — do not submit yet.** The page currently renders placeholder stories first reported on Sunday 6 December 2026, honestly dated as such on the page. The final edition replaces `news.json` with stories first reported on Monday 7 December 2026 (UTC) and re-renders. See `BUILD-REPORT.md` in the build directory for the morning-fill checklist.

## The day in one picture (draft)

Lead story: Israel says a Hamas military chief was killed in an overnight Gaza strike. Around it, six more stories from the day plus a ticker:

- **United States** — Chuck Schumer will retire in 2028 after almost 50 years in Congress.
- **Markets** — the Bank of Japan is set for a third rate rise of the year.
- **Crypto** — Bitcoin slides below $45,000, down over 25% in five days.
- **Africa** — Gambia counts votes as President Barrow seeks a third term.
- **Sport** — Isack Hadjar on pole for the Abu Dhabi season finale.

Plus a ticker: Eisenkot's midnight deadline, tankers ablaze near Hormuz, the Papua toll, and Australia's under-16 social media ban.

Every story was verified against wire and agency reporting first published on 6 December 2026 (Reuters, BBC, The New York Times, CoinDesk). See `BUILD-REPORT.md` in the build directory for the source list — the full report lives with the build, not in this repo.

## How it is built

- `draw_entry.py` draws the front page (1024×1024 PNG) with Pillow and DejaVu fonts from a fixed story list in `news.json`. It is fully deterministic: same input, same bytes.
- `main.ts` (Node 22, standard library only) copies the finished `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` locally) and checks the gate limits — at most 1 MiB and 1024×1024 — before copying.
- No network is used at run time.

## Run it locally

```sh
python3 draw_entry.py        # redraw entry.png (build time only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
