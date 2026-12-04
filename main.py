#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- make.fun entry generator.

Writes a 7-day desk-break plan (plain text, max 1000 characters) to
<output_dir>/entry.txt.

Design
------
* Seven days, one short routine per day, each <= 5 minutes.
* No equipment: every move is done seated at a desk, feet flat.
* Safe for an ordinary office worker: gentle holds and slow repeats only.
  No deep neck circles, no spinal twists under load, no overhead strain,
  no balancing, no bouncing. The header line says so and tells the reader
  to stop if anything hurts.
* Specific: every day names a focus, a time-of-day cue (midmorning, after
  lunch, midafternoon, before lunch, before sign-off), and 3-4 moves with
  exact hold times or repeat counts, plus a breathing or eye-rest element.
  Every single move carries its own duration or repeat count, so nothing
  is left open to guesswork.
* Beginner-friendly: read top to bottom, do each move in order, no prior
  knowledge needed.
* Time budget (verified by hand): each day sums to roughly 70-100 seconds
  of moves -- Day 1 ~95 s, Day 2 ~75 s, Day 3 ~75 s, Day 4 ~90 s,
  Day 5 ~70 s, Day 6 ~100 s, Day 7 ~80 s -- far under the 5-minute cap,
  leaving room for slow, unhurried execution.

The program is fully deterministic: stdlib only, no randomness, no clock,
no network, no file reads. The entry text is embedded below as a constant,
so repeated runs produce byte-identical output.
"""

import os
import sys

ENTRY = (
    "7 seated desk breaks, feet flat. Gentle; stop if pain.\n"
    "Day 1 Eyes, midmorning: look 20 ft away 20 sec; blink 10 times; "
    "roll shoulders back 5 times; breathe in 4 sec, out 6 sec, 5 times.\n"
    "Day 2 Neck, after lunch: tuck chin back gently 5 times; ear to "
    "shoulder 10 sec/side; drop shoulders 5 sec; slow breathing 30 sec.\n"
    "Day 3 Hands, midafternoon: spread fingers wide 5 sec, relax, 5 times; "
    "circle wrists 5 each way; palms up/down 10 times; look far away 20 sec.\n"
    "Day 4 Back, before lunch: sit tall 20 sec; round upper back, then sit "
    "tall, 5 times; squeeze shoulder blades 3 sec, 5 times; slow breathing 30 sec.\n"
    "Day 5 Legs, midmorning: lift heels 10 times; lift toes 10 times; "
    "straighten one knee 5 times/leg; look far away 20 sec.\n"
    "Day 6 Posture, after lunch: sit tall 20 sec; tuck chin back 5 times; "
    "roll shoulders back 5 times; breathe in 4 sec, out 6 sec, 5 times.\n"
    "Day 7 Reset, before sign-off: open hands 10 times; lift heels 10 times; "
    "look far away 20 sec; slow breathing 30 sec.\n"
)


def resolve_output_dir(argv):
    """Output dir: argv[1] if given, else MAKEFUN_OUTPUT_DIR, else /output."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv):
    # Entry constraints: plain ASCII, 1-1000 characters including newlines.
    assert ENTRY.isascii(), "entry must be plain ASCII"
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.endswith("\n"), "entry must end with a newline"
    # Structure: one header line plus exactly seven day lines, in order.
    lines = ENTRY.splitlines()
    assert len(lines) == 8, "entry must have 1 header + 7 day lines"
    for day in range(1, 8):
        assert lines[day].startswith("Day %d " % day), \
            "line %d must start with 'Day %d '" % (day + 1, day)

    output_dir = resolve_output_dir(argv)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    # Verify what was written, byte for byte.
    with open(path, "rb") as fh:
        written = fh.read()
    assert written == ENTRY.encode("ascii"), "written bytes differ from ENTRY"
    assert 1 <= len(written) <= 1000, "entry.txt must be 1-1000 characters"
    print("wrote %s (%d bytes)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
