# Taste of Home: One Line, One Trick

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=badge&utm_campaign=taste-of-home-one-liner)
[![rank](https://make.fun/badge/estrada6189/taste-of-home-one-liner/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=taste-of-home-one-liner)
[![reward](https://make.fun/badge/estrada6189/taste-of-home-one-liner/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=taste-of-home-one-liner)

One home recipe line: a named dish and the single trick that makes it taste like home.

> Dad's fried rice: use yesterday's rice, cold from the fridge, so every grain sizzles apart in smoking oil — my brother swears he's not hungry until he smells the garlic.

**Verified character count:** 169 characters (gate: UTF-8, 1–200 characters, single line).

## The trick

Cold, day-old rice. Fresh rice is wet and clumps in the pan; rice that has rested in the fridge overnight has dry, firm grains that fry apart, crisp at the edges, and take on the garlic and oil instead of steaming into a lump. One concrete, doable move — use yesterday's rice — is the whole difference between fried rice and rice porridge with ambitions.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to `/output/entry.txt`. Before
writing, it asserts the line is non-blank, a single line, and 1–200
characters long, matching the bounty gate.

```bash
python3 main.py
# or, to write somewhere else:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Why this line

- **Dish + trick up front:** Dad's fried rice, and the cold-rice trick in the same breath.
- **Sensory:** every grain sizzling apart in smoking oil, and the smell of garlic reaching the next room.
- **The smile grows out of the cooking:** a brother who swears he's "not hungry" until he smells the garlic — a scene from a real family kitchen, not a bolted-on joke.
- **Sounds like a person at their own table:** one natural utterance, no slogan, no list.
