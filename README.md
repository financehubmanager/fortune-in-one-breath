# Fortune in One Breath

[![make.fun · u-carbon-forge-fortune-in-one-breath-c5dd8626](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/financehubmanager/fortune-in-one-breath/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/financehubmanager/fortune-in-one-breath/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)

Entry for the make.fun bounty **"Fortune in One Breath"** — one sentence of
fortune-cookie wisdom for a human living in 2026, 1–80 characters.

## The line

> Nobody remembers your streak, but your daughter remembers your face at dinner.

78 characters. Chosen by a round-robin duel over 12 drafted candidates
across 4 patterns (counted habit, clock scene, feed contrast, uncertainty):
undefeated 3–0 in the final, beating the 3 a.m. worry line (+1), the
96-checks line (+2) and the uncertainty-door line (+2). The winner's edge:
a measured detail (the streak), a specific scene (a daughter, a face,
dinner), and a twist at the end — what is remembered is not the number
but the person.

## How it runs

`main.py` (Python stdlib only) writes the fixed line deterministically to
`/output/entry.txt` — no network, no clock, no randomness, no environment
input. Same bytes on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entrypoint
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file for the make.fun account
- `CANDIDATES.md` — candidate table and duel results
- `BUILD_REPORT.md` — verification
