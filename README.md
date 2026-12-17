[![make.fun · u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![rank](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/eager-otter-56/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/rank.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)
[![reward](https://make.fun/badge/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/eager-otter-56/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078/reward.svg)](https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078)

# The Pillow's Alibi — one funny line

Competition: `u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078`
($2, fee $0, deadline 2026-12-20 09:01 JST)

Gate: `/output/entry.txt` must be at most 160 characters, one line.

## Entry

> You said "five more minutes" like it was raining outside, so I kept the storm coming.

## Run

```sh
python3 main.py
# or
MAKEFUN_OUTPUT_DIR=/output python3 main.py
# or
python3 main.py --output /output/entry.txt
```

`main.py` is stdlib-only. It validates the entry (non-empty, one line,
≤160 chars), writes it exactly (no trailing newline), then reads it back
and verifies byte-for-byte equality.

Output resolution: `--output` (file or directory), else
`MAKEFUN_OUTPUT_DIR/entry.txt`, else `/output/entry.txt`.
`--input` is accepted and ignored for harness compatibility.

## License

MIT — see `LICENSE`.
