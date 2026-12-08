# APX-inspired display preset

The APX7000 option is a presentation-only name for the existing optional
Factory Classic renderer in `integration/current/classic-ui.patch` and its
multimode follow-up. It uses the current radio view to draw the status strip,
zone/channel hierarchy, frequency, digital-mode details, RSSI and battery.
It does not add or change radio state, codeplug data, protocol handling, scan
behavior or RF settings. Existing call, emergency, trunking and warning screens
remain responsible for their operational information.

## Build and select

Build the regular pinned DM-32 tree with the APX7000 UI patch applied:

```sh
python3 tools/build_apx.py --jobs 4
```

In the radio, open **Settings → Display → Visual style → APX7000**. Choose the
existing **Black/orange** theme for an amber-on-black look, or choose another
supported theme/accent. The option is available on builds with the color UI and
Factory Classic renderer enabled. The generated firmware path is
`build/current/build/dm32/rfoundry_dm32.bin` for the default tree; a custom
`--tree DIR` writes it under `DIR/build/dm32/rfoundry_dm32.bin`.

`tools/build_apx.py` delegates to `tools/build_current.py` and adds just one
UI-label patch after the existing Classic UI patches. The normal
`tools/build_current.py` and release workflow are unchanged. Run the existing
UI regression target in the prepared tree (`make -C build/current/tests/host
check-classic-ui`) as well as the firmware `stack-check` before treating a
build as validated. This API session cannot run those commands, so it does not
claim a successful compile or a flash-ready image.

## Sounds

This UI preset does not alter audio or PTT. The repository's existing build
patches provide synthesized talk-permit/roger/call-end tone options and MDC
signaling where enabled. They are generated tones, not original Motorola audio
recordings or a Loquendo voice pack. Enable the available tone choices in
**Settings → Sound**; do not assume that a custom sound or voice prompt is
available in the firmware merely because it is listed in a request.
