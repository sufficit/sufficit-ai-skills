# Recovery, Transient UI, Timing, and Diagnosis

Operating rules for `device_ui` when an action fails, the screen changes faster than a tool round trip, a wait is needed, or the tool itself seems broken. They are adapted from the testing rules of Google's [ARTEMIS](https://github.com/google/artemis) Android agent (Apache-2.0) and rewritten for the Genius `device_ui` actions.

## Keep a failure open until an action succeeds

A failed or ineffective action is an open incident, not a one-off. It is not closed by the next attempt. It is closed only by a later action whose effect you confirmed with `read_screen` or `wait_for_element`.

- Keep count of consecutive failures on the same target: errors, "element not found", or a click that was accepted but changed nothing on the screen. When a `device_ui` receipt carries `screen_changed=false`, that is the tool telling you the screen did not react: count it as a failure. `screen_changed=true` only means something changed; still confirm it is the change you wanted.
- After the **second** consecutive failure on the same target, change strategy instead of repeating the call:
  1. `read_screen` alone, without acting, to refresh the accessibility tree.
  2. Rebuild the selector from what that reading shows (`description=`/`role=`/`id=` instead of guessed `text=`).
  3. Scroll the target into view if it is off-screen, or close the overlay covering it.
  4. Use `screenshot` to check pixels, then `coordinate` as the last resort.
  5. Use another route to the same goal (another menu, a deep link, the built-in browser).
- After about five consecutive failures without progress, stop and report what was tried and what the screen shows. Do not keep looping.
- When the user is told the result, an incident that is still open means the step is **pending**, not done.

## Transient UI: act before it disappears

Toasts, video control bars, snackbars with "Undo", and auto-hiding toolbars can vanish between two tool calls. A `read_screen` → think → `click_element` cycle takes several seconds, often longer than the element lives.

- When `device_ui` lists `click_sequence`, pass the known selectors in order (`selectors`, up to 8, optional `interval_ms`) so every click happens inside one call. It stops at the first selector that does not match and reports `failed_index`; take a `read_screen` before retrying.
- Without `click_sequence`, call `click_element` right after the action that reveals the element, using a selector you already know from an earlier reading or from this skill. Do not take a `read_screen` in between.
- Video player controls: one tap on the video area reveals them, and the next call must act on them. Reveal and act again if you missed them; do not just read the screen again.
- A toast cannot be clicked and is gone quickly. To confirm a toast message, call `wait_for_element` with `element_state=present` and a `text=` selector right after the action, instead of a later `read_screen`.
- Prefer stable routes over transient ones: the app's own menu instead of a snackbar action, the notification shade instead of a heads-up popup.

## Waiting: use the latency you already have

Each model turn adds seconds of its own, so tool calls are not precise clocks.

- To wait for something on the screen, use `wait_for_element` with `element_state=present` or `absent` and a `timeout_ms` of up to 30000, not repeated `read_screen` polling. Loading spinners, closing dialogs, and pages that are still rendering fit this pattern.
- For a fixed delay (for example "wait 30 seconds for the timer"), subtract the time your own turns already take. Do not stack a long wait on top of it.
- When the user asks to "stay on this screen for 2 minutes", decide whether the exact duration matters for what is being verified. Usually it is a rough guideline. When the duration does matter, record the start and end times and report them.

## Diagnose before guessing

When `device_ui` is missing, returns errors, or reads an empty tree, check before retrying the same task:

1. Call `android_device_control` with `action=diagnose` when it is listed, or `action=status` otherwise. `diagnose` checks the setup in dependency order (enabled → connected → screen on → unlocked → foreground window readable), silently restores a grant the system dropped, and returns `verdict` (`ready`, `degraded`, `blocked`) plus `next_steps` already split into `kind=run` (do it yourself) and `kind=user` (relay to the person).
2. Classify every fix you find into one of three kinds and handle each one differently:
   - **You can run it**: a local, non-destructive check or action you can perform yourself, such as `status`, `open_settings`, or a fresh `read_screen`. Do it.
   - **Only the user can do it**: unlock the phone, enable the Accessibility service, allow restricted settings, accept a permission prompt. Relay one short, concrete instruction in plain language and wait. Never ask the user for logs or files; collect the evidence yourself.
   - **Reference**: a link or explanation. Mention it only when it helps the user act.
3. A screen that turns off mid-task removes the other app's interface. Recent Genius versions keep the screen on while working (option "Manter a tela acesa enquanto o Genius trabalha" in Device control, on by default). If the person turned it off and the screen slept, ask them to wake and unlock it; do not turn the option back on yourself.
4. Fix things in dependency order: tool available → Accessibility enabled → screen unlocked → correct app in the foreground → element visible. A problem downstream is not worth investigating while an upstream one is open.
5. Do not re-run the whole task by trial and error to "see if it works now". Re-check `status` after the user acts, then resume from the step that failed.
6. If the failure is a defect you worked around (a tool error that should not happen), say so in the final report so it can become an issue. Do not hide it.

## Choosing locators

This complements the selector rules in [SKILL.md](../SKILL.md):

- Semantic selectors first (`id=`, `description=`, `role=`, `text=`/`label=`), because they survive keyboard pop-ups, scrolling, and screen-size changes.
- `coordinate` only as a fallback, and only from a `screenshot` taken on the current screen state. A coordinate taken before the keyboard opened or the content scrolled is stale.
- When the same flow will be repeated (a routine, a test), record the selector that worked together with the coordinate seen at that moment. Next time, try the selector first and fall back to that coordinate.
