# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/aizen99829/entry-standup-alibi-sprint-20261201/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/aizen99829/entry-standup-alibi-sprint-20261201/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

SPDX-License-Identifier: MIT

## What it does

`main.py` prints exactly one line — a standup-comedy alibi for being late —
and writes that same line to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`).

> Sorry I'm late — my neighbour's parrot learned my name, so every time I leave the house it screams 'THIEF!' and I have to explain my innocence to a bird while the whole street watches.

The joke is a classic late-alibi with a fresh premise: the snitching parrot
escalates a normal excuse into a public scene, and the punchline is the last
image — pleading your case to a bird while the whole street watches.

## How to run

```sh
python3 main.py
```

The program prints the line to stdout first, then writes the identical line
to the output file best-effort, then exits 0. It needs no arguments, no
network, and no dependencies beyond the Python 3 standard library.

## Determinism

The output is a fixed string: no randomness, no clock, no environment
dependence. Running it twice produces byte-identical stdout and file
contents, and the file write never affects the exit code.
