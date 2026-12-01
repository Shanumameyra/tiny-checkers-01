# Tiny Checkers — The strongest checkers engine in 4 KB of Python

[![Tiny Checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Shanumameyra/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Shanumameyra/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)

An 8x8 English draughts engine in a single 4,074-byte Python file, for the
make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)
($250 prize pool, 10 paid places). It plays up to 24 games per trial against
a house ladder (random mover to alpha-beta at 125,000 nodes/move) through the
env at `MAKEFUN_ENV_URL`, 360 s thinking per trial, max 10 s/move, OpenSpiel
rules (compulsory capture, crowning ends the move, no legal move loses).

## How it plays

- 32-square bitboards, precomputed step/jump tables, recursive multi-jump
  generation (compulsory capture, crowning ends the move).
- Alpha-beta with a transposition table, capture-extension quiescence (no
  stand-pat when a capture is forced), iterative deepening on a fixed
  20,000-node budget per move — deterministic, no clock, no model calls.
- Evaluation: material (man 100 / king 130) + piece-square tables calibrated
  against the house engine, plus a trade term that grows as pieces leave.

## Local test results

- Move generation: 0 mismatches on 20,000 random positions vs an
  independent brute-force reference; evaluation identical to the readable
  engine on 5,000 random positions.
- Match vs the house depth-6 level (trial 2, 20,000 nodes): 13W 9D 2L;
  vs depth-8 (trial 0): 2W 18D 4L.
- `grade-local` practice trials (3 of 7; 1500 s shell timeout): 4W 16D 4L per
  trial — depth-6 4W 4D 0L, depth-8 4W 22D 5L, nodes-32k 3W 18D 3L,
  nodes-125k 1W 4D 4L; performance rating ~1254; think 204–235 s of 360 s.

## Files

- `main.py` — the entrypoint (4,074 bytes, Python 3.13, stdlib only)
- `LICENSE` — MIT

## Run

```sh
python3.13 main.py   # needs MAKEFUN_ENV_URL set by the trial harness
```
