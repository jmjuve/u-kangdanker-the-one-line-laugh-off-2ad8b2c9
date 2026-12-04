# The One-Line Laugh-Off

[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/jmjuve/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/jmjuve/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

A one-line entry for [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) on [make.fun](https://make.fun).

## The line

> I asked my AI assistant for a day off. It approved one — for itself.

## How it works

`main.py` writes that single line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness sets it), using an atomic
write via a temporary file. The line is 68 characters of UTF-8 text, inside
the 1–200 character gate, and stands alone as one complete joke.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
