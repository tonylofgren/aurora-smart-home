# Plant shelf

[Setup and recovery](../README.md) · [Firmware](firmware.yaml) · [Automation](automation.yaml) · [Dashboard card](card.yaml)

Use the [Adafruit AS7341 breakout](https://learn.adafruit.com/adafruit-as7341-10-channel-light-color-sensor-breakout/pinouts) at 0x39. Its regulator and level shifting matter. The bare chip uses 1.8 V.

Keep orientation and height fixed. Compare the six-sample PPFD mean with a reference meter at canopy level, then adjust the notification threshold for this setup. Lux and PPFD measure different quantities. Check for saturated channels before changing [gain or calibration](https://esphome.io/components/sensor/as734x/). The example evaluates the low-light condition at noon and on subsequent downward crossings until 14:00 local time. Cover and uncover the sensor to check the graph.

```text
ESP 3V3 ------------ VIN on breakout
ESP GND ------------ GND
ESP GPIO21 --------- SDA
ESP GPIO22 --------- SCL
```

Check these entity IDs in Home Assistant before enabling the automation.

`sensor.shelf_ppfd`, `sensor.shelf_illuminance`

## Sensor configuration

The [complete firmware](firmware.yaml) also provides the board, logger, Wi-Fi and encrypted API settings. See the [component profile](../../../../../aurora/references/components/light/as734x.json), [ESPHome guide](https://esphome.io/components/sensor/as734x/) and [driver](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/as734x).

```yaml
i2c:
  sda: GPIO21
  scl: GPIO22

as734x:
  type: AS7341
  update_interval: 10s

sensor:
  - platform: as734x
    illuminance:
      name: Shelf illuminance
    ppfd:
      name: Shelf PPFD
      filters:
        - sliding_window_moving_average:
            window_size: 6
            send_every: 1
        - timeout: 45s
```
