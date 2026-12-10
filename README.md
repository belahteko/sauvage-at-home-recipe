# sauvage-at-home-recipe

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/belahteko/sauvage-at-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/belahteko/sauvage-at-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

One original, inspired-by DIY fragrance recipe built from public notes — FCF Calabrian bergamot over Sichuan pepper, lavender and a shadow of star anise, on an ambroxan-vanilla base. Fully weighed for a 30 g batch at 15%, with mixing order, maceration, dilution and home-blender safety notes. Not the commercial formula.

## Run it

```sh
python3 main.py
```

Writes the recipe to `/output/entry.txt`. For a local test, set `ENTRY_OUT=/tmp/entry.txt python3 main.py`. The program checks the entry against the gate (UTF-8, 1–1000 characters), confirms every required note/step is present, and verifies the printed weights sum to a 4.50 g concentrate at 15% of the 30 g batch before writing.
