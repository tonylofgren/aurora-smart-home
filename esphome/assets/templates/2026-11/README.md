# 25 ESPHome sensor projects for 2026.11

Pick one row. Each YAML file is a package for a separate experiment. The links point to ESPHome's [November release](https://esphome.io/blog/2026/11/18/esphome-2026-11/), individual component guides and driver code at tag 2026.11.3. LD2450 and SEN6x illustrate additions to existing drivers.

## Try one package

Copy the selected file next to `demo.yaml`. For example, use the VL53L1X to measure the empty space above a storage bin.

```yaml
esphome:
  name: sensor-demo
esp32:
  board: esp32dev
  framework:
    type: esp-idf
logger:
packages:
  demo: !include vl53l1x.yaml
```

Run `esphome config demo.yaml`. All 25 packages passed this check separately on 2026.11.3. CW2017 used a temporary 80-byte test fixture for schema validation only. Hardware accuracy and firmware builds remain unverified.

Use the actual board and pinout before flashing. Examples assume a classic ESP32 with free pins. I2C uses SDA 21 and SCL 22. UART uses ESP TX 17 to module RX and ESP RX 16 to module TX. These pins may be occupied by PSRAM. Check module power, logic levels, pull-ups, addresses and bus speed first. Keep mains and battery wiring outside these experiments. Use existing, supported hardware with a documented interface.

After flashing, observe the serial log. In an existing Home Assistant node, retain your encrypted API and network settings. Merge shared buses deliberately. To undo a trial, remove its package entry and reinstall the previous configuration.

## Presence and distance

