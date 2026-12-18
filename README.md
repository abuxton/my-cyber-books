# my-cyber-books

A Raspberry Pi 5 cyberdeck that ends up living inside three Sprawl-era hardbacks.

This is a learning project: each build stage teaches one new skill (Linux setup,
power electronics, enclosures, Arduino) before the next. No 3D printer is used.
Cases are bought, salvaged or cut by hand, and code is only written where the
hardware needs it.

## The finished deck: the "Sprawl stack"

Three hardbacks stacked spine to spine, joined with magnets and dowels:

| Book | Role | Holds |
|------|------|-------|
| **Neuromancer** (top) | Lid | Raspberry Pi Touch Display 2 (7") inside the front cover |
| **Count Zero** (middle) | Computer | Pi 5 + Active Cooler, M.2 HAT+ with data NVMe, port panel and OS key switch on the fore-edge |
| **Mirrorshades** (bottom) | Power | LiPo pack, fuse, 5V 5A converter, USB hub with three OS drives, Arduino Nano battery monitor |

Closed it is about 75 mm thick on a 146 x 218 mm footprint. A Keychron B11 Pro
folding keyboard lives outside the books.

## Build stages

The deck is built three times, carrying parts forward:

1. **[Desk build](docs/stages/1-desk-build.md)**: Pi 5 on the back of the Touch
   Display 2 in a KKSB stand, mains powered. One OS drive plus the data NVMe.
2. **[pi-top build](docs/stages/2-pi-top.md)**: the Pi 5 moved into a used
   pi-top laptop (v2/[3] preferred, v1 also works), with the key-switch OS selector and all three OS drives.
3. **[Sprawl stack](docs/stages/3-sprawl-stack.md)**: everything moved into the
   books, with its own battery and the Arduino battery monitor.

## Storage and operating systems

- **Data**: NVMe SSD on PCIe, mounted at `/opt/data`, never booted. Each OS gets
  its own LUKS-encrypted area plus a shared area.
- **OS drives**: three internal USB SSDs (Debian with snaps, Kali, a test
  distro). A break-before-make key switch powers exactly one at a time.
- **Quick trials**: microSD.

See [docs/storage.md](docs/storage.md).

## Repository layout

```
docs/                 Stage guides, storage, safety, build log
docs/diagrams/        Archify illustrations (HTML + JSON source)
hardware/             Parts list (bom.csv), wiring notes, case notes
firmware/             Arduino sketches, each with a Wokwi simulation
software/             Code that runs on the Pi (battery daemon, storage setup)
.github/              CI and issue templates
```

## Tools

- **[Wokwi](https://wokwi.com)** simulates the Arduino circuits before anything
  is soldered. Each sketch in `firmware/` has a `diagram.json` and `wokwi.toml`;
  open the folder in VS Code with the Wokwi extension, or paste into wokwi.com.
- **[Archify](https://github.com/tt-a1i/archify)** draws the system, power and
  boot-flow illustrations. See [docs/diagrams](docs/diagrams/).
- **CI** compiles the firmware, runs it in Wokwi (once a `WOKWI_CLI_TOKEN`
  secret is added) and tests the Pi software.

## Getting started

- Read [docs/safety.md](docs/safety.md) before touching lithium batteries.
- Track progress with the GitHub issue templates ("Build step" and "Parts order").
- Log what you did and learned in [docs/build-log/](docs/build-log/).

The full, priced build plan (UK, December 2026) lives in a separate planning
doc; [hardware/bom.csv](hardware/bom.csv) is the working copy of the parts list.

## Status

Planning. Nothing bought yet.
