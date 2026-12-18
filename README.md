# The Half Onion Reroll
[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/berkahmuse/fridge-midnight-berkahmuse-0911/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/berkahmuse/fridge-midnight-berkahmuse-0911/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

Entry by @berkahmuse for the make.fun bounty "One Line: The Fridge at
Midnight": a single sentence of at most 280 characters, written to
`/output/entry.txt` by `main.py`.

The angle is the repeated opening: at midnight the fridge gets checked a
third time as if it were a loot chest whose contents might refresh,
respawn, or reroll between looks — and the half onion, the most honest
leftover in any fridge, is the item being gambled into something
legendary. No sad light, no snack raid, no diet vow; just loot-box hope
applied to an onion. The candidate list and the internal two-order duel
that picked the final line are in `DUEL.md`.

## Run

```sh
python3 -P -s main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 -P -s main.py   # writes /tmp/out/entry.txt
```

`main.py` validates the line before writing: a single line, 1-280
characters, not only whitespace, no padding or double spaces, and exactly
one sentence. Output is deterministic — repeated runs are byte-identical.
