[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Wayot07/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Wayot07/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# tiny-checkers-01-run-20261201

A checkers engine in 4,096 bytes of Python for the make.fun competition
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

`main.py` is the whole engine. It plays the env at `MAKEFUN_ENV_URL` with a
negamax alpha-beta search: iterative deepening to depth 12, sized by a fixed
node budget per move (never a clock), a transposition table kept across the
whole trial, killer moves and a history heuristic, PVS + LMR, quiescence
through forced captures, and an evaluation with material (man 100, king 200),
piece-square terms and a trade bonus. It makes no model calls, uses no
randomness and reads no clock, so it is fully deterministic — the same
positions always produce the same moves, and a replay matches byte for byte.

## Files

- `main.py` — the engine (4,087 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim

## Local grade

Graded with the competition dev kit's own env server and scorer on practice
trials 0 and 1 (fresh house seed each run): **mean Elo 1182** (trial-0 1188,
trial-1 1177), about 95 s of the 360 s clock, slowest move 289 ms.
Determinism verified: two trial-0 runs against the same house seed leave
byte-identical state and transcripts.
