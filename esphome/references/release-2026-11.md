# ESPHome 2026.11.3

The [November release](https://esphome.io/blog/2026/11/18/esphome-2026-11/) reduces RAM use, generates C++ control flow for automations and adds UDP fallback for unreliable OTA transfers. [2026.11.3](https://github.com/esphome/esphome/releases/tag/2026.11.3) updates the Docker image to Device Builder 1.28.2 for the orjson security fix. Refresh the image even if your device YAML is unchanged.

## Sensor projects

Start with [five standalone builds](../assets/projects/2026-11/README.md) for paired firmware and Home Assistant examples. Choose from [25 sensor packages and project ideas](../assets/templates/2026-11/README.md). Each entry links to the official guide and tagged driver source.

## Before rebuilding

- Check pinned ESP-IDF versions. ESP32 needs at least 5.1 and ESP32 OpenThread needs at least 5.5.5.
- Set `relation` on each entry under `esphome.devices`. Use `via` for a separate physical device and `child` for a logical part of this node.
- Review [breaking changes](https://esphome.io/changelog/2026.11.0/) before reusing older packages. Removed keys include LVGL's `update_on_release` and Nextion's `dump_device_info`.

## Two sensors, one address, different speeds

[Download the ESP32 example](../assets/templates/tca9548a-dual-speed.yaml). Two BH1750 sensors share their default address on separate TCA9548A channels. The upstream bus runs at 100 kHz. Channel 0 uses 100 kHz and channel 1 requests 400 kHz.

The [component schema and code generator](https://github.com/esphome/esphome/blob/2026.11.3/esphome/components/tca9548a/__init__.py) bind the multiplexer to `main_bus`. Each sensor selects its own `bus_id` through `i2c_id`. Omitting the multiplexer parent can make bus selection ambiguous.

Run `esphome config tca9548a-dual-speed.yaml` before compiling. Check the board pins, multiplexer address, pull-ups and device speed limits against your hardware. The example uses serial logging. If the fast channel is unreliable, test both channels at 100 kHz first.
