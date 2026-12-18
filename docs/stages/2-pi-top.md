# Stage 2: pi-top build

**Goal:** move the Pi 5 into a used pi-top laptop and build the key-switch OS
selector with all three OS drives.

**New spend:** about £202 (£167 to £237 depending on the pi-top price).

## What you learn

- DC-DC power conversion (18V to 5V 5A)
- Reading and modifying someone else's circuit board (the pi-top hub)
- Soldering and testing the OS selector switch with a multimeter

## Buying the pi-top

Look for a **pi-top v2 / pi-top [3]** (preferred) or original pi-top on eBay,
£30 to £100. Avoid the pi-top [4] and pi-topCEED (not laptops).

Must include: hub board, cooling bridge, keyboard and trackpad, 18V charger.
Ask whether the battery still holds a charge and for photos of the screen on.

## Pi 5 modifications (unofficial)

- **Power:** the hub gives 3.5A at most. Fit a 5V 5A buck converter fed from the
  hub's 18V supply.
- **Hub detect:** bridge the "board detect" pin on the cooling bridge to ground.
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
