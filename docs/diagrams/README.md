# Diagrams

Two tools, two jobs:

| Tool | Used for | Lives in |
|------|----------|----------|
| [Wokwi](https://wokwi.com) | Circuits with a microcontroller: simulate before soldering | `firmware/<sketch>/diagram.json` + `wokwi.toml` |
| [Archify](https://github.com/tt-a1i/archify) | System, software and flow illustrations (interactive HTML) | this folder |

## Archify

Archify is an open-source AI agent skill: you describe a system to Claude Code
(or another coding agent) and it writes a self-contained, interactive HTML
diagram. Install it once, for this project only, then ask for a diagram:

```text
Use Archify to draw an architecture diagram of the cyberdeck from docs/ and
hardware/, and save it to docs/diagrams/.
```

Keep each diagram's HTML **and** its JSON source here, named after what it shows,
so it can be regenerated when the design changes. Open the HTML in a browser;
GitHub won't render it inline, so also export a PNG for the README.

### Planned diagrams

| File | Type | Shows |
|------|------|-------|
| `deck-architecture` | architecture | Books, boards, drives and how they connect |
| `power-flow` | dataflow | LiPo -> fuse -> converter -> Pi, divider -> Nano -> Pi |
| `boot-and-os-selection` | sequence | Key switch position -> USB drive -> boot -> LUKS unlock -> /opt/data mounts |
| `battery-shutdown` | sequence | Nano report -> daemon -> threshold -> poweroff |
| `build-roadmap` | timeline | Stage 1 desk -> stage 2 pi-top -> stage 3 books |
| `data-layout` | tree | /opt/data shared, debian, kali and which OS can see each |
