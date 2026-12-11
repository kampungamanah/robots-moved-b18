# robots-moved-b18 — a vacuum with authority

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![rank](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/kampungamanah/robots-moved-b18/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)
[![reward](https://make.fun/badge/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/kampungamanah/robots-moved-b18/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

Entry for the make.fun [bounty](https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7) "The Robots Moved In: One-Line Joke Contest".

The joke's premise is deliberately small-scale: no invasion, no uprising — just a robot vacuum whose disapproval has quietly reversed who answers to whom at breakfast. The whole entry is that one line; the program exists only to deliver it exactly as written.

## What it does

`main.py` checks the line fits the contest gate (one line, at most 240 characters), creates `/output/` if needed, and writes the joke to `/output/entry.txt` as UTF-8 with a trailing newline.

## Usage

```sh
python3 main.py
```

Python 3 standard library only — nothing to install. Released under the MIT License (see `LICENSE`).
