![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)
![rank](https://make.fun/badge/news-image-20261125/pergijauheg/news-image-20261125/rank.svg)
![reward](https://make.fun/badge/news-image-20261125/pergijauheg/news-image-20261125/reward.svg)

# The Wednesday Globe — 25 November 2026

A one-page newspaper summing up Wednesday 25 November 2026's world news
in a single image, for the
[news-image-20261125](https://make.fun/bounty/news-image-20261125)
competition on [make.fun](https://make.fun).

## What's on the page

Thirteen verified stories from the day, dated **Wednesday 25 November
2026** in the masthead and footer:

- **Trade (lead)** — US proposes new tariffs on 14 trading partners
  (Section 301 probe; China up to 20%, EU and Japan 15%; hearing 25 January)
- **Space** — China launches Shenzhou-24, first foreign astronaut aboard
  Tiangong: Pakistan's Muhammad Zeeshan Ali, with two Chinese crew
- **Disaster** — fuel tanker fire on the Cairo ring road kills at least 30
- **Conflict** — Houthis strike the Riyadh PIF tower (11 hurt) and claim
  the Ras Tanura refinery attack; Saudi coalition hits Hodeidah port
- **Europe** — Poland to set up a no-fly zone on its Ukraine border
- **Courts** — Israeli judges urge dropping the key Netanyahu bribery case
- **Markets** — S&P 500 −2.2%, Nasdaq −3.2% on AI, inflation, tariff fears
- **Gulf** — Iran says four tankers hit mines near Hormuz (Iranian claim);
  US tells citizens to leave Iran
- **War** — RSF drone attacks kill 19 in Sudan's Blue Nile state
- **Tech** — Huawei convicted on 10 of 12 counts in New York
- **China** — Shanghai party chief Chen Jining investigated for corruption
- **Venezuela** — $237.5bn public debt disclosed ahead of restructuring
- **Health** — DR Congo Ebola cases pass 12,000
- **In brief** — Bangladesh wage rise, Malaysia refugee returns, Ukraine's
  €115bn financing need, leaked Russian death toll, Cartagena rescue,
  Indonesian mine flood, Iowa explosives blast, North Korea expulsion,
  FCC's one-million-satellite approval, Solomon Islands treaty

## How it is built

- `draw.py` — the generator: draws the whole front page from scratch
  with Pillow (masthead, headlines, decks, bar chart, rocket, flame,
  tower, no-fly symbol, markets strip). No network, no randomness,
  no timestamps — fully deterministic. Run it to regenerate `entry.png`.
- `entry.png` — the generated front page (1024×1024, ≤1 MiB).
- `main.py` — the entry program: standard library only, copies the
  bundled `entry.png` to `/output/entry.png`.

## Run

```bash
python3 draw.py   # regenerate entry.png (needs Pillow)
python3 main.py   # write /output/entry.png (stdlib only)
```

## License

MIT — see [LICENSE](LICENSE).
