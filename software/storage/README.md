# Data drive (/opt/data)

The NVMe on the M.2 HAT+ is never booted. It holds one shared area and one
LUKS-encrypted area per OS.

| Partition | Size (1TB drive) | Format | Mounted at | Used by |
|-----------|------------------|--------|------------|---------|
| p1 shared | 300G | ext4 | `/opt/data/shared` | every OS (`noexec` on Kali and test) |
| p2 debian | 350G | LUKS2 + ext4 | `/opt/data/debian` | Debian only |
| p3 kali | 350G | LUKS2 + ext4 | `/opt/data/kali` | Kali only |

> These commands **erase the drive**. Check the device name with `lsblk` first:
> the NVMe is normally `/dev/nvme0n1`.

## One-time setup (from the Debian OS)

```sh
sudo parted /dev/nvme0n1 -- mklabel gpt \
  mkpart shared ext4 1MiB 300GiB \
  mkpart debian 300GiB 650GiB \
  mkpart kali 650GiB 100%

sudo mkfs.ext4 -L shared /dev/nvme0n1p1

sudo cryptsetup luksFormat /dev/nvme0n1p2      # Debian passphrase
sudo cryptsetup open /dev/nvme0n1p2 data-debian
sudo mkfs.ext4 -L debian /dev/mapper/data-debian

# Do p3 from Kali later, so only Kali ever knows its passphrase.
```

## Mounting in each OS

Get UUIDs with `sudo blkid`, then add the lines from [fstab.example](fstab.example)
and [crypttab.example](crypttab.example) for that OS only.

Strict snaps can't see `/opt`. For snap apps, bind-mount, for example:
`/opt/data/shared  /media/shared  none  bind  0 0`.

## Boot order

```sh
sudo rpi-eeprom-config --edit
# BOOT_ORDER=0xf14   (USB first, then microSD; NVMe never tried)
```
