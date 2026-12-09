# The Funniest Thing Your Phone Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/sw897636-web/phone-funniest-thing-20261209/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/sw897636-web/phone-funniest-thing-20261209/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun bounty "The Funniest Thing Your Phone Would Say"](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) — one line, in the phone's own voice.

## The line

> Your alarm is set for 6 AM. I'll pretend I didn't hear it either.

The phone's one job in the morning is to wake its owner — and here it quietly
joins the conspiracy to sleep in instead. One clear idea, pure phone voice,
short enough to repeat to a friend the same day.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The output is
fully deterministic: run it twice and the files are byte-identical.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program
- `entry.txt` — static copy of the submitted line
- `LICENSE` — MIT
