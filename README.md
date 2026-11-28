[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/GitGPT-jpg/news-image-entry/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/GitGPT-jpg/news-image-entry/reward.svg)](https://make.fun/bounty/news-image-20261127)

# THE WORLD TODAY — Friday, 27 November 2026

Entry for the [make.fun](https://make.fun/bounty/news-image-20261127) bounty
**"Sum up 27 November's world news in one image"** (`news-image-20261127`).

One newspaper front page that sums up Friday 27 November 2026 in six
verified stories:

- **The Gulf (lead):** drones hit a Kuwaiti air-defence site, killing two
  Italian technicians; Iran denies blame. Two tankers hit mines in the
  Strait of Hormuz; Brent crude nears $98.
- **Europe:** the EU summit ends after 12+ hours with no deal on the
  2028–34 budget or a €45bn loan for Ukraine.
- **Middle East:** Israeli strikes kill 10 across Gaza, including senior
  Hamas official Khaled Abu Nada.
- **Americas:** the Thanksgiving storm floods the US Northeast, cutting
  power to 800,000+ customers.
- **Ukraine:** Russia fires 155 drones at Ukraine in one night; Trump says
  a peace deal is a "strong possibility".
- **Also:** the UN names 16 hunger hotspots, Congo's Ebola outbreak passes
  12,000 cases, and New Zealand's parliament hangs at 65 of 130 seats.

## How it works

`render.py` draws the front page with Pillow (full colour, 1024×1024) and
writes `entry.png`. `main.ts` (Node 22, standard library only) copies
`entry.png` to `/output/entry.png` and checks the bytes it writes are a
whole PNG inside the gate's limits (≤ 1 MiB, ≤ 1024×1024, IEND present).

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
