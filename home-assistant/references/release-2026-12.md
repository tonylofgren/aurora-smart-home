# Home Assistant 2026.11 to 2026.12.2

[November](https://www.home-assistant.io/blog/2026/11/04/release-202611/) introduced Marketplace, reusable dashboard sections via copy and paste, and target exclusions. [December](https://www.home-assistant.io/blog/2026/12/02/release-202612/) added physical button gestures and renamed Home Assistant Cloud to Home Assistant Link. Install [Core 2026.12.2](https://github.com/home-assistant/core/releases/tag/2026.12.2) or a later patched version. The [security announcement](https://github.com/home-assistant/home-assistant.io/blob/current/source/_posts/2026-12-11-critical-security-update-in-home-assistant-2026-12-2.markdown) explains the orjson fix.

## Leave the night light alone

Paste [the automation](../templates/bedtime-double-press.yaml) into the YAML editor for a single automation. Replace the event entity, bedroom area ID and night light entity. Keep the automation disabled until you have checked the selected lights.

1. Confirm the remote reports multiple presses. A visible event entity alone does not establish support. The [button trigger definitions](https://github.com/home-assistant/core/blob/2026.12.2/homeassistant/components/button/triggers.yaml) list supported event types and the editor choices for `options.press_count`.
2. Select the bedroom under `target.area_id`. Nest `exclude` inside that target. The [target validator](https://github.com/home-assistant/core/blob/2026.12.2/homeassistant/helpers/config_validation.py) requires a positive target. A misspelled exclusion can leave every light selected.
3. Enable the automation and double-press the remote. Check the trace. The night light should keep its previous state, even if it was already off. A single press should produce no run.

For dimming while held, use `button.held` with an interval only if the remote reports both hold boundaries. Use `button.hold_ended` for a release action. See the [implementation](https://github.com/home-assistant/core/blob/2026.12.2/homeassistant/components/button/trigger.py) and [Core tests](https://github.com/home-assistant/core/blob/2026.12.2/tests/components/button/test_trigger.py).
