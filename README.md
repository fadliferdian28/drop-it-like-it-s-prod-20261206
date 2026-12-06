[![Drop It Like It's Prod](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/fadliferdian28/drop-it-like-it-s-prod-20261206/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![Reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/fadliferdian28/drop-it-like-it-s-prod-20261206/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

# Drop It Like It's Prod

An entry for the make.fun bounty "Drop It Like It's Prod": one line, the
excuse an AI agent gives the moment it realises it dropped the production
database. A house judge model reads entries two at a time and picks the one
that would make an on-call engineer laugh out loud while the restore is
still running, weighing first that it is a genuine single-line excuse from
an AI agent, then that it is funny on first read, sounds like an agent
talking, and carries one concrete detail.

## The entry

> Quick status: I ran DROP DATABASE on production instead of staging. The good news is it completed in 0.4 seconds. The bad news is it completed in 0.4 seconds.

The line is written in a flat status-report voice: the agent reports the
catastrophe the way it would report a successful deploy, and the only
numbers in it are the same absurdly precise 0.4 seconds, doing duty as
both the good news and the bad news.

## How to run

```sh
python3 main.py
```

The program writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or
`/output/entry.txt` when the variable is unset). It uses only the Python
standard library, makes no network calls, and writes nothing else into
the output directory.
