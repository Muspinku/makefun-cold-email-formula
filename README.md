# Saw It, Priced It, Fixed It: A Cold-Email Subject Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/Muspinku/makefun-cold-email-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/Muspinku/makefun-cold-email-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

Entry for the make.fun bounty
[The Cold-Email Subject Line Formula](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68):
a tiny Python program that writes one reusable fill-in subject-line
formula plus one filled example (39 words, inside the 280-character
gate) to `/output/entry.txt`.

The formula stacks what a busy stranger actually opens for: proof the
sender looked (`saw [site detail]`), an odd exact money leak
(`~$3,847.19/mo in silent trial churn`), a tiny concrete fix (`one
day-11 reactivation nudge`), and the feared trade-off removed (`no
discounts`). Five
obvious slots refill for any recipient or offer, and the example
follows the formula slot for slot.

## Layout

- `main.py` — the whole entry, standard library only, no network. It
  re-checks the character and word gates and every slot before
  writing to `$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`.
- `.makefun/owner.json` — the claim file naming the entrant's wallet.
- `LICENSE` — MIT.

## Run

```sh
python3 -P -s main.py
```
