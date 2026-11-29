---
name: game-character-locomotion
description: "Tune a 3D game character's movement, jump and poses: pace, stride and cadence, turning, takeoff and landing, gamepad and touch controls, and licensed animation sources for crouch, sit, lie, kneel and dance. Validate on a fixed simulation step."
metadata:
  author: "Sufficit"
  version: "1.0.0"
---

# Game character locomotion

Start from the running game, the avatar actually shown to players and the
controller code that moves it. Measure the current pace, turn response and
jump before changing values, and keep the same camera and avatar for the
comparison.

## Pace, stride and turning

- Keep the response separate from the animation. The controller decides
  speed and heading. The gait follows the distance travelled, so feet stay
  planted at any pace.
- Pair speed with stride length. A faster walk on the same stride raises the
  cadence until it reads as a hurried shuffle. Raise the stride with the
  pace and keep the cadence close to the calibrated value. Check head bob
  and knee extension afterwards, because a stride that is too long drops the
  pelvis.
- Turn the travel heading through an arc at a bounded rate while moving, and
  slow it at running pace. Snap the heading only from rest, during a planted
  pivot or while aiming. Penalise translation during a turn gently, such as
  with the square of the heading error, so curves do not stall.
- Keep a planted pivot short for reversals. A long pivot with zero speed
  feels like input lag.
- Let an analog stick select any pace between walk and run. A single
  threshold makes the pace jump.

## Jump

- Load the legs for a short takeoff before the feet leave the ground, about
  0.1 s, with the arms swinging back. Keep the launch speed and gravity from
  the gameplay tuning so height and flight time stay predictable.
- In flight, raise the arms with the ascent, tuck the knees most while
  rising and open the legs before the ground returns. Stop the walk cycle
  in the air.
- On landing, flex the knees in proportion to the impact speed and recover
  quickly. A step off a low ledge should barely flex them.
- Expose the jump on every input the game supports. Use a free face button
  on a standard gamepad and a visible touch button near the camera stick.
  Send the same action as the keyboard through the same input path, and
  release it when the page loses focus or the controller disconnects.

## Pose sources and licences

Check the licence of every clip before importing it. The repository and
build must be allowed to contain the files or the data derived from them.

| Source | Licence | Notes |
| --- | --- | --- |
| [Quaternius Universal Animation Library](https://quaternius.com/packs/universalanimationlibrary.html) and [Library 2](https://quaternius.com/packs/universalanimationlibrary2.html) | CC0 | GLB on Unreal mannequin bone names. Free Standard packs include crouch, sit enter, idle and exit, kneel, dance, idle gestures, jump, swim, push, getting up and garden actions. |
| [KayKit Character Animations](https://kaylousberg.itch.io/kaykit-character-animations) | CC0 | glTF on KayKit rigs. Crouch, sneak, sit, lying idle, wave and cheer. Needs retargeting. |
| [Human Basics](https://oudarya.itch.io/human-basics) | CC0 | FBX idles for standing, sitting and sleeping. |
| [CMU Motion Capture Database](https://mocap.cs.cmu.edu/) | Free including commercial products, no resale of the data, citation requested | Dance and everyday motion as BVH. Do not use the AMASS copy, which is non-commercial. |
| [100STYLE](https://ianxmason.github.io/100style) | CC BY 4.0 | Locomotion styles. Credit the author. |

Avoid sources that forbid redistribution of the original files, such as
Mixamo, in a repository that publishes its assets. Avoid non-commercial or
no-derivatives datasets for a shipped game. Record the source, clip, licence
and file hash for every adaptation.

## Applying poses

- Retarget by bone name when the source and the avatar share a naming
  scheme, and compare rest poses before copying rotations. Store rotations
  relative to the source rest pose so the avatar's proportions stay intact.
- Keep contacts in the controller or IK: soles on the ground, knees for a
  kneel, pelvis for a seat. Blend enter, hold and exit clips by a posture
  weight instead of switching instantly.
- Centre looping curves and check the seam. Stop gestures and dances when
  the player moves.

## Validation

- Unit-test the controller on a fixed step: pace, turn arc, pivot time,
  stick curve, jump delay, apex, flight time, landing flexion and the return
  to standing.
- In browser or engine tests, fix the simulation step and measure in
  simulated time. Software rendering on a loaded host can run far below the
  display rate, which shortens simulated time inside a wall-clock wait and
  distorts speeds measured from frame times.
- Check the controls on keyboard, gamepad and touch, and on every renderer
  path the game ships.
- Capture side views of takeoff, flight and landing and of each pose.
  Report that a person still has to judge the feel.

The Ultima open-source game applies this workflow in C#, with Babylon.js
rendering. [Ultima player motion skill](https://github.com/sufficit/sufficit-game-ultima/blob/main/.agents/skills/ultima-player-motion/SKILL.md)
