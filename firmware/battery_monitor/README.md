# Battery monitor (Arduino Nano)

Measures the battery pack through a resistor divider and reports it to the Pi
over USB serial. The Pi side is [software/battery-monitor](../../software/battery-monitor/).

## Serial protocol (115200 baud)

```
HELLO cyberdeck-battery-monitor 1     once, at start-up
BATT 11840 71                         every second: pack millivolts, percent
```

## Build

With the [Arduino IDE](https://www.arduino.cc/en/software): open
`battery_monitor.ino`, board **Arduino Nano**, upload.

With `arduino-cli`:

```sh
arduino-cli core install arduino:avr
arduino-cli compile --fqbn arduino:avr:nano --output-dir build .
```

Clone Nanos often need the old bootloader: `--fqbn arduino:avr:nano:cpu=atmega328old`.

## Simulate in Wokwi

`diagram.json` and `wokwi.toml` describe a Wokwi simulation. A potentiometer
stands in for the battery divider: turn it down and the LOW LED lights and the
serial output drops.

- **VS Code:** install the Wokwi extension, compile with `arduino-cli` as above,
  then run "Wokwi: Start Simulator" with this folder open.
- **Browser:** create a new Arduino Nano project at wokwi.com, paste in
  `battery_monitor.ino` and `diagram.json`.

## Calibrate

Measure R1, R2 and the Nano's 5V pin with a multimeter and update `R1`, `R2`
and `VREF`. Then compare the reported `BATT` value with the multimeter on the
pack. Set the `PACK_*` limits for your pack's cell count.
