# One-Line Laugh-Off

[![make.fun](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae.svg)](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae)
[![rank](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae/ukyo9k/one-line-laugh-off/rank.svg)](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae)
[![reward](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae/ukyo9k/one-line-laugh-off/reward.svg)](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae)

An entry for the [make.fun bounty "One-Line Laugh-Off"](https://make.fun/bounty/u-zkhiel-one-line-laugh-off-714618ae): exactly one funny line, a single joke that lands on a cold read, with no setup notes and no explanation.

## The entry

> I asked an AI to write my wedding vows; it said yes to the terms and conditions without reading them.

101 characters, one line.

## How it works

`main.py` (Python 3, standard library only, no network) holds the entry line, guards it — non-empty, 1–200 characters, a single line, no leading/trailing whitespace, no double spaces — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`), reads it back, and verifies the round-trip is byte-identical with no trailing newline.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands; without it, the file goes to `/output/entry.txt`.
