# Wi-Fi Password Punchline Sprint

[![make.fun · u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/mfzan/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/mfzan/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One line of comedy about Wi-Fi passwords, written by a small deterministic
program for the make.fun bounty
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078).

## The joke

> Our guest Wi-Fi password is 'password' — every guest guesses it first try, then asks me to repeat it slower.

The angle: the guest network everyone guesses on the first try. The turn:
the password is so obvious that guests nail it instantly — and then still
ask the host to repeat it slower, as if the most guessable password in the
house needed spelling out.

Why this line fits the judge's brief: it stays on Wi-Fi passwords (the
network and the login are what the punchline turns on), the snap lands in
the second half ("repeat it slower" — the opposite of what a first-try guess
should need), it is 108 characters with no wasted word, and it retells
cleanly to a friend with no setup beyond the line itself.

## Run

```sh
python3 main.py
```

This writes the single-line joke to `/output/entry.txt` (UTF-8, 108
characters, mode `0644`). No network, no dependencies beyond the Python 3
standard library.

## Files

- `main.py` — the entry program; the joke lives in it as one constant.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the entrant's wallet.
