# The World Atlas — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/akbare12/news-image-20261203-b22-atlas/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/akbare12/news-image-20261203-b22-atlas/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world news of Thursday 3 December 2026, drawn as a
dark atlas page: 44 numbered stories in four regional columns (Europe &
Middle East, Asia-Pacific, the Americas, Africa · Planet · Science), a dotted
world map in the masthead, and a DATE CHECK strip naming the 2 December
stories deliberately excluded.

`gen.py` renders `entry.png` at build time with Pillow. `main.py` is
standard-library only and copies `entry.png` into `MAKEFUN_OUTPUT_DIR`
(default `out/`), so both grader runs write identical bytes.

Sources checked story by story against 3 December 2026 reporting: Reuters,
AP, BBC, AFP, Al Jazeera, UN/WMO, FAO, CNBC, Guardian, ESA and CAF.
