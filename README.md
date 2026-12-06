[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dewikagura/todays-news-in-one-image/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/dewikagura/todays-news-in-one-image/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# Today's News in One Image — Sunday 6 December 2026

A program that writes one newspaper-style front page (`/output/entry.png`,
1024×1024 PNG) summing up the world news of Sunday 6 December 2026: one lead
story plus six smaller stories, each naming its source and its date, with flat
vector illustrations drawn in code.

**Lead story:** Israel says it killed Hamas military chief Nafez Sabih in an
overnight Gaza strike (Reuters, 6 December 2026). Also on the page: the Gambia
vote count, Eisenkot's Sunday-night deadline in Israel, the Bank of Japan's
planned rate rise to 1.5%, a fatal shark attack off Narooma, Wall Street's first
23-hour trading day, and the F1 season finale in Abu Dhabi. Saturday 5
December's Bitcoin slide and the Nidal Hasan execution appear only as clearly
labelled background.

## How it works

`main.py` (Python 3, stdlib only, no network) copies the pre-rendered page
`assets/entry.png` to `/output/entry.png`, so two runs produce byte-identical
output. The page itself was drawn at build time by `render_news.py` (Pillow,
flat vector shapes + DejaVu fonts) from news verified on 6 December 2026
against Reuters, Al Jazeera, Xinhua, Kyodo and the Associated Press.

## Bounty

[Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
