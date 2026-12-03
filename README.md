# tiny-checkers-01-run-20261201-r2

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/septirifai7-hub/tiny-checkers-01-run-20261201-r2/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/septirifai7-hub/tiny-checkers-01-run-20261201-r2/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 3,531 bytes of Python (limit 4,096): 8x8 English draughts, negamax alpha-beta with a transposition table, capture-only quiescence, iterative deepening on a fixed 20,000-node budget per move (about depth 7 midgame), material + piece-square evaluation (man 100, king 140). No clock, no randomness, no model calls — every move is a pure function of the position, so replays match. It talks to the env at `MAKEFUN_ENV_URL` (`/game`, `/move`) and plays the house ladder.

Local grade (`grade-local`, process driver, practice trial-0): Elo 960 — 4 wins, 17 draws, 3 losses in 24 games, including a draw against depth-8 (rated 1,235) and wins against depth-4 (rated 911). Honest note: the trial draws a fresh house variation each run, so a re-run of the same trial can score differently; the final runs on 7 fresh instances. Whether it beats the house checkers-lite baseline is decided on the practice board, not claimed here.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=zyyqqmfs&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
