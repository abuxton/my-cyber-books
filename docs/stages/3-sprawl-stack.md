# Stage 3: the Sprawl stack

**Goal:** move everything into three hardbacks with its own battery and an
Arduino Nano battery monitor that shuts the Pi down safely.

**New spend:** about £182.

## What you learn

- Hollowing and reinforcing books, bookbinding repairs
- LiPo battery safety, fusing and DC-DC conversion
- Arduino: reading a voltage divider and talking to the Pi over USB serial
- Venting and heat management in a closed case

## Layout

| Book | Holds | Notes |
|------|-------|-------|
| Neuromancer (lid) | Touch Display 2 in a 15 mm cavity | Ribbon loops round the spine hinge into Count Zero |
| Count Zero (middle) | Pi 5, Active Cooler, M.2 HAT+ + NVMe | Fore-edge: key switch, USB test port, microSD extension, power button. Vent on the tail edge, 30 mm fan |
| Mirrorshades (bottom) | LiPo, fuse, 5V 5A converter, USB hub + 3 OS drives, Arduino Nano | Aluminium divider; hatch in the back cover |

Case details: [hardware/case/sprawl-stack.md](../../hardware/case/sprawl-stack.md).
Power wiring: [hardware/wiring/power.md](../../hardware/wiring/power.md).

## Software

- Nano sketch: [firmware/battery_monitor](../../firmware/battery_monitor/)
- Pi daemon: [software/battery-monitor](../../software/battery-monitor/)

## Done when

- [ ] Runs on battery for a measured time with the lid closed and stays below 75°C
- [ ] Pi shuts down cleanly when the battery hits the low threshold
- [ ] Books separate for maintenance without cutting anything
- [ ] Never charged inside the closed stack
