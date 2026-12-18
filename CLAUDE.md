# Notes for AI assistants

- Owner is a hobbyist learning electronics; explain hardware steps plainly and
  flag anything involving mains or lithium batteries. Point to docs/safety.md.
- UK project: prices in GBP, UK shops (The Pi Hut first).
- No 3D printer. Cases are bought, salvaged (books, pi-top) or hand-cut.
- Microcontroller circuits: keep a Wokwi `diagram.json` + `wokwi.toml` beside
  each sketch in `firmware/`, and keep them in step with the code.
- System and flow illustrations: use Archify; save HTML + JSON source in
  `docs/diagrams/`.
- Python on the Pi: standard library plus pyserial where possible; tests run
  without hardware (`pytest` in each package).
- Keep `hardware/bom.csv` as the single parts list.
