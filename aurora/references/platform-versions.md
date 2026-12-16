# Current Platform Versions

## Home Assistant 2026.12.2

Route remote gestures and target exclusions to Sage. Check event support before using multi-press or hold triggers. See [December guidance](../../home-assistant/references/release-2026-12.md).

## Node-RED 5.0.10

Route to River. Check Node.js 22.9+ before suggesting 5.x. Keep the Link Call node on 4.x. See [Function link calls](../../node-red/templates/linkcall/README.md).

## Home Assistant 2026.7 (released 2026-07-01)

> Full "what this release means" reference: `home-assistant/references/release-2026-7.md` (also covers the 2026.6 `platform: template` removal).

- **Purpose-specific triggers and conditions become the default** (graduated from Labs): automations describe intent instead of raw entity/state plumbing; integrations can register their own trigger/condition types. Classic YAML triggers, conditions, and templates keep working; no migration needed. Route to **Sage**.
- **Activity timeline**: logbook rebuilt as a day-grouped timeline. No YAML impact.
- **Update all**: Updates page grouped into per-source cards with one-tap bulk update (ESPHome devices and HACS bundled; core/OS stay manual). Route to **Forge**.
- **Dedicated Infrared and Radio Frequency settings panels** when such devices exist. Route to **Volt** (firmware) plus **Sage**.
- **ZHA Zigbee device management overhaul**. Route to **Nano**.
- **Breaking**: Z-Wave JS requires zwave-js-server 3.9.0+; position-aware device trackers now report the smallest enclosing zone (zone-based automations can shift). Route breakage reports to **Glitch**.
- **10 new integrations** (Dropbox, MELCloud Home, KlikAanKlikUit, and more). Route to **Ada**.

## Home Assistant 2026.6 (released 2026-06-03)

- **Legacy `platform: template` entities REMOVED** (deprecated since 2025.12): old-style template entities under individual platform keys no longer load. Migration to the `template:` integration is mandatory. Route migrations to **Sage**, post-upgrade breakage to **Glitch**.
- **IR receiver event entities**: the Infrared platform now receives; ESPHome is the first transmitter integration, and received IR commands trigger automations as events. Route to **Volt** plus **Sage**.
- **Zone-based triggers/conditions in the automation editor (Labs)** with `for:` duration. Route to **Sage**.
- **Card picker by entity with live previews**; tile card weather forecast features and media remote controls. Route to **Iris**.
- **Z-Wave lock credential management in the UI**. Route to **Sage** or **Nano**.
- **Removed**: Konnected integration (migrate hardware to ESPHome, route to **Volt**), `velux.reboot_gateway` action.
- **16 new integrations**. Route to **Ada**.

## Home Assistant 2026.5 (released 2026-05-06)

- **Radio Frequency (RF) integration**: sub-GHz RC device control. Backends: Broadlink RM4 Pro, or ESPHome with a CC1101 transceiver (around 10 USD). Exposes covers, switches, buttons, binary sensors for 315/433/868/915 MHz devices (blinds, garage doors, RF outlets, doorbells, Honeywell String Lights, Novy cooker hoods). Route to **Volt** (firmware side) plus **Sage** or **Iris** (HA side).
- **Serial Port Proxy integration**: auto-discovers ESPHome devices running `serial_proxy` (stable since ESPHome 2026.3) and exposes the UART as if locally attached. Pairs with Modbus, DLMS, and the new Denon RS232 integration. Route to **Volt** plus **Ada** or **Sage**.
- **Battery Maintenance Dashboard**: central low-battery view at Settings > System > Battery Maintenance. Entities need both `device_class: battery` and `unit_of_measurement: "%"`. Route to **Sage** or **Iris**.
- **Media Player Tile features**: transport, volume, source selectors live in the tile card. Route to **Iris**.
- **Vacuum and Lawn Mower more-info redesign**: map view, zone selection, direct command buttons. Automatic for compatible integrations.
- **Dashboard background colors and card favorites** (per-view): route to **Iris**.
- **Code editor autocomplete** in Developer Tools and Automations editor.
- **12 new integrations**: EARN-E P1 Meter, OMIE energy prices, Denon RS232, Duco, Eurotronic, Fumis, Honeywell String Lights, Kiosker, Victron GX, OpenDisplay (ePaper), Novy Cooker Hood, Radio Frequency. Route most to **Ada**, energy-related to **Watt**.

