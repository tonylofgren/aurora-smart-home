# Five sensor builds for ESPHome 2026.11.3 and Home Assistant 2026.12

Each folder contains standalone firmware, a connection diagram, calibration steps, a single Home Assistant automation and a dashboard card with 24 hours of history. Start with one USB-powered ESP32 DevKit using an ESP32-WROOM-32 module (`esp32dev`, ESP-IDF), a data cable, jumper leads and the named sensor. The radar and APC1 require suitable external supplies. The weather project assumes an accessible, verified receiver output. Keep the lamp on its existing Home Assistant integration.

| Project and wiring | Firmware | Automation | Dashboard |
|---|---|---|---|
| [Reading light](ld6004/README.md) | [ld6004](ld6004/firmware.yaml) | [Presence with delayed release](ld6004/automation.yaml) | [Card](ld6004/card.yaml) |
| [Bin level](vl53l1x/README.md) | [vl53l1x](vl53l1x/firmware.yaml) | [Calibrated fill alert](vl53l1x/automation.yaml) | [Card](vl53l1x/card.yaml) |
| [Plant shelf](as734x/README.md) | [as734x](as734x/firmware.yaml) | [Low midday PPFD](as734x/automation.yaml) | [Card](as734x/card.yaml) |
| [Kitchen air](apc1/README.md) | [apc1](apc1/firmware.yaml) | [Sustained PM2.5](apc1/automation.yaml) | [Card](apc1/card.yaml) |
| [Garden weather](vevor_dtx/README.md) | [vevor_dtx](vevor_dtx/firmware.yaml) | [Sustained wind](vevor_dtx/automation.yaml) | [Card](vevor_dtx/card.yaml) |

## Installation

1. Read the selected wiring guide first. Match the exact board and sensor revision. Check the [component profiles](../../templates/2026-11/README.md) and confirm all GPIO assignments, voltage levels and available current. GPIO16 and GPIO17 can be occupied by PSRAM on other modules. Disconnect power before wiring.
2. Copy the project to a private directory. Copy [secrets.yaml.example](secrets.yaml.example) there as `secrets.yaml`. Fill in local Wi-Fi details. Use a unique [API encryption key](https://esphome.io/components/api/) per device, generated locally with `python -c "import base64,secrets; print(base64.b64encode(secrets.token_bytes(32)).decode())"`. Never commit the result.
3. Run `esphome config firmware.yaml`, then `esphome compile firmware.yaml`. Review the logs before using `esphome run firmware.yaml` over USB. These builds deliberately use USB for updates. Back up existing firmware and configuration before replacing a device. Give duplicate builds unique node names.
4. Add the node through the [ESPHome integration](https://www.home-assistant.io/integrations/esphome/) with the matching key. Follow the project checks in the serial log and in Developer Tools → States. Replace every sample entity ID in **both** Home Assistant files with the actual registered ID, including any device prefix and lamp ID.
5. Paste `automation.yaml` in the YAML editor for one new automation. Review thresholds and targets before enabling. Four projects use [persistent notifications](https://www.home-assistant.io/integrations/persistent_notification/). Numeric triggers fire on a crossing, and pending duration timers reset on automation reload or restart. The plant project also samples at noon.
6. Paste `card.yaml` into a Manual card. The [history graph](https://www.home-assistant.io/dashboards/history-graph/) needs Recorder to retain the selected entity. Use a temporary threshold near a normal reading to exercise a crossing, check the trace, then restore the intended value.

## Troubleshooting and recovery

If the node is unavailable, check USB logs, Wi-Fi and the encryption key before rewiring. For missing values, compare the bus and sensor variant with the project guide. A graph may be empty until Recorder receives samples. Disable the automation first when troubleshooting. Remove the card and automation, delete the unused integration entry and restore the previous firmware over USB to roll back. Keep credentials private during recovery.
