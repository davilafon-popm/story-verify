# Driving the device

Checked with mobile-mcp **1.0.21** (the version pinned in `docs/device-setup.md`).

story-verify drives the app through **mobile-mcp** (open source, Apache 2.0): Android emulators and devices through `adb`, iOS simulators through Xcode, real iOS devices over USB. Setup is in `docs/device-setup.md`. In Claude desktop the server runs on the user's computer; its tools appear with a `mobile-mcp` prefix (sometimes behind another prefix when the session reaches the computer remotely).

## Tools used

| Need | Tool |
| --- | --- |
| Which devices are ready | `mobile_list_available_devices` |
| Install the build under test | `mobile_install_app` (path on the user's computer: .apk, .app/.zip, .ipa) |
| Start, stop, reset the app | `mobile_launch_app`, `mobile_terminate_app`, `mobile_clear_app_data` |
| Read the screen | `mobile_list_elements_on_screen` first (texts, ids, coordinates); `mobile_take_screenshot` when the layout matters or for evidence |
| Act | `mobile_click_on_screen_at_coordinates` (or an element ref), `mobile_type_keys`, `mobile_swipe_on_screen`, `mobile_press_button` (BACK, HOME) |
| Several steps at once | `mobile_batch_commands` |
| Evidence files | `mobile_save_screenshot` into the evidence folder |
| Diagnose | `mobile_get_device_logs`, `mobile_list_crashes` |

## Practices

- **Elements before pixels.** Read the element list to find and compare texts; screenshots cost more and are only for evidence and layout.
- **Coordinates.** Screenshots are usually smaller than the screen; convert with the factor the tool reports before tapping.
- **Wait for the screen.** After an action, read the elements again until the expected screen appears or a short timeout passes; a loading spinner is not a result.
- **Typing.** Type only test values from the plan (amounts, concepts, aliases). Never type secrets (`reference/safety.md`).
- **Language.** For criteria in another language, switch the app's language as the profile says (`verify.language_switch`) and switch it back at the end.
- **Isolation.** Start each criterion from a known screen (the plan's `start`), so one failure does not cascade.
- **Evidence names.** `c<criterion>-<k>.png`; one screenshot per observable "then" is enough.