## Home Assistant 2026.4
- **IR Proxy** — Native infrared entity platform. ESPHome devices with IR transmitter expose `InfraredEntity`. HA sends commands through them. First integration: LG Infrared (LG TVs). → Route to **Volt** + **Sage**
- **Cross-domain automation triggers** — More intuitive triggers aligned to how users think (in Labs). → Route to **Sage**
- **Matter lock PIN management** — Full PIN code control for Matter locks. → Route to **Sage** or **Nano**
- **Dashboard: section background colors** — Sections can now have background colors. → Route to **Iris**
- **Dashboard: card favorites** — Pin favorite entities to cards. → Route to **Iris**
- **AI Assist transparency** — Visual indicator of what Assist is processing. → Route to **Mira**
- **Voice: vacuum area cleaning** — Ask Assist to clean a specific area. → Route to **Echo**
- **New integrations** — UniFi Access, WiiM, Solarman, TRMNL (e-paper display). → Route to **Grid** (UniFi), **Ada** (others)
- **Backup upload progress** — Per-location upload percentage visible. → Route to **Forge**

## ESPHome 2026.12.0

Route to Volt. Review the [December migration guide](../../esphome/references/release-2026-12.md) before downgrading ESP32 preferences or pinning ESP-IDF. Use the [24 bench examples](../../esphome/assets/templates/2026-12/README.md) for sensor and diagnostics requests.

## ESPHome 2026.11.3

Route to Volt. Use [standalone builds](../../esphome/assets/projects/2026-11/README.md) for end-to-end examples. Start sensor requests with [25 sensor projects](../../esphome/assets/templates/2026-11/README.md). Check ESP-IDF pins, sub-device relations and per-channel I2C clocks. See [November guidance](../../esphome/references/release-2026-11.md).

## ESPHome 2026.10 (released 2026-10-21)

Full reference: `esphome/references/release-2026-10.md`. Component coverage and examples:
`esphome/references/new-components-2026-9-10.md` and `esphome/assets/templates/2026-10/`.

- **Native ESP8266 builds** and compressed OTA on more platforms. PlatformIO fallback for ESP8266 is deprecated for removal in 2027.4. Route to **Volt**.
- **OTA migration** gains `encryption.allow_plaintext_upload` for one transitional install; preserve the old password and real key, then remove the fallback. Route to **Volt**.
- **New hardware and interfaces**: STCC4, TF-Luna, PZEM-6L24, Systa bus, Xiaomi BLE sensors, TAS amplifiers, ICNT86, RX8025T, persistent counter/average, USB bridges and TCP UART. Route to **Volt**.
- **ESPectre WiFi CSI motion** and motion gestures; **Zigbee** measurement clusters and number/switch additions. Route to **Volt** / **Nano** as applicable.
- **Breaking behavior**: speaker codec option removed, mute independent of volume, Sendspin requires compatible Music Assistant and ESP-IDF, IR receive buffers change units, light boot state honors `initial_state`. Route to **Glitch** or **Volt**.
- **HA onboarding wizard is version-gated**: firmware support exists now, but HA displays it starting in 2026.11. Do not promise it in HA 2026.10.

## ESPHome 2026.9 (released 2026-09-16; patch 2026.9.1 on 2026-09-29)

Full reference: `esphome/references/release-2026-9.md`.

