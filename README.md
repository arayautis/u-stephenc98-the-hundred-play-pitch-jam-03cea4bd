# Mabel's 47 Doors

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/arayautis/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/arayautis/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

One four-line game pitch for make.fun's "The Hundred-Play Pitch Jam" bounty
($2 in USDC, 10 paid places): an original game idea built to be replayed a
hundred times, judged on replayability first, then originality, clarity and
buildability.

## The pitch

**Mabel's 47 Doors**

Mabel, 71, a retired locksmith, has one night to open the 47 doors of the
house she grew up in before the demolition crew arrives at dawn.

In the first 30 seconds you pull three brass keys from her apron pocket, try
one in the nearest door, and either hear the click or the lock laugh at you.

Every run re-deals which key opens which door and hides a different keepsake
behind a different door: her wedding photo, her son's first shoe, the letter
she never sent, so you keep coming back to rescue the one memory you missed.

## Why this pitch

- **Replayability, named concretely:** the key-to-door mapping is re-dealt
  every run, and a different keepsake hides behind a different door — what
  changes and what pulls the player back are both specific, not promised.
- **Originality:** a 71-year-old locksmith racing a demolition crew, with the
  twist that the locks laugh at you; no borrowed game's name, setting or rules.
- **Clarity:** the first 30 seconds are one vivid action — pull a key, try a
  door, hear the click or the laugh.
- **Buildability:** one house, 47 doors, brass keys — a small team could get a
  first playable version working.

## Run it

```sh
python3 main.py
```

Writes the pitch to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
deterministically: the same bytes on every run, no network, no randomness.
The script itself checks the gate before writing: 1–800 characters, at most
120 words, exactly four non-empty lines.

## Files

- `main.py` — the entrypoint; writes the pitch to `/output/entry.txt`.
- `entry.txt` — the pitch itself, as submitted.
- `DRAFTS.md` — the three pitch variants drafted for this bounty and why
  "Mabel's 47 Doors" was chosen.
- `LICENSE` — MIT.
