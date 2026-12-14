# Storage bin

[Setup and recovery](../README.md) · [Firmware](firmware.yaml) · [Automation](automation.yaml) · [Dashboard card](card.yaml)

Use the [Adafruit VL53L1X breakout](https://learn.adafruit.com/adafruit-vl53l1x/pinouts) at 0x29. Keep its field of view clear of the bin rim.

Wire as shown below. Flash once with both substitutions at zero. Read Bin headroom in metres with the bin empty and again at the desired full mark. Enter those distances as `empty_m` and `full_m` and reflash. The fill sensor stays unknown until empty > full > 0. For a test with 0.80 m empty and 0.20 m full, 0.50 m should give 50%. The five-reading median rejects short spikes. A sloping surface gives a local height estimate, not a volume measurement. A missing reading calls for checking alignment and the [sensor range](https://esphome.io/components/sensor/vl53l1x/).

```text
ESP 3V3 ------------ VIN on breakout
ESP GND ------------ GND
ESP GPIO21 --------- SDA
ESP GPIO22 --------- SCL
```

Check these entity IDs in Home Assistant before enabling the automation.

`sensor.bin_fill`, `sensor.bin_headroom`

## Sensor configuration

The [complete firmware](firmware.yaml) also provides the board, logger, Wi-Fi and encrypted API settings. See the [component profile](../../../../../aurora/references/components/motion/vl53l1x.json), [ESPHome guide](https://esphome.io/components/sensor/vl53l1x/) and [driver](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/vl53l1x).

```yaml
substitutions:
  # Measure both distances in metres before enabling level notifications.
  empty_m: "0.0"
  full_m: "0.0"

i2c:
  sda: GPIO21
  scl: GPIO22

sensor:
  - platform: vl53l1x
    id: headroom
    name: Bin headroom
    update_interval: 2s
    filters:
      - median:
          window_size: 5
          send_every: 1
          send_first_at: 1
      - timeout: 15s

  - platform: template
    name: Bin fill
    unit_of_measurement: "%"
    state_class: measurement
    accuracy_decimals: 0
    update_interval: 5s
    lambda: |-
      const float empty = ${empty_m};
      const float full = ${full_m};
      const float distance = id(headroom).state;
      if (!(empty > full && full > 0 && distance > 0 && std::isfinite(distance))) return NAN;
      return clamp(100.0f * (empty - distance) / (empty - full), 0.0f, 100.0f);
```
