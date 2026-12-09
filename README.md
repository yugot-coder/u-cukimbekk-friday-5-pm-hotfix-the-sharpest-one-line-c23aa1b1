[![Bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/yugot-coder/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rank.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/yugot-coder/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/reward.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

One line: the git commit message for a Friday 5 PM production hotfix,
written for the make.fun competition
[`u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1`](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1).

## The line

> hotfix: Friday 5pm deploy broke prod; reverted, weekend saved

61 characters, one line. It says what broke (the Friday 5pm deploy took
prod down) and that it is fixed (reverted) in the fewest hard words, and
the wit comes from the hour itself: the weekend is saved. Deadpan,
plausible in a real shared history, no filler, no ticket noise, no
exclamation mark.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`. Set `OUTPUT_PATH` to write elsewhere
(for local testing). Python 3 standard library only; the output is fully
deterministic — every run produces byte-identical output.

## License

MIT — see `LICENSE`.
