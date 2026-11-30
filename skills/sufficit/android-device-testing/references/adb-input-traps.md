# adb Input Traps on Real Devices

Lessons from testing apps and an on-device agent on Android tablets and phones over adb.

## `input text` drops characters in web and hybrid inputs

Sending a whole sentence with `adb shell input text` into a WebView or Blazor/React text field loses characters (`read_screen` arrived as `ead_scre`). Sending chunks fails the same way. What works reliably is one character per call, with a space sent as `%s`. In native fields, prefer setting the value through the test framework (Espresso `replaceText`, UIAutomator `setText`) instead of key events.

## The keyboard autocorrects on commit

Gboard rewrites words when a space or Enter commits them ("def" becomes "Def", unknown compounds get split). Test prompts typed through the keyboard should use common dictionary words, or autocorrect should be disabled on the test device. Avoid code identifiers and underscores in typed text.

## Clearing a field

`input keycombination 113 29` (Ctrl+A) does not reliably select all text in every input. Clear with a loop of `input keyevent 67` (DEL), or set the value through the framework.

## BACK is contextual

`input keyevent 4` closes the keyboard when it is open, but navigates back when it is not. Sending BACK "to be sure the keyboard is closed" can leave the page and lose an unsaved form. Check whether the keyboard is showing (`dumpsys input_method | grep mInputShown`) before sending BACK, or remove focus another way (in a WebView, `document.activeElement.blur()` through the DevTools protocol). `input keyevent 111` (ESC) closes menus and panels without navigating.

## Bringing an app forward contaminates the test

An on-device agent or accessibility-driven test reads the foreground window. `am start` of another app to take a screenshot (including the agent's own app) changes what it reads, and it may start operating the wrong app. Observe with `screencap`, `uiautomator dump`, and `dumpsys window`, which do not change focus.

## Force-stop turns Accessibility services off

`am force-stop`, "Force stop" in Settings, and aggressive battery managers remove the app from `enabled_accessibility_services`. Reinstalling with `adb install -r` alone does not. Re-enable for the right user:

```bash
adb -s <serial> shell settings --user <id> put secure enabled_accessibility_services <package>/<service-class>
adb -s <serial> shell settings --user <id> put secure accessibility_enabled 1
```

Confirm with `dumpsys accessibility`, because `settings` will happily store a component that no longer exists. Avoid force-stop in test teardown when the app under test needs Accessibility.

## Tap through the app's own search in web forms

In React/Primer-style dropdowns, scripted clicks do not select items. Filter with the panel's own search box so the item moves above the keyboard, measure it with `getBoundingClientRect` (through the DevTools protocol), and send a real `input tap` at that position.
