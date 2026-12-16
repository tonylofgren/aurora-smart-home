# ESPHome 2026.12.0 bench examples

Choose one package per test. See the [upgrade guide](../../../references/release-2026-12.md) and [tagged driver schemas](https://github.com/esphome/esphome/tree/2026.12.0/esphome/components). These examples target ESP32-DevKitC with ESP32-WROOM-32 and ESP-IDF, except for the USB example. Confirm the exact board, supply, logic levels and pin availability before wiring. UART TX connects to RX and vice versa.

Save this as `bench.yaml` beside the packages. Change the include to select a different test. For USB use `esp32-s3-devkitc-1`. Add the prerequisites in the table before validation.

```yaml
esphome:
  name: bench
esp32:
  board: esp32dev
  framework:
    type: esp-idf
packages:
  test: !include gy39.yaml
```

Run `esphome config bench.yaml` followed by `esphome compile --only-generate bench.yaml`. These checks validate configuration and generate C++ without flashing.

**Power hardware** — Charger and PMIC drivers can write registers on startup even when only sensors are exposed. Review all defaults against the board, battery and power path before powering up. Keep batteries disconnected during initial configuration review. Never connect a non-isolated mains meter to a USB development board.

| Package | Device or feature | First check |
| --- | --- | --- |
| [gy39.yaml](gy39.yaml) | GY-39 and derivative | Use I²C mode at 0x5B. Shade the light sensor, then warm the probe gradually. The hourly slope needs successive readings. |
| [climate.yaml](climate.yaml) | BMP3xx and SCD4x | Co-locate both probes. Temperatures of 20 and 23 °C give 21 °C with the example weights. Check the 420 ppm calibration assumption before use. |
| [sen66.yaml](sen66.yaml) | SEN66 | Check stable CO₂ first. The calibration script is manual. Pass a known reference concentration only after meeting the manufacturer's conditioning requirements. |
| [senseair.yaml](senseair.yaml) | Senseair | Verify the model supports ABC and regularly sees fresh air before calling the weekly baseline script. |
| [bthome.yaml](bthome.yaml) | Mi thermometer | Set thermometer_mac and thermometer_bindkey in secrets.yaml for an encrypted BTHome device. Compare readings against its display. |
| [vl6180x.yaml](vl6180x.yaml) | VL6180X | Slide a card into a slot and check range and ambient light together. Default address 0x29 conflicts with many ToF modules. |
| [vl53l4cx.yaml](vl53l4cx.yaml) | VL53L4CX | Place two targets at different depths. Compare nearest with farthest in a second run. Use a bus rated for 400 kHz. |
| [ld2451.yaml](ld2451.yaml) | LD2451 | Connect radar TX to GPIO16. Compare target count with target_1 speed and range. Approaching targets have negative speed. Slots run through target_5. |
| [ld2450.yaml](ld2450.yaml) | LD2450 | Press the diagnostic button and compare the next ten seconds of XY values against filtered readings. |
| [gps.yaml](gps.yaml) | NMEA receiver | Check satellite count outdoors. The three extra flags enable data access in code, they do not create three additional entities. |
| [ads131m0x.yaml](ads131m0x.yaml) | ADS131M02 | Verify clock and DRDY, then apply a known low-level AC test signal to channel 0 and compare RMS against a meter. |
| [ina226.yaml](ina226.yaml) | INA226 | Check bus voltage on a low-voltage test rail. Verify the ALERT output at the example 3.5 V threshold and clear the latch after the voltage falls. |
| [bl0939.yaml](bl0939.yaml) | BL0939 | Use an isolated test fixture. Compare idle and known low-load power before adopting the example anti-creep setting. |
| [bq25820.yaml](bq25820.yaml) | BQ25820 | Compare input and system readings to a meter. Check both sense resistors before interpreting current. Charging and MPPT are off. |
| [bq25896.yaml](bq25896.yaml) | BQ25896 via SY6970 | Compare VBUS and system rail readings independently with ADC enabled. Charging is disabled. |
| [npm1300.yaml](npm1300.yaml) | nPM1300 | Compare battery telemetry against a meter and watch die temperature during startup. |
| [tps65185.yaml](tps65185.yaml) | TPS65185 | Supply panel_vcom under substitutions from the exact panel specification. Verify sequencing and pin mapping before checking temperature. |
| [sx126x.yaml](sx126x.yaml) | SX1262 | Check DIO1, BUSY and RF switch wiring. Record the idle noise floor on a locally permitted channel. |
| [sx127x.yaml](sx127x.yaml) | SX127x | Check DIO0 and compare noise at the same frequency and antenna position as the SX1262. |
| [wifi_info.yaml](wifi_info.yaml) | Wi-Fi channel | Include your existing Wi-Fi configuration. Compare the channel with the connected access point. |
| [tinyusb_keyboard.yaml](tinyusb_keyboard.yaml) | TinyUSB keyboard | Use ESP32-S3-DevKitC-1 with native USB. Toggle each host lock indicator and watch the binary sensors. |
| [duco.yaml](duco.yaml) | Duco | Verify the node address before comparing network type, node type, firmware, uptime and errors against the controller. |
| [runtime.yaml](runtime.yaml) | Duty time | Call import_runtime with elapsed_seconds set to 3600 for one hour. Connect start and stop actions to the actual pump events. |
| [recovery.yaml](recovery.yaml) | Stored YAML and API sync | Configure Wi-Fi and define api_encryption_key in secrets.yaml. Watch the log after a client sync. Inspect recovered content before sharing it. |
