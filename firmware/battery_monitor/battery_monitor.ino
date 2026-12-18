// Cyberdeck battery monitor (Arduino Nano)
//
// Reads the battery pack voltage through a resistor divider on A0 and reports
// it to the Raspberry Pi over USB serial, once a second:
//
//   BATT <millivolts> <percent>
//
// The Pi daemon (software/battery-monitor) decides when to shut down. The Nano
// only measures and reports, and lights the LOW LED as a visual warning.
//
// Wiring (see hardware/wiring/power.md):
//   Pack + --[R1 100k]--+--[R2 33k]-- GND
//                       |
//                       A0
//   LOW LED: D3 -> 220R -> LED -> GND
//
// In the Wokwi simulation a potentiometer stands in for the divider output.

const uint8_t PIN_BATTERY = A0;
const uint8_t PIN_LOW_LED = 3;

// Divider resistors in ohms. Measure yours with a multimeter and update these.
const float R1 = 100000.0;
const float R2 = 33000.0;

// ADC reference voltage. The Nano's 5V rail when powered from the Pi's USB is
// rarely exactly 5.00V: measure it and set this to calibrate.
const float VREF = 5.0;

// Pack limits in millivolts. Defaults assume a 3S LiPo (3 cells in series).
const long PACK_EMPTY_MV = 9900;   // 3.3V per cell
const long PACK_FULL_MV = 12600;   // 4.2V per cell
const long PACK_LOW_MV = 10500;    // 3.5V per cell: LOW LED on

const uint8_t SAMPLES = 16;
const unsigned long REPORT_INTERVAL_MS = 1000;

long readPackMillivolts() {
  long total = 0;
  for (uint8_t i = 0; i < SAMPLES; i++) {
    total += analogRead(PIN_BATTERY);
    delay(2);
  }
  float adc = total / (float)SAMPLES;
  float pinVolts = adc * VREF / 1023.0;
  float packVolts = pinVolts * (R1 + R2) / R2;
  return (long)(packVolts * 1000.0 + 0.5);
}

int percentFromMillivolts(long mv) {
  if (mv <= PACK_EMPTY_MV) return 0;
  if (mv >= PACK_FULL_MV) return 100;
  return (int)((mv - PACK_EMPTY_MV) * 100L / (PACK_FULL_MV - PACK_EMPTY_MV));
}

void setup() {
  pinMode(PIN_LOW_LED, OUTPUT);
  Serial.begin(115200);
  Serial.println(F("HELLO cyberdeck-battery-monitor 1"));
}

void loop() {
  long mv = readPackMillivolts();
  int pct = percentFromMillivolts(mv);
  digitalWrite(PIN_LOW_LED, mv < PACK_LOW_MV ? HIGH : LOW);

  Serial.print(F("BATT "));
  Serial.print(mv);
  Serial.print(' ');
  Serial.println(pct);

  delay(REPORT_INTERVAL_MS);
}
