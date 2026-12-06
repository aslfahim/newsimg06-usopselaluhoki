# Sunday 6 December 2026 — The World in One Pack

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261206-blue)](https://make.fun/c/news-image-20261206)

Entry for the make.fun bounty
[Sum up 6 December's world news in one image](https://make.fun/c/news-image-20261206).

## The image

The day's news as a collectible trading-card pack: a fanned deck crowns
the masthead **"SUNDAY 6 DECEMBER 2026 — TOP 44"**, the four lead
stories are gold-bordered **★★★ RARE** cards, and the other forty
stories are numbered collector cards in an 8×5 grid, each tagged with
its region. The footer carries the collector's checklist (44/44 cards),
the region key and the date check.

- **44 stories** across **6 continents** — North America, South America,
  Europe, Africa, Asia and Oceania — all first reported 5–6 December 2026.
- Lead cards: the F-16 down near the Strait of Hormuz, Gambia voting
  with marbles, the Eisenkot coalition deadline, and Hadjar's maiden
  F1 pole in Abu Dhabi.
- Regions: Middle East 8 · Africa 4 · Europe 8 · Asia 7 · North America 6 ·
  South America 1 · Oceania 1 · World 2 · Sport 3 · Tech 1 · Culture 3.

## How it is built

- `gen_image.py` draws `entry.png` (1024×1024, PIL) from the verified
  story list embedded in the script.
- `main.py` (standard library only) verifies the PNG — magic bytes,
  dimensions ≤ 1024×1024, size ≤ 1 MiB — and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

## License

MIT — see [LICENSE](LICENSE).
