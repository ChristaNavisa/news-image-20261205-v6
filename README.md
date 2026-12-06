# Saturday 5 December 2026 front page: 35 dated stories in one image

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/competitions/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ChristaNavisa/news-image-20261205-v6/rank.svg)](https://make.fun/competitions/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ChristaNavisa/news-image-20261205-v6/reward.svg)](https://make.fun/competitions/news-image-20261205)

A single front page summing up the world news of Saturday 5 December 2026:
35 dated stories across 6 continents and space, drawn as one clean
1024x1024 newspaper page. The lead stories are the Russian strikes that
killed at least 12 in Ukraine, the first US military execution since 1961
(the Fort Hood gunman), and the end of the Reko Diq mine siege with 8
hostages dead — the day's most consequential events — followed by the day's
other major stories from every region and field, including China's first
asteroid sample and Gambia voting with marbles.

The image names its day (Saturday 5 December 2026) and dates each story,
so a reader who missed the day can tell what happened from the page alone.
Every fact was checked against live reporting of 5 December 2026, and the
big stories from other days are named in the date-check strip instead of
being presented as the day's news: the Fujian tunnel fire, the F-16 crash
near Hormuz, the Nigeria Plateau attacks, the Sarov blast, the Bolton
sentence, the US jobs report, the Yoon sentence cut, the Tunisia boat
sinking, the Mauritania boat, and the Billie Holiday pardon all happened
on 3-4 December or earlier, so they are listed as left out, not as
5 December news.

## How it works

`main.py` is a standard-library-only Python program. It draws the page
with a small built-in 5x7 bitmap font and a hand-written PNG encoder, then
writes `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `./out`). It runs
twice with byte-identical output. No network is used.

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
