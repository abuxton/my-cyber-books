# Stage 1: desk build

**Goal:** a working Pi 5 desktop on the Touch Display 2, mains powered, with the
data NVMe mounted at `/opt/data`.

**New spend:** about £402.

## What you learn

- Flashing and setting up Raspberry Pi OS, SSH and the terminal
- The DSI display connector and powering the screen from GPIO
- NVMe on the M.2 HAT+, partitioning, LUKS and `/etc/fstab`
- Setting the Pi 5 boot order with `rpi-eeprom-config`

## Parts

Pi 5 (4GB), Active Cooler, Touch Display 2, M.2 HAT+ and 1TB NVMe, one USB SSD
(Debian), microSD, official 27W PSU, KKSB display stand, Keychron B11 Pro.
See [hardware/bom.csv](../../hardware/bom.csv) (`stage` column = 1).

## Steps

1. **Bench Pi.** Flash Raspberry Pi OS to microSD, fit the Active Cooler, boot
   from the 27W supply. Enable SSH. Check temperature with
   `vcgencmd measure_temp`.
2. **Screen.** Connect the Touch Display 2 ribbon and its 5V/GND wires, rotate
   to landscape, test touch.
3. **OS drive.** Install Raspberry Pi OS (Debian base) to the USB SSD, add
   `snapd`, set boot order to USB first (`BOOT_ORDER=0xf14`).
4. **Data drive.** Fit the M.2 HAT+ and NVMe. Partition and mount at
   `/opt/data` using [software/storage](../../software/storage/).
5. **Stand.** Mount the Pi on the back of the display in the KKSB stand.

## Done when

- [ ] Boots from the USB SSD with no microSD fitted
- [ ] `/opt/data/shared` and `/opt/data/debian` mount on boot
- [ ] Runs an hour under load below 75°C

## Optional

Lian Li 8.8" strip screen as a status display via the community
`lian-li-linux` driver (x86 packages only, needs building from source on the Pi).