- **Encrypted OTA** reuses the API key; existing firmware needs a migration path. Patch 2026.9.1 fixes key retention in safe mode. Route to **Volt**.
- **Modbus** `custom_pdu`, `reuse_previous_range`, retired per-item `skip_updates`, corrected write offsets and state behavior. Route to **Volt** / **Glitch**.
- **Template climate**, Tuya water heater, SFA40, D01, DS1603L, Mk2PVRouter and host display snapshots. Route to **Volt**.
- Shared SPI Ethernet, Improv on non-WiFi interfaces, API action metadata, custom eFuse MAC propagation and stricter UART validation. Read the release checklist before upgrading.

## ESPHome 2026.8 (released August 2026; patch 2026.8.2 on 2026-08-31)

Full reference: `esphome/references/release-2026-8.md`.

- **BLE goes platform-neutral**: new `ble_device_base` shared advertisement layer, with `rp2_ble_tracker` (Pico W/2 W), `bk72xx_ble_tracker` (Beken, common in Tuya switches), and `ln882h_ble_tracker` joining `esp32_ble_tracker`. Route to **Volt** or **Nano**.
- **BLE and gas-sensor key renames**: `esp32_ble_id` -> `ble_hub_id` on all BLE advertisement platforms; SGP4x/SEN5x/SEN6x `voc`/`nox` -> `voc_index`/`nox_index`. Both auto-migrate with a warning. Route to **Volt**.
- **LED strip `channel_colors`**: `esp32_rmt_led_strip`/`beken_spi_led_strip`/`rp2040_pio_led_strip` replace `rgb_order`/`is_rgbw`/`is_wrgb` with one key. Route to **Volt**.
- **Dual Ethernet + WiFi (ESP32)**: `network: priority:` picks the preferred interface with runtime failover/failback. Route to **Volt**.
- **9 new components**: `ble_device_base`, 3 BLE trackers, `ld6002b` 60GHz presence radar, `hoermann_hcp` garage door cover, `ds248x` 1-Wire bridge, `zephyr_pwm` (nRF52), `modbus_client` for ad-hoc automations. Route to **Volt**.
- **Modbus keeps evolving**: fair queue sharing, per-device offline tracking, server-mode 0x17 and coil/discrete-input support; `command_throttle`/`allow_duplicate_commands` are now no-ops. Route to **Volt**.
- **Breaking**: RC522 I2C default address `0x2C` -> `0x28`; GPIO expander `interrupt_pin` `inverted:`/`allow_other_uses:` now validation errors; LVGL animation weights above 1.0 rejected. Route breakage to **Glitch**.

## ESPHome 2026.7 (released July 2026)

Full reference: `esphome/references/release-2026-7.md`.

- **Native ESP-IDF/nRF Connect SDK are the default toolchains** (build backend, not framework version). `toolchain: platformio` is the opt-out. Route to **Volt**.
- **EN18031 security stack**: `esp32: nvs_encryption:` (permanent eFuse burn), `enable_ota_downgrade_protection:`, and the new transport-agnostic `provisioning:` window. Route to **Volt** plus **Vera**.
- **Modbus rewrite**: buffer-based parser, client/server hub split (C++ API), server `allow_partial_read`, client timing defaults raised (`send_wait_time` 2000ms, `turnaround_time` 600ms). Route to **Volt**.
- **LVGL expansion**: animations, runtime `lvgl.display.set_rotation` with `on_landscape`/`on_portrait`, `paused:` boot suppression, activity-while-e-paper-refreshing. Route to **Volt**.
- **11 new components**: qmi8658 IMU (`motion`), Divoom Pixoo 64, IT8951 e-paper, touch controllers (cst328/st7123/gsl3670/cst9220), ufm01 flow meter, waveshare_io_ch32v003. Route to **Volt**.
- **`image:` becomes a platform** (`platform: file`/`animation`/`online_image`; legacy keys work through 2027.1.0). Route to **Volt**.
- **Zigbee SDK 2.0.2 + endpoint merging** (re-join required); gigabit Ethernet on ESP32-S31 needs ESP-IDF 6.1 (dev). Route to **Nano** plus **Volt**.
- **Breaking**: legacy dashboard removed (use Device Builder), Python 3.11 dropped, web_server object-ID URLs and single `!include` packages removed, hub75 `scan_wiring` renames. Route breakage to **Glitch**.

