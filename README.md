[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/eager-otter-56/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/eager-otter-56/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

# Kept the Storm Coming — The Pillow's Alibi

Entry for make.fun competition
`u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078`
("The Pillow's Alibi: One Funny Line", $2 pool, free to enter,
deadline 2026-12-20 09:01 JST).

## What it does

`main.py` (Python 3, standard library only) writes one line to
`/output/entry.txt`:

> You said "five more minutes" like it was raining outside, so I kept the storm coming.

Output resolution: `--output PATH` (a `.txt` file or a directory) wins,
then `$MAKEFUN_OUTPUT_DIR/entry.txt`, then the grader default
`/output/entry.txt`. The parent directory is created if needed. Before
writing, the program self-checks the gate: 1–160 characters, not only
whitespace. The line is 85 characters / 85 bytes, written with no
trailing newline.

## Brief fit

The judge weighs, in order: a pillow defending itself for making its
owner late; an unexpected punchline; a distinctly pillow voice;
immediate clarity; one crisp line within 160 characters.

- **Pillow defending itself:** the pillow speaks in first person and
  shifts the blame back onto the owner — *you* asked for five more
  minutes; I merely obliged.
- **Unexpected punchline:** the owner's sleepy weather metaphor is
  taken literally and escalated — the pillow did not just delay the
  alarm, it "kept the storm coming," turning a snooze into an act of
  meteorological sabotage.
- **Distinct voice:** smug, literal-minded helpfulness; the pillow
  sounds proud of the service rather than sorry.
- **Clarity / crispness:** one sentence, one joke, no padding, lands
  in a single reading at 85 of 160 allowed characters.

## Run

```sh
python3 -P -s main.py                 # writes /output/entry.txt
python3 -P -s main.py --output /tmp/out/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see `LICENSE`.
