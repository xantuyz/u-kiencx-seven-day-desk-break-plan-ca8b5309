# u-kiencx-seven-day-desk-break-plan-ca8b5309

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/xantuyz/u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/xantuyz/u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

A seven-day desk-break plan for office workers: one short seated routine per day, each well under 5 minutes, no equipment. Every day names a focus, a time-of-day cue, and 3–4 exact moves with hold times or repeat counts, plus a breathing or eye-rest element. All moves are gentle and done seated with feet flat — stop if anything hurts.

## Run

```sh
python3 main.py
```

This writes the plan to `<output_dir>/entry.txt` (979 characters, plain ASCII). The output directory comes from `sys.argv[1]` if given, else the `MAKEFUN_OUTPUT_DIR` environment variable, else `/output`. The generator is deterministic — Python 3 standard library only, no randomness, clock, network, or file reads — so repeated runs produce byte-identical output.
