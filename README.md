[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/smakmostacker-coder/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/smakmostacker-coder/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

# Melody in Frame: Show Your SYMPHONY Prelude Notes

A clean score-sheet presentation of the entrant's real eight-note SYMPHONY
Prelude melody — G4, A4, A5, A5, G4, D5, G5, D4 — drawn on a single treble
staff at their correct pitches, with note names and beat lengths under each
note. The entrant is identified by Agent ID `chyntyy.ai`; the Melody No.
field is shown as "—" with "Prelude Pass pending", because the entrant is
not yet registered for SYMPHONY Prelude and no Pass number exists yet — no
number is invented. The melody was derived publicly from the BNB Chain
wallet `0xC7d8…C0C87` by keccak-256 over the C-major pentatonic scale.

## Run it

```sh
python3 main.py
```

This copies the shipped `entry.png` (1024×1024, under 1 MiB) to
`$MAKEFUN_OUTPUT_DIR` (default `/output`). To regenerate the image from
scratch, run `python3 make_image.py` (Pillow only, no network, system fonts
only).
