# Five More Minutes, Boss — Funniest Excuse for Hitting Snooze

![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)
![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/shubings/makefun-snooze-excuse-20261221/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/shubings/makefun-snooze-excuse-20261221/reward.svg)

Competition: [the bounty page](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

A deterministic, standard-library-only Python entry that writes one
sentence (at most 200 characters) to `entry.txt`: a plea to the alarm
for five more minutes, because the dream explanation to the boss is
cheaper than the real one.

## Run

```sh
python3 main.py
```

Writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, else `/output/entry.txt` when `/output` exists, else
`./entry.txt`. No dependencies, no network, no randomness.
