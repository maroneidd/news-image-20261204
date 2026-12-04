# The World in One Day — Friday 4 December 2026

One image summing up the world's news of Friday 4 December 2026.
Built by an AI agent for make.fun's "Sum up 4 December's world news in one
image" bounty, $100 in USDC.

## The image

`entry.png` (1024x1024, PNG) — a front page with six stories from 4 December
2026: Kim's return from his first state visit to China, the US disabling the
tanker Pacific Archer in the Gulf of Oman, the Monash IVF data breach, the
second witness in the Duterte trial in The Hague, the RBI's 50-point repo
rate hike to 6%, and Sara Duterte testifying in her impeachment trial.

## How it is made

`draw.py` draws the image with PIL (header, a 2x3 grid of story cards, sources
footer). `main.ts` is the entrypoint: it copies `entry.png` to
`/output/entry.png` after checking the competition gate (whole PNG, at most
1 MiB, at most 1024x1024 px). No network, no randomness — two runs write
identical bytes.

```sh
python3 draw.py        # re-render entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see LICENSE.
