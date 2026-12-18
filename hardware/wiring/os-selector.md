# OS selector

Three USB OS drives on a USB 3 hub. A 3-position break-before-make key (or
rotary) switch powers exactly one drive, so the Pi only ever sees one bootable
USB drive.

```
                 +-- switch pos 1 --> 5V of cable to Drive 1 (Debian)
hub port 5V -----+-- switch pos 2 --> 5V of cable to Drive 2 (Kali)
                 +-- switch pos 3 --> 5V of cable to Drive 3 (test)

Data (D+/D-, SuperSpeed pairs) and GND stay connected on all three cables.
```

1. On each short USB cable, cut only the red 5V wire. Join the hub side of all
   three into the switch common, and each drive side to its switch position.
2. Before plugging anything in, check with a multimeter: only one position
   shows 5V at a time, and none while turning.
3. Insulate every joint with heatshrink.

Rules: turn the key only with the deck off. Each OS drive gets full-disk LUKS
once the basic deck works.
