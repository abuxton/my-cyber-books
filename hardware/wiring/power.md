# Power wiring

## Stage 1: mains

Official 27W USB-C PSU straight into the Pi 5. Touch Display 2 takes 5V and GND
from the GPIO header (pins 2/4 and 6).

## Stage 2: pi-top

pi-top 18V supply -> 5V 5A buck converter -> Pi 5 USB-C. Bridge the cooling
bridge's board-detect pin to ground so the hub enables its outputs.

## Stage 3: Sprawl stack (Mirrorshades)

```
LiPo pack (+) -> inline fuse -> DC-DC converter (5V 5A, USB-C PD) -> Pi 5 USB-C
            |
            +--> R1 100k --+-- R2 33k --> GND
                           |
                        Nano A0

Nano USB <-> Pi USB (power + serial)
Nano D3 -> 220R -> LOW LED -> GND
```

- Fuse as close to the pack (+) as possible.
- Divider ratio (R1+R2)/R2 = 4.03, so a 20V input gives 4.96V on A0. Keep the pack
  below 20V (fine for 3S and 4S LiPo).
- Pack GND and Nano GND must be common (they are, via the Pi's USB).
- Charge outside the books. See [docs/safety.md](../../docs/safety.md).

Simulate the Nano side first in Wokwi:
[firmware/battery_monitor](../../firmware/battery_monitor/).
