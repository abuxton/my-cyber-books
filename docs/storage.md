# Storage and operating systems

Each OS lives on its own drive and only one runs at a time. The data NVMe is
never booted.

| Role | Drive | Chosen by | Data access |
|------|-------|-----------|-------------|
| Daily: Raspberry Pi OS (Debian) + snaps | USB SSD 1 | Key position 1 | `/opt/data/debian` (LUKS) + shared |
| Tooling: Kali | USB SSD 2 | Key position 2 | `/opt/data/kali` (LUKS) + shared (`noexec`) |
| Testing other distros | USB SSD 3 | Key position 3 | Shared only, read-only by default |
| Quick trials / rescue | microSD | Hold Space at power-on, then 1 | None |
| Data | NVMe on M.2 HAT+ (PCIe) | Never booted | Mounted at `/opt/data` |

## Rules

- Only one USB OS drive powered at a time (a Pi 5 can fail to boot with two
  bootable USB drives attached).
- Keep the data NVMe on PCIe, never in a USB enclosure.
- Boot order: `BOOT_ORDER=0xf14` (USB, then microSD). Check with
  `rpi-eeprom-config`.
- Mount by UUID. Each OS only holds the passphrase for its own LUKS area.
- Strict snaps can't see `/opt`; bind-mount data into `/media` or `/mnt` for them.
- Kali on Pi 5: the Pi's built-in Wi-Fi can't do monitor mode, add a USB adapter.

Scripts and fstab examples: [software/storage](../software/storage/).