## ESPHome 2026.6 (released June 2026)

Full reference: `esphome/references/release-2026-6.md`.

- **Device Builder replaces the legacy dashboard**. Route to **Volt** plus **Forge**.
- **ESP8266 WiFi security raised to WPA2** (breaking for WEP/open networks). Route to **Volt**.
- **`enable_on_boot: false` frees RAM** for wifi/ethernet disabled at boot. Route to **Volt** plus **Watt**.
- **New `motion` IMU framework** (BMI270, LSM6DS drivers) with heading calibration actions. Route to **Volt**.
- **Audio stack modernization**: PCM5122 DAC, router speaker. Route to **Echo**.
- **New hardware**: XDB401 pressure sensor, USB-serial drivers, RP2040/RP2350 variant selection, ESP32 flash mode/frequency options. Route to **Volt**.

## ESPHome 2026.5 (released May 2026)

Full reference: `esphome/references/release-2026-5.md`.

- **Sendspin multi-room audio** (hub, group, and per-speaker devices), SPDIF speaker output, `audio_http` media source. Route to **Echo**.
- **Native ESP-IDF toolchain** plus main-loop and watchdog overhaul (`esp32: watchdog_timeout`). Route to **Volt**.
- **BLE coex fix for `status=133`** and `esp32_ble: use_psram`. Route to **Volt** or **Nano**.
- **Zigbee on ESP32-H2 and C6** (esp-idf framework only). Route to **Nano**.
- **LVGL improvements**; lock entities gain OPENING and OPEN states. Route to **Volt**.

## ESPHome 2026.4 (released 2026-04-15) + 2026.4.5 patch (2026-05-06)

- **ESP32 max CPU frequency as default**: 33% faster API operations. No config changes needed. Timing-sensitive code (IR, bitbanging) may need review. Route to **Volt**.
- **40KB extra IRAM unlocked** for ESP32.
- **Signed OTA verification** (`ota: verify_signature: true`). Route to **Volt** plus **Vera**.
- **Custom partition tables** in `esp32:` block for configs that overflow default flash layout.
- **GPIO Expander interrupt_pin**: MCP23017, PCF8574, and others can now interrupt instead of polling. Route to **Volt**.
- **SPI Ethernet expansion**: W5500, W5100/W5100S, W6100/W6300, ENC28J60 (Microchip 10BASE-T). Wired networking for ESP32 and RP2040 devices without WiFi. Route to **Volt** plus **Grid**.
- **Client-side state logging**: up to 46x faster sensor publishing, auto-enabled.
- **ESP8266 crash handler** now matches ESP32/RP2040 quality.
- **Substitution system redesign**: up to 18x faster config loading. Dynamic `!include` paths.
- **2026.4.5 patch (bugfix only, no new components)**: ha-addon Device Builder toggle, secrets bundle fix when `!secret` quoted, substitutions sibling refs, WiFi safe mode, Nextion text sensor.

## ESPHome 2026.3
- **IR/RF Proxy** (`ir_rf_proxy`) — Runtime IR/RF signal transmission without reflashing. Learns and replays commands. Works with `remote_transmitter` / `remote_receiver`. → Route to **Volt**
- **RP2040 / RP2350 first-class support** — pico-sdk 2.0, 143+ board definitions, BLE foundations, crash diagnostics. → Route to **Volt**
- **Media player redesign** — Pluggable sources, playlists, Ogg Opus support. → Route to **Echo**
- **Performance** — Main loop up to 99x faster, API protobuf 6–12x faster, 11–20KB flash savings. No config changes needed — just reflash.
- **ESP8266 heap crash fix** — Long-standing LWIP use-after-free bug resolved.
