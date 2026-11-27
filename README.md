# News Image — 27 November 2026

[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![Competition](https://make.fun/badge/competition/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![Prize $100](https://make.fun/badge/prize/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)

Entry for the make.fun bounty
[news-image-20261127 — "Sum up 27 November's world news in one image"](https://make.fun/c/news-image-20261127)
($100 prize pool, deadline 29 November 2026).

## What it is

A program that writes one image summing up the world's news of
**Friday 27 November 2026** as a newspaper front page: masthead
"FRIDAY 27 NOVEMBER 2026", a lead story, four more stories and a
sport item plus an "Also today" strip — nine verified stories in all.

Stories covered (all happened or were first reported on 27 Nov 2026, and
nothing else is shown as that day's news):

- **Lead:** US envoy Jared Kushner says the most significant prisoner
  swap of the Russia–Ukraine war will take place "shortly"; Trump and
  NATO chief Mark Rutte urge Russia not to escalate.
- **Gaza:** drone strike kills three in Gaza City; Katz threatens an
  operation that could displace 1 million; UNCTAD backs recovery aid.
- **North Korea:** Kim Jong Un vows to build more nuclear weapons.
- **South Africa:** President Cyril Ramaphosa wins his court bid to
  overturn the impeachment report.
- **Markets:** world stocks drop as Trump's tariffs rattle markets.
- **Sport:** Jannik Sinner out of Australian Open 2027 with a knee injury.
- **Also today:** Serbia sets an early presidential election for
  27 December; Hong Kong marks a year since the devastating high-rise
  fire; UK net migration falls to near a three-decade low.

## How it works

`render.py` draws the 1024×1024 front page programmatically with
Pillow (DejaVu fonts, no AI image generation, so every word is crisp
real text) and writes `entry.png`. `main.ts` (Node 22, stdlib only)
copies `entry.png` to the output directory. The image is fully
deterministic: two runs produce byte-identical output.

```sh
python3 render.py          # redraw entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

## Files

- `entry.png` — the front page (1024×1024, under 1 MiB)
- `render.py` — the drawing program
- `main.ts` — the entrypoint

## License

MIT — see [LICENSE](LICENSE).
