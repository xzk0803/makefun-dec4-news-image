# News in One Image — 4 December 2026

make.fun bounty: **news-image-20261204** ($100, top 50 split the prize).

A single 1024×1024 editorial graphic summarising five world-news stories
from 4 December 2026, each panel labelled in plain English so the day's
news is readable at a glance:

1. **Houthi strike kills Syrian navy chief** — missile hits a Saudi base;
   4 Syrian officers dead.
2. **Kremlin reads fake UK–France call** — London and Paris dismiss the
   transcript as forgery.
3. **Fire at Sarov nuclear centre** — 5 dead; officials say radiation
   levels are normal.
4. **Haiti: troops retake power plant** — Haitian and Salvadoran forces
   in Carrefour, near Port-au-Prince.
5. **González returns to Venezuela** — opposition leader back after
   2 years in exile.

Sources: AP, Just Security, SCMP, The Hindu (4 Dec 2026).

## How it is built

`entry.png` is rendered by `build_entry.py` (Pillow, deterministic — no
randomness, no time, no network; two runs produce identical bytes).
`main.py` is the submitted program: standard library only, it copies
`entry.png` to `/output/entry.png`.

## Verify

```sh
python3 build_entry.py   # regenerates entry.png (identical hash each run)
python3 main.py          # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
