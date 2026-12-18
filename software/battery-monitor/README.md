# Battery monitor daemon (Pi)

Reads `BATT <millivolts> <percent>` lines from the Arduino Nano
([firmware/battery_monitor](../../firmware/battery_monitor/)) and runs
`systemctl poweroff` once the pack stays below a threshold for several readings.

## Try it

```sh
cd software/battery-monitor
python3 -m venv .venv && . .venv/bin/activate
pip install -e '.[dev]'
pytest
cyberdeck-battery --port /dev/ttyUSB0 --dry-run -v
```

Find the Nano's stable port name with `ls /dev/serial/by-id/`.

## Install as a service

```sh
sudo pip install --break-system-packages .   # or use pipx
sudo cp cyberdeck-battery.service /etc/systemd/system/
sudo nano /etc/systemd/system/cyberdeck-battery.service   # set --port
sudo systemctl enable --now cyberdeck-battery
journalctl -u cyberdeck-battery -f
```

Install it in every OS on the deck (Debian, Kali, test distro), since only one
runs at a time.

## Options

| Flag | Default | Meaning |
|------|---------|---------|
| `--shutdown-mv` | 10200 | Shut down below this (3S LiPo at 3.4V per cell) |
| `--consecutive` | 10 | Low readings in a row before shutdown |
| `--dry-run` | off | Log instead of shutting down |
