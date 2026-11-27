![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)
![rank](https://make.fun/badge/news-image-20261127/1hjhgjsea-wq/makefun-news-image-20261127/rank.svg)
![reward](https://make.fun/badge/news-image-20261127/1hjhgjsea-wq/makefun-news-image-20261127/reward.svg)

# The World Today — Friday 27 November 2026

A one-image newspaper front page summing up the world news of
Friday 27 November 2026, made for the make.fun bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127).

## The six stories

1. **Middle East (lead):** Drone strike in Kuwait kills two Italians —
   Kuwait says an Iranian drone strike killed two Italian workers;
   Iran denies responsibility. (BBC, New York Times)
2. **Gaza:** Ten killed in Gaza as Hamas weighs its reply. (Reuters)
3. **United States:** Storm wrecks Thanksgiving travel — New York
   postponed the 100th Macy's Parade; 800,000+ lost power and
   1,000+ flights were cancelled. (BBC)
4. **United Kingdom:** Net migration at its lowest since 1997,
   outside the pandemic years. (New York Times)
5. **Sport — Chess:** Gukesh and Sindarov drew Game 3 of the World
   Chess Championship after a marathon battle. (India Today)
6. **France:** Gérard Depardieu to stand trial over an alleged rape
   of an actress in 2018, a French court ruled. (BBC)

## How it works

`entry.png` is the finished front page (1024×1024, drawn with PIL
at build time). `main.py` is a copy-style program using only the
Python standard library: it validates the PNG (magic bytes, IHDR,
1024×1024, under 1 MiB) and copies it to `/output/entry.png`, so
every run writes byte-identical output.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
