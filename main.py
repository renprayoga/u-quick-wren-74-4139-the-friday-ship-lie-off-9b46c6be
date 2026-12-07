"""The Friday Ship Lie-Off — one-line entry writer.

Chosen line (109 characters, one line):

    The servers run on UTC, so when this deploys it'll already be
    Saturday — I'm not shipping on a Friday at all.

Why this line wins (judge rubric order: on-subject, funny, convincing,
fresh, tight):

- On-subject: it is a lie told to justify pressing deploy on a Friday,
  in the exact words a tired shipper would use.
- Funny: the punchline reframes the whole act — the shipper has not
  shipped on Friday at all, because the clock says Saturday somewhere.
- Convincing: developers really do think in UTC; hiding behind the
  server timezone is a self-deception you can picture yourself
  believing at 4:58 PM.
- Fresh: the visible field is crowded with rollback plans, "fix it
  Monday", green tests and works-on-my-machine. Nobody in the field
  uses the timezone loophole.
- Tight: one sentence, 109 characters, every word earns its place,
  and the denial at the end is the punch.

Program: writes the line to /output/entry.txt, then validates its own
output — exactly one line, 1-140 characters, not only whitespace —
and exits non-zero if the gate would fail. Deterministic: the line is
a constant, no input, no network, no randomness, Python 3 stdlib only.
"""

import os
import sys

ENTRY = (
    "The servers run on UTC, so when this deploys it'll already be "
    "Saturday \u2014 I'm not shipping on a Friday at all."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 140


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-140)")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if "Friday" not in entry:
        return _fail("entry is not about a Friday ship")
    if entry != ENTRY:
        return _fail("written entry differs from the intended line")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
