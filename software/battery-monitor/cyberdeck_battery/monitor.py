"""Read battery reports from the Nano over USB serial and shut down when low.

The Nano sends one line a second:

    BATT <millivolts> <percent>

The Pi shuts down after the pack has stayed below the threshold for several
readings in a row, so a single noisy reading under load can't trigger it.
"""

from __future__ import annotations

import argparse
import logging
import subprocess
import time
from dataclasses import dataclass

log = logging.getLogger("cyberdeck-battery")


@dataclass(frozen=True)
class Reading:
    millivolts: int
    percent: int


def parse_line(line: str) -> Reading | None:
    """Return a Reading for a BATT line, or None for anything else."""
    parts = line.strip().split()
    if len(parts) != 3 or parts[0] != "BATT":
        return None
    try:
        return Reading(millivolts=int(parts[1]), percent=int(parts[2]))
    except ValueError:
        return None


class ShutdownPolicy:
    """Decide when to shut down: N consecutive readings below the threshold."""

    def __init__(self, shutdown_mv: int, consecutive: int) -> None:
        self.shutdown_mv = shutdown_mv
        self.consecutive = consecutive
        self._low_count = 0

    def update(self, reading: Reading) -> bool:
        if reading.millivolts < self.shutdown_mv:
            self._low_count += 1
        else:
            self._low_count = 0
        return self._low_count >= self.consecutive


def shutdown(dry_run: bool) -> None:
    if dry_run:
        log.warning("battery low: would shut down now (dry run)")
        return
    log.critical("battery low: shutting down")
    subprocess.run(["systemctl", "poweroff"], check=False)


def run(port: str, baud: int, policy: ShutdownPolicy, dry_run: bool) -> None:
    import serial  # pyserial; imported here so tests don't need it

    while True:
        try:
            with serial.Serial(port, baud, timeout=5) as conn:
                log.info("connected to %s", port)
                for raw in conn:
                    reading = parse_line(raw.decode("ascii", errors="replace"))
                    if reading is None:
                        continue
                    log.debug("pack %d mV (%d%%)", reading.millivolts, reading.percent)
                    if policy.update(reading):
                        shutdown(dry_run)
                        if not dry_run:
                            return
        except serial.SerialException as exc:
            log.error("serial error on %s: %s; retrying in 5s", port, exc)
            time.sleep(5)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", default="/dev/ttyUSB0", help="Nano serial port")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument(
        "--shutdown-mv",
        type=int,
        default=10200,
        help="shut down below this pack voltage in mV (default: 3S LiPo, 3.4V/cell)",
    )
    parser.add_argument(
        "--consecutive", type=int, default=10, help="low readings in a row before shutdown"
    )
    parser.add_argument("--dry-run", action="store_true", help="log instead of shutting down")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )
    run(args.port, args.baud, ShutdownPolicy(args.shutdown_mv, args.consecutive), args.dry_run)


if __name__ == "__main__":
    main()
