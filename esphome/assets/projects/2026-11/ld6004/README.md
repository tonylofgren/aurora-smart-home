# Reading nook

[Setup and recovery](../README.md) · [Firmware](firmware.yaml) · [Automation](automation.yaml) · [Dashboard card](card.yaml)

Hi-Link LD6004 on UART0. Power the radar from a dedicated regulated 3.3 V rail rated for at least 1 A. Respect the [module supply and pin requirements](https://esphome.io/components/sensor/ld6004/) including ripple at most 50 mV and switching frequency at least 2 MHz for a DC converter. Keep the ESP on its own supply.

```text
3.3 V radar supply -> LD6004 3V3 (1, 7)
Supply GND --------- LD6004 GND (6, 10) -------- ESP GND
ESP GPIO17 (TX) ---> LD6004 RX0 (3)
ESP GPIO16 (RX) <--- LD6004 TX0 (4)
```

Aim at a chair. Watch for two seconds of detection and thirty seconds of absence before the state changes. Adjust the two delays if passers-by trigger the lamp. The automation only starts after sunset when the lamp is off. Leave the room and check that it switches off. A manual lamp switch-off ends the run. A restart during the wait can leave the lamp on. Switch it off manually if needed. No radar response usually means TX0 and TX2 were confused.

Check these entity IDs in Home Assistant before enabling the automation.

`binary_sensor.reading_nook_presence`, `light.reading_lamp`, `sun.sun`

## Sensor configuration

The [complete firmware](firmware.yaml) also provides the board, logger, Wi-Fi and encrypted API settings. See the [component profile](../../../../../aurora/references/components/motion/ld6004.json), [ESPHome guide](https://esphome.io/components/sensor/ld6004/) and [driver](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/ld6004).

```yaml
uart:
  tx_pin: GPIO17
  rx_pin: GPIO16
  baud_rate: 115200

ld6004:

binary_sensor:
  - platform: ld6004
    target:
      name: Reading nook presence
      filters:
        - delayed_on: 2s
        - delayed_off: 30s
```
