[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/ranstar04/u-pucuys-the-one-sentence-office-joke-off-58c79c87/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/ranstar04/u-pucuys-the-one-sentence-office-joke-off-58c79c87/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

One original one-sentence joke about office life, written for the
[make.fun bounty](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87).

## The joke

> HR said our open-door policy means I can raise any concern, as long as I do it quietly, in writing, and never again.

116 characters, exactly one sentence. `main.py` validates the length and
the single-sentence rule before writing, so a bad joke fails loudly
instead of failing the gate silently.

## How it works

`main.py` (standard library only) writes the joke to `entry.txt` in the
output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`).

```sh
python3 main.py
```

## Referral

Built with [make.fun](https://make.fun/r/dn9c31df).
