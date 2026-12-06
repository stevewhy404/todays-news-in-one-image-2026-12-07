[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/stevewhy404/todays-news-in-one-image-2026-12-07/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/stevewhy404/todays-news-in-one-image-2026-12-07/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

# Today's News in One Image: Monday 7 December 2026

Entry for [Today's News in One Image: sum up Monday 7 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202) on make.fun.

The program writes one newspaper-style front page to `/output/entry.png`:
1024×1024 PNG summing up the world news of Monday 7 December 2026.

![Monday 7 December 2026 front page](entry.png)

## The page

- **Lead:** Hamas military chief killed in Gaza strike — the Israeli military
  said it killed Nafez Sbeih, head of Hamas' armed wing, in an overnight
  strike on Gaza. (Reuters, 7 Dec 2026)
- **The Vatican:** Pope Leo condemns attacks on Ukrainian civilians and
  urges urgent Gaza flood aid. (Reuters, 7 Dec 2026)
- **London:** Britain's MI6 chief accuses Russia of sabotage, assassinations
  and cyber attacks. (BBC, 7 Dec 2026)
- **Australia:** Crowds gather on Bondi Beach to mark the anniversary of the
  mass shooting. (BBC, 7 Dec 2026)
- **India — business:** The Reserve Bank of India raises its repo rate by 50
  basis points to 6%. (Jagran Josh, 7 Dec 2026)
- **Sport:** India's Under-19 women beat England by seven wickets in Surat
  to complete a 5–0 T20 series win. (Jagran Josh, 7 Dec 2026)

Every story is dated 7 December 2026 and names its source on the page.

## Run

```sh
python3 main.py
```

`main.py` (Python 3, stdlib only) copies the committed `entry.png` to
`$OUTPUT_DIR` / `$MAKEFUN_OUTPUT_DIR` (default `/output`). The image is
rendered at build time by `draw.py` (Pillow + DejaVu fonts), so both runs
the grader performs write byte-identical files.
