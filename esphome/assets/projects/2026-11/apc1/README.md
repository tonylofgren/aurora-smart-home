# Kitchen air

[Setup and recovery](../README.md) · [Firmware](firmware.yaml) · [Automation](automation.yaml) · [Dashboard card](card.yaml)

Use the [ScioSense APC1 datasheet, pages 10–11](https://www.sciosense.com/wp-content/uploads/2024/07/APC1-Datasheet.pdf#page=10). The fan requires 5 V and the UART uses 3.3 V logic.

```text
Regulated 5 V ------> APC1 VCC (1)
Supply GND ---------- APC1 GND (2) -------- ESP GND
ESP GPIO17 (TX) ----> APC1 UART_RX (4)
ESP GPIO16 (RX) <---- APC1 UART_TX (5)
```

Leave unused SET and RESET open and keep pins 7 and 8 disconnected. Verify the inlet and outlet are clear. Record an ordinary kitchen baseline and compare it with the 30-second ambient PM2.5 averages after cooking. Adjust the threshold in µg/m³ for trend notification only. This is not a health threshold. If readings stop, check both UART lines and confirm active measurement mode.

Check these entity IDs in Home Assistant before enabling the automation.

`sensor.kitchen_fine_particles`, `sensor.kitchen_humidity`

## Sensor configuration

The [complete firmware](firmware.yaml) also provides the board, logger, Wi-Fi and encrypted API settings. See the [component profile](../../../../../aurora/references/components/air-quality/apc1.json), [ESPHome guide](https://esphome.io/components/sensor/apc1/) and [driver](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/apc1).

```yaml
uart:
  tx_pin: GPIO17
  rx_pin: GPIO16
  baud_rate: 9600

sensor:
  - platform: apc1
    pm_2_5:
      name: Kitchen fine particles
      filters:
        - throttle_average: 30s
        - timeout: 2min
    humidity:
      name: Kitchen humidity
```
