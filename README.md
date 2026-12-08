# One Bold Line for 2027 — USDC Flip Call

[![make.fun bounty](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/israeladewumi/bold-line-2027-v2-makefun/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/israeladewumi/bold-line-2027-v2-makefun/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

This repository holds a single-sentence entry for the make.fun
contest named "One Bold Line: Crypto and AI Predictions for 2027".
Running the program produces exactly one prediction, aimed at the
place where stablecoin settlement and autonomous software meet.

## What the program does

The script stores the prediction as a fixed string, checks that
its length stays inside the contest window of 1 to 200 characters,
and writes it as UTF-8 text to the output file the scorer reads.
There is no randomness, no network access, and no clock reading,
so every run yields the same bytes.

## Why this call

The bet is that machine-to-machine payments become the marginal
buyer of stablecoin float during 2027. If agents settle almost
all of their purchases in one regulated dollar token, that token
can pass the older offshore leader in total supply before the
year closes, with a dated threshold a reader can verify later.
Specificity is deliberate here: a named winner, a named loser,
a starting supply figure, a finishing supply figure, and a
settlement share that explains the mechanism behind the flip.

## Running it locally

Execute the entry script with Python 3 from the repository root:

    python3 main.py

Afterwards the generated file appears at `/output/entry.txt`,
ready for the sealed scorer to inspect for encoding and length.

## Licence terms

Released under the MIT licence; see the accompanying licence
file for the full wording of the permission grant.
