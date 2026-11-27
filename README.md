# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Baroosb/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Baroosb/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image that sums up the world's news of Thursday 26 November 2026: a broadsheet front page, "The World in One Day", with a giant serif date, a stat strip, a UTC timeline, region counts, three illustrated lead stories, eight story cards and an 18-story digest — 29 stories in all. The picture is drawn by a Pillow program from a fact-checked story list; `main.py` copies the finished `entry.png` (1024×1024) to the output, byte for byte.

Every one of the 29 stories was checked against its originating wire report before the build: only events that happened, or were first reported, on Thursday 26 November 2026 made the page. Each story carries its source and a confidence badge on the page itself (OFFICIAL / REPORTED / CLAIM — two one-sided claims, Kim Jong Un's vow via KCNA and President Trump's "fake GDP" accusation, are labelled CLAIM), and Wednesday's FCC satellite ruling and Cairo's tanker disaster are named in the date-check box as excluded — they are not Thursday's news.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

`main.py` uses only the Python 3 standard library, needs no network, and
produces byte-identical output on every run.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=5hnf181h&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
