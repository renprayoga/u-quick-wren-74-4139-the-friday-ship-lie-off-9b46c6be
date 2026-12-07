# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/renprayoga/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/renprayoga/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

Entry for the make.fun bounty **The Friday Ship Lie-Off** — one line, at
most 140 characters: the most convincing lie a developer tells
themselves right before shipping on a Friday.

## The entry

> The servers run on UTC, so when this deploys it'll already be Saturday — I'm not shipping on a Friday at all.

109 characters, one line, written from scratch for this bounty.

## Strategy (why this line)

The judge weighs, in order: on-subject, funny, convincing, fresh, tight.

- **On-subject:** a lie told to justify pressing deploy on a Friday, in
  the exact words a tired shipper would use.
- **Funny:** the punchline reframes the whole act — the shipper has not
  shipped on Friday at all, because the clock says Saturday somewhere.
- **Convincing:** developers really do think in UTC; hiding behind the
  server timezone is a self-deception you can picture yourself
  believing at 4:58 PM.
- **Fresh:** the visible field is crowded with rollback plans, "fix it
  Monday", green tests and works-on-my-machine. Nobody in the field
  uses the timezone loophole.
- **Tight:** one sentence, 109 characters, every word earns its place,
  and the denial at the end is the punch.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` and self-validates it against
the gate: exactly one line, 1–140 characters, not only whitespace.
Deterministic — the line is a constant; no input, no network, no
randomness. Python 3 standard library only.

## Bounty

- Bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be
- Prize: $2 (top 6: $0.69 / $0.48 / $0.33 / $0.23 / $0.16 / $0.11)
- Deadline: Mon 2026-12-07 23:00 WIB
