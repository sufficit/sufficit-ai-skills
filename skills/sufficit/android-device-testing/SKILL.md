---
name: android-device-testing
description: "Test Android apps on a real phone, tablet, or emulator from the host over adb: pick the device, explore the app before writing any test, then write deterministic tests with semantic locators first and verified coordinates as fallback. Use when installing an APK for testing, driving a device with adb shell input/uiautomator/screencap, writing Espresso/UIAutomator/Maestro/Appium tests, testing an on-device agent such as Genius Android, or when adb shows no device, unauthorized, or offline."
---

# Android device testing from the host

This skill covers testing **from a computer over adb**. For an agent running **on** the device and operating it through Accessibility (`device_ui`), use the `device-ui-android` skill instead.

The core rule: never write a test step you have not seen happen on the device. Explore first, then author.

## 1. Choose the device

1. Run `adb devices -l` and read each state:
   - `device`: ready.
   - `unauthorized`: the person must unlock the device and accept the USB/wireless debugging prompt. Only they can do it; ask once and wait.
   - `offline`: reconnect (`adb reconnect`, or re-pair wireless debugging) before anything else.
2. If more than one device or emulator is listed and the request did not name one, **ask which serial to use**. Do not pick one silently.
3. Pass `-s <serial>` on every command from then on. A bare `adb` breaks as soon as a second device appears.
4. One test flow per device at a time. Two flows on the same device steal each other's foreground window and input. Different devices can run in parallel.
5. On devices with work profiles or secondary users, find the active user (`adb -s <serial> shell am get-current-user`) and pass `--user <id>` to `pm`, `am`, and `settings`.

Emulators: start them in the background (`emulator -avd <name> -no-snapshot-save &` or a detached job) and wait with `adb -s <serial> wait-for-device` followed by polling `getprop sys.boot_completed` until it is `1`. Never run `emulator -avd` in the foreground of the agent's shell: it never returns and blocks the session.

## 2. Explore before you author

Before writing test code, walk the real flow on the device and record what you observe:

- For each screen: `adb -s <serial> exec-out uiautomator dump /dev/tty` (or dump to a file and `pull` it) for the element tree, and `adb -s <serial> exec-out screencap -p > step-N.png` when pixels matter.
- For each step, write down the element you acted on (resource-id, text, content-description, class), its bounds, the coordinate you tapped, and what appeared afterwards.
- Note every transient element (toast, snackbar, loading spinner, permission dialog) and how long it stayed.
- Note the real wait between action and result. You will need it for explicit waits.

Observe without disturbing the target. `screencap`, `uiautomator dump`, `dumpsys window | grep mCurrentFocus`, and `dumpsys activity activities` do not change focus. Bringing another app, including the test harness or the agent under test, to the foreground does, and it invalidates the step.

Retrieve logs and artifacts yourself (`adb -s <serial> logcat -d`, `adb -s <serial> pull <path>`). Do not ask the person to copy files off the device.

## 3. Write deterministic tests

Exploration is slow and approximate because each model turn costs seconds. The final test must not be. Replace "it seemed to take about 5 seconds" with explicit waits on the condition you observed:

- Espresso: idling resources or `onView(...).check(matches(isDisplayed()))` with a wait helper.
- UIAutomator: `device.wait(Until.hasObject(By.res(...)), timeout)`.
- Maestro: `extendedWaitUntil`. Appium: explicit `WebDriverWait`.
- Shell scripts: poll `uiautomator dump` for the element with a deadline, never a bare `sleep`.

**Locators: semantic first, coordinate fallback.**

1. First check which locators the target framework supports (resource-id, text, content-description, XPath, OCR, image matching, coordinates).
2. Prefer resource-id, then content-description, then exact text. They survive layout shifts, font scaling, and screen-size changes.
3. When the framework supports both, wrap each critical interaction in **try semantic, then fall back to the coordinate verified during exploration**, and log when the fallback fired.
4. Coordinate-only frameworks: document where each coordinate came from, and express it relative to the screen size (`x = 0.5 * width`) when possible.
5. Semantic-only frameworks: build the strongest locator from the exploration dump (id + class, or text + ancestor) instead of a coordinate.

A timing requirement in the request ("stay on the screen for 2 minutes") is often a rough guideline. Decide whether the exact duration is what is being verified; if it is, assert on timestamps, not on sleeps.

## 4. Input traps over adb

See [references/adb-input-traps.md](references/adb-input-traps.md) for text input, keyboard, BACK, and Accessibility-grant pitfalls found on real devices.

## 5. Report

Report what was verified on the device (with the screenshots or dumps that prove it), what was only exercised, and what failed, with the logcat excerpt. "The command returned 0" is not evidence that the app reacted.

The exploration-first workflow, device-selection rules, and locator fallback pattern are adapted from the mobile testing rules of Google's [ARTEMIS](https://github.com/google/artemis) (Apache-2.0).
