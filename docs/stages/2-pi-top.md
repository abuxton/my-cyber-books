# Stage 2: pi-top build

**Goal:** move the Pi 5 into a used pi-top laptop and build the key-switch OS
selector with all three OS drives.

**New spend:** about £202 (£167 to £237 depending on the pi-top price).

## What you learn

- DC-DC power conversion (18V to 5V 5A)
- Reading and modifying someone else's circuit board (the pi-top hub)
- Soldering and testing the OS selector switch with a multimeter

## Buying the pi-top

Look on eBay, £30 to £100. Avoid the pi-top [4] and pi-topCEED (not laptops).

| Model | Recommended? | Notes |
|-------|--------------|-------|
| **pi-top v2 / pi-top [3]** (2017 on) | Yes, first choice | 14" full HD, sliding keyboard over a rail that gives room for the hub and OS selector |
| **pi-top v1 / pi-top [1]** (original, 2015-16) | Yes, if the keyboard form factor appeals | 13.3" 1366 x 768, full-width keyboard and trackpad, roomy shell. Officially Pi 3B/3B+/4; a Pi 5 boots plain Raspberry Pi OS |

### pi-top v1 with a Pi 5: what to expect

- **Works:** booting Raspberry Pi OS, screen, keyboard and trackpad.
- **Patchy or missing:** current pi-top software no longer supports the v1 hub,
  so brightness keys, battery level, the full power-switch behaviour and the
  Pulse speaker add-on don't work out of the box.
- **Fixes:** the same Pi 5 power and micro-HDMI changes as the v2 (below). The
  v1 hub supplies 5V at 3.5A, so use a short, thick USB cable from the hub or
  fit the 5V 5A buck converter.
- **Optional project:** the community
  [Pi-Top-Pico-Hack](https://github.com/DanC1985/Pi-Top-Pico-Hack) wires a
  Raspberry Pi Pico to the hub's header to bring back power-on, battery level
  (over I2C) and brightness buttons. It's work in progress, but a good
  microcontroller project; simulate the Pico side in Wokwi first.

Sources: [pi-top compatibility](https://knowledgebase.pi-top.com/knowledge/compatibility),
[forum thread: pi-top 1 with Raspberry Pi 5](https://forum.pi-top.com/t/pi-top-1-with-raspberry-pi-5/2700).

Must include: hub board, cooling bridge, keyboard and trackpad, 18V charger.
Ask whether the battery still holds a charge and for photos of the screen on.

## Pi 5 modifications (unofficial, both models)

- **Power:** the hub gives 3.5A at most. Fit a 5V 5A buck converter fed from the
  hub's 18V supply.
- **Hub detect (v2/[3]):** bridge the "board detect" pin on the cooling bridge to ground.
- **Video:** micro-HDMI adapter or flexible ribbon to reach the hub.
- Expect battery monitoring and the power switch not to work fully under
  standard Raspberry Pi OS.

## OS selector

Build it here; it moves to the books in stage 3. See
[hardware/wiring/os-selector.md](../../hardware/wiring/os-selector.md).

## Done when

- [ ] Pi 5 runs from the pi-top battery without undervoltage warnings
      (`vcgencmd get_throttled` returns `0x0`)
- [ ] Each key position boots its own OS; turning the key while off is the only
      way to switch
- [ ] Kali and the test distro each see only their own area plus shared
