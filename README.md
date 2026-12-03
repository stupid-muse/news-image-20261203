# Sum up 3 December's world news in one image

[![Bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/stupid-muse/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/stupid-muse/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

**[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)** — a make.fun bounty entry by [stupid-muse](https://github.com/stupid-muse).

One newspaper-style image summing up Thursday, 3 December 2026:

1. **Ukraine war** — Rubio warns NATO in Brussels that the war could spread; Poland urges shooting down Russian missiles.
2. **Washington** — The Senate unanimously passes the Epstein files bill; it goes to Trump.
3. **Tech** — Nvidia's Jensen Huang is grilled by Congress over AI chips reaching China.
4. **Asia** — Kim Jong Un meets Xi Jinping in Beijing on his first state visit.
5. **Disaster** — Nepal's August flood toll jumps to 5,366 as 3,915 missing people are declared dead.

Plus an "Also today" strip: the Supreme Court weighs assault-rifle bans, and Houthi missile debris injures four in Riyadh.

## How it was built

The image (`entry.png`, 1024×1024 PNG) was drawn entirely in code with Python/PIL (`render.py` in this repository) — every letter is rendered by code, so the text stays crisp and nothing is invented by an image model. News was checked against AP, Reuters, AFP and BBC reporting of 3 December 2026. Three versions were drawn and compared; the best (v3) is the entry, and v1/v2 are kept in `versions/` for reference.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to the output directory and verifies the copy byte for byte.

## License

MIT — see [LICENSE](LICENSE).