| YAML package | Project and first check | ESPHome |
|---|---|---|
| [LD2410S](ld2410s.yaml) | Compare a reading chair with an empty room. Check whether a seated reader still registers after five minutes. | [Guide](https://esphome.io/components/sensor/ld2410s/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/ld2410s) |
| [LD2460](ld2460.yaml) | Log studio occupancy trends. Walk through alone and then in pairs to check how the target count changes. | [Guide](https://esphome.io/components/sensor/ld2460/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/ld2460) |
| [LD6004](ld6004.yaml) | Test a hallway night light idea by logging presence first. Walk past the doorway to check for unwanted triggers. | [Guide](https://esphome.io/components/sensor/ld6004/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/ld6004) |
| [SEN0609 / SEN0610](dfrobot_sen0609.yaml) | Map a desk sensor's reach. Compare sitting still with walking behind the chair before choosing its position. | [Guide](https://esphome.io/components/dfrobot_sen0609/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/dfrobot_sen0609) |
| [LD2450 polygons](ld2450.yaml) | Separate a desk from a walkway. Set Desk polygon through the text entity, for example `-600,800;600,800;600,1800;-600,1800` in millimetres. Walk each edge and adjust the vertices. | [Guide](https://esphome.io/components/sensor/ld2450/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/ld2450) |
| [VL53L1X](vl53l1x.yaml) | Record empty and full distances in the same units. Estimate fill percentage as `100 × (empty − reading) / (empty − full)` when empty > full. Check a half-full bin before adding alerts. | [Guide](https://esphome.io/components/sensor/vl53l1x/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/vl53l1x) |

## Light and colour

| YAML package | Project and first check | ESPHome |
|---|---|---|
| [AS7341 / AS7343 / TCS3448](as734x.yaml) | Compare plant shelf positions at the same time of day. The example uses AS7341. Match the chip type and check the PPFD estimate against a reference before using absolute values. | [Guide](https://esphome.io/components/sensor/as734x/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/as734x) |
| [BH1745](bh1745.yaml) | Sort coloured tokens under fixed lighting. Measure a white reference before comparing RGB channels. | [Guide](https://esphome.io/components/sensor/bh1745/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/bh1745) |
| [VEML6040](veml6040.yaml) | Track an indicator LED. Record its red and green states with the sensor shaded from daylight. | [Guide](https://esphome.io/components/sensor/veml6040/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/veml6040) |
| [APDS9930](apds9930.yaml) | Detect a hand near a shelf. Compare proximity readings in bright and dim light to choose a threshold. | [Guide](https://esphome.io/components/sensor/apds9930/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/apds9930) |

## Air, temperature and weather

| YAML package | Project and first check | ESPHome |
|---|---|---|
| [ScioSense APC1](apc1.yaml) | Plot kitchen PM2.5 before and after cooking. Compare the time to return to baseline with the extractor running. | [Guide](https://esphome.io/components/sensor/apc1/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/apc1) |
| [Aranet4](aranet.yaml) | Replace the sample BLE MAC with your device address. Compare office CO2 before and after airing the room. Confirm the device broadcasts measurements. | [Guide](https://esphome.io/components/sensor/aranet/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/aranet) |
| [SEN6x diagnostics](sen6x.yaml) | Pair PM2.5 with fan fault status. The example selects SEN69C. Check the actual model and flag readings taken during a fan fault. | [Guide](https://esphome.io/components/sensor/sen6x/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/sen6x) |
| [SEN0465–SEN0476](dfrobot_sen0465.yaml) | Log the SEN0465 oxygen module on I2C. Verify the model, address and calibration before interpreting readings. Other variants measure different gases. | [Guide](https://esphome.io/components/sensor/dfrobot_sen0465/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/dfrobot_sen0465_i2c) |
| [MiCS-5524](mics_5524.yaml) | Observe clean-air baseline drift after warm-up. The example assumes a compatible analog module and a verified divider giving one third of AO at GPIO34. Boot in clean air for calibration. Other gases can affect the ethanol estimate. | [Guide](https://esphome.io/components/sensor/mics_5524/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/mics_5524) |
| [MAX31888](max31888.yaml) | Compare two shelf temperatures by moving one probe. Index 0 assumes one device. Use its discovered address for permanent installations. | [Guide](https://esphome.io/components/sensor/max31888/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/max31888) |
| [DS3231](ds3231.yaml) | Plot clock chip temperature as the enclosure warms up. Compare with a separate ambient probe to see the offset. | [Guide](https://esphome.io/components/sensor/ds3231/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/ds3231) |
| [Vevor DTX](vevor_dtx.yaml) | Compare garden wind and temperature with the station console. Requires a compatible receiver signal. Filter by station ID if neighbouring stations appear. | [Guide](https://esphome.io/components/vevor_dtx/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/vevor_dtx) |

## Movement and position

| YAML package | Project and first check | ESPHome |
|---|---|---|
| [LIS2DW12](lis2dw12.yaml) | Mount on a storage lid. Record X and Z acceleration at both end positions to distinguish open from closed. | [Guide](https://esphome.io/components/sensor/lis2dw12/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/lis2dw12_i2c) |
| [LIS3DH](lis3dh.yaml) | Check a platform for tilt. Compare Z acceleration with the platform level and inclined. | [Guide](https://esphome.io/components/sensor/lis3dh/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/lis3dh) |
| [ICM-20689](icm20689.yaml) | Test the SPI motion platform on a tilting stand. Compare the Z channel face up and face down. | [Guide](https://esphome.io/components/sensor/icm20689/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/icm20689) |
| [MT6701](mt6701.yaml) | Make a rotary scene selector. Check the zero crossing and add a dead band between scenes to prevent flicker. | [Guide](https://esphome.io/components/sensor/mt6701/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/mt6701_i2c) |

## Battery telemetry

| YAML package | Project and first check | ESPHome |
|---|---|---|
| [BQ27220](bq27220.yaml) | Track a portable display through one normal day. Compare reported charge and voltage against its own readout. | [Guide](https://esphome.io/components/sensor/bq27220/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/bq27220) |
| [MAX17048](max17048.yaml) | Estimate how often a wireless sensor needs charging. Log the charge change over several normal wake cycles. | [Guide](https://esphome.io/components/sensor/max17048/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/max17048) |
| [CW2017](cw2017.yaml) | Compare the gauge with the device's battery display. Supply the cell manufacturer's exact 80-byte YAML list in `cell-profile.yaml` beside the package. Stop if the profile is unavailable. | [Guide](https://esphome.io/components/sensor/cw2017/) · [Code](https://github.com/esphome/esphome/tree/2026.11.3/esphome/components/cw2017) |

Gas sensor examples are for observation only. Never use these readings for life safety, exposure decisions or alarm replacement.
