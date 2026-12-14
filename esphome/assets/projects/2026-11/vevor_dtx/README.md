# Garden weather

[Setup and recovery](../README.md) · [Firmware](firmware.yaml) · [Automation](automation.yaml) · [Dashboard card](card.yaml)

Use an existing accessible low-voltage DTX output on a compatible Vevor receiver. This reads the console's data signal. It cannot receive the outdoor radio transmission itself. Check [ESPHome wiring and timing](https://esphome.io/components/vevor_dtx/) for your revision.

```text
Independently powered receiver GND -------- ESP GND
Verified 3.3 V DTX output --- 47 kOhm ---> ESP GPIO27
```

Stop if the signal voltage or isolation is unknown. A series resistor alone cannot translate 5 V logic. Compare temperature, humidity and wind with the console, then set the observed `station_id` under `vevor_dtx` if multiple transmitters appear. The chart uses Recorder history. Values expire after ten minutes without updates. Check the signal source if the dashboard shows gaps. Use the wind alert for observation only.

Check these entity IDs in Home Assistant before enabling the automation.

`sensor.garden_wind`, `sensor.garden_temperature`, `sensor.garden_humidity`

## Sensor configuration

The [complete firmware](firmware.yaml) also provides the board, logger, Wi-Fi and encrypted API settings. See the [component profile](../../../../../aurora/references/components/weather/vevor-dtx.json), [ESPHome guide](https://esphome.io/components/vevor_dtx/) and [driver](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/vevor_dtx).

```yaml
remote_receiver:
  id: weather_input
  pin: GPIO27
  filter: 20us
  idle: 3ms

vevor_dtx:
  receiver_id: weather_input

sensor:
  - platform: vevor_dtx
    temperature:
      name: Garden temperature
      filters:
        - timeout: 10min
    wind_speed:
      name: Garden wind
      filters:
        - timeout: 10min
    humidity:
      name: Garden humidity
      filters:
        - timeout: 10min
```
