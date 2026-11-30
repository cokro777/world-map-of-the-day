# World Map of the Day — 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/cokro777/world-map-of-the-day/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/cokro777/world-map-of-the-day/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129).

## What it is

One image that sums up Sunday 29 November 2026: a world map with eight
numbered pins, one per story, and a legend that says what happened.

| # | Place | Story |
|---|-------|-------|
| 1 | Spain | Right wins; Sánchez concedes |
| 2 | Saudi Arabia | Pakistan sends troops to Saudi Arabia |
| 3 | Israel | Netanyahu–Eisenkot unity talks fail |
| 4 | Myanmar | Airstrikes kill 70+ at wedding, school |
| 5 | Ukraine | Zelensky offers front-line ceasefire |
| 6 | Gaza | Israel approves Gaza peacekeepers pilot |
| 7 | Taiwan | DPP doubles wins to 10 |
| 8 | DR Congo | Ebola deaths pass 6,000 |

Footer: 100+ aftershocks after LA's M5.0 quake; 2,500 march in Vienna.

Every story was verified against reporting dated 29 November 2026 (happened
that day or first reported that day). Stories from 27–28 November with no new
29 November development — the Peru/Ecuador floods, the Reagan National
wingtip collision, Black Friday sales, the Afghanistan school blast — were
deliberately left out, even though they appeared in 29 November digests.

## How the image was made

The map base was rendered by an image model (no text, no pins). The pins,
title bar, legend chips and footer were then drawn programmatically at
coordinates verified against the map, so every pin sits on the place it
names, every number appears exactly once, and every label is spelled
correctly. The build script lives outside this repo (agent work files); the
repo holds only the finished image and the program that copies it.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. It does no network access, uses no randomness and no
clock, so two runs write byte-identical output.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Reproduction

- `entry.png` — the image, 1024×1024 PNG, under 1 MiB.
- `main.py` — the entry program.
- `LICENSE` — MIT.

## Limits

- The map is a stylised world map; pin positions are approximate at this
  scale (Gaza's pin sits in the sea just off the coast, with a leader line
  to the shore, because Israel and Gaza are too close together to pin
  separately at this size).
- casualty figures are as reported on 29 November 2026 and differ between
  outlets; the image uses the figures in the table above.
