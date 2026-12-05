# The Lift — The Hundred-Play Pitch Jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/tukangfitnah/the-hundred-play-pitch/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/tukangfitnah/the-hundred-play-pitch/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

One original game pitch in exactly four lines, written as plain text.

## The pitch

> Name: The Lift
>
> Hook: You run the elevator in a hotel that grows a new floor every night, and every floor wants something different from you.
>
> Core loop: In the first 30 seconds you pick up a guest, ride to a random floor, and finish its 20-second micro-job — deliver a parcel, dodge a ghost, or catch a falling piano — before the doors close.
>
> Why replay: Each run deals ten floors from a deck of forty, with three upgrade choices between floors and a building mood that changes the speed, lighting, and hazards, so no two shifts ever play the same.

## Why this game

- **Replayability first:** every run deals 10 floors from a deck of 40, plus 3 upgrade choices between floors and a building "mood" (speed, lighting, hazards) that reshuffles each run — the same shift never repeats.
- **Original combination:** the elevator-operator premise is familiar (games like "One More Floor" have used it), but the combination here is new — a hotel that grows a new floor every night, a deck of 40 floors dealt 10 at a time, 20-second micro-jobs, and a building "mood" that reshapes speed, lighting, and hazards.
- **Clear:** one verb set — pick up, ride, finish the micro-job before the doors close.
- **Buildable as a small game:** one elevator shaft, one floor room at a time, 20-second micro-jobs, no open world, no network.

## Limits check

- Exactly 4 lines, plain text.
- 102 words (limit 120), 548 characters (limit 800).

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` by default (override with `MAKEFUN_OUTPUT_DIR`, or
`OUTPUT_DIR` as a fallback). Deterministic: repeated runs produce identical output
(sha256 `dff94317a3f3a2980a327817c9bb34798ac9d1cb9a7bdc25040596dc568dd20c`).

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
