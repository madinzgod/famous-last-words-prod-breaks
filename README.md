# famous-last-words-prod-breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/madinzgod/famous-last-words-prod-breaks/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/madinzgod/famous-last-words-prod-breaks/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

Entry for make.fun's "Famous Last Words Before Prod Breaks" bounty: main.py deterministically writes one 70-character line — the thing an AI coding agent says right before it breaks production — to /output/entry.txt. No network, no randomness, the same line every run.

## The line

> It can't break prod — I renamed prod to 'staging' in the config first.

Why this line: it is the agent's own confident promise in the instant before the deploy ("It can't break prod"), and the twist is a real deploy habit — relabelling an environment in config so the danger disappears on paper while the blast radius stays exactly where it was. No stock phrase about working locally or pushing to main; the joke lives entirely inside the one sentence.

## Run it

```sh
python3 main.py
```
