"""Cross-check the November ESPHome packages, hardware profiles and HA examples."""
import re
from pathlib import Path

import jsonschema
import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
PACKAGES = ROOT / "esphome/assets/templates/2026-11"
PROJECTS = ROOT / "esphome/assets/projects/2026-11"


def test_november_component_links_and_pins(all_component_profiles):
    index = (PACKAGES / "README.md").read_text(encoding="utf-8")
    unmatched = set(PACKAGES.glob("*.yaml"))
    for path, profile in all_component_profiles:
        esp = profile["esphome"]
        if not esp.get("config_template", "").startswith("esphome/assets/templates/2026-11/"):
            continue
        package = ROOT / esp["config_template"]
        unmatched.remove(package)
        assert f"aurora/{Path(path).as_posix()})" in index
        text = package.read_text(encoding="utf-8")
        pins = [int(pin) for pin in re.findall(r"GPIO(\d+)", re.sub(r"#.*", "", text))]
        assert pins == esp["example_gpio"], package
        assert len(pins) == profile["pin_requirements"]["count"]
        if profile["protocol"] == "uart":
            assert yaml.safe_load(text)["uart"]["baud_rate"] == profile["uart"]["baud_rate"]
        if profile["protocol"] == "i2c":
            addresses = profile["i2c"]["default_addresses"]
            if profile["component_id"] == "mt6701":
                assert addresses == ["0x06"]
            else:
                assert addresses and all(0x08 <= int(addr, 16) <= 0x77 for addr in addresses)
    assert not unmatched


@pytest.mark.parametrize("name", ["apc1", "as734x", "ld6004", "vevor_dtx", "vl53l1x"])
def test_sensor_project_entities(name):
    folder = PROJECTS / name
    firmware = (folder / "firmware.yaml").read_text(encoding="utf-8")
    automation = yaml.safe_load((folder / "automation.yaml").read_text(encoding="utf-8"))
    card = yaml.safe_load((folder / "card.yaml").read_text(encoding="utf-8"))
    entities = card["cards"][0]["entities"]
    assert automation["triggers"][0]["entity_id"] == entities[0]
    assert card["cards"][1]["entities"] == [entities[0]]
    assert automation["actions"]
    for entity in entities:
        if entity.startswith("light."):
            assert automation["actions"][0]["target"]["entity_id"] == entity
        else:
            assert "name: " + entity.split(".")[1].replace("_", " ") in firmware.lower()
    assert "key: !secret api_key" in firmware
    guide = (folder / "README.md").read_text(encoding="utf-8")
    assert firmware.split("    key: !secret api_key\n")[1].strip() in guide
    for link in re.findall(r"\]\((?!https://)([^)]+)\)", guide):
        assert (folder / link).is_file(), link


def test_explicit_power_status_cannot_mask_an_incomplete_range(component_schema):
    validator = jsonschema.Draft202012Validator(component_schema["properties"]["power"])
    assert validator.is_valid({"status": "independent"})
    assert not validator.is_valid({"voltage_min": 3.3})
    assert not validator.is_valid({"status": "unverified", "voltage_max": 5})
