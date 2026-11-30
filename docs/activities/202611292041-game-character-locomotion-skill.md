# Game character locomotion skill

## Investigation

The maintainer asked for the Ultima movement, jump, controller and pose work
to be documented as skills and for pose libraries to be researched. Ultima
had tuned its controller in C#: steered turns, a shorter pivot, a stick pace
curve, a 1.75 m/s walk on a longer stride, a jump with takeoff, flight and
landing phases, and jump buttons on gamepad and touch. Its browser tests
had measured wall time under software rendering, which distorted speeds.

The pose research compared CC0 animation packs, motion-capture databases and
commercial libraries by licence, format and content. The free Quaternius
Universal Animation Library Standard packs contain crouch, sit, kneel, dance,
idle gesture and garden clips on Unreal mannequin bone names.

## Changes

- Added the [game character locomotion skill](../../skills/sufficit/game-character-locomotion/SKILL.md)
  at version 1.0.0. It covers pace and cadence, steering, pivots, stick pace,
  jump phases, multi-device jump input, pose sources with their licences,
  pose application and validation on a fixed simulation step.
- Added the skill to both catalog files and to the skill index.
- The game-specific workflow lives in the Ultima repository as the
  ultima-player-motion skill.

## Validation and delivery

The package validator, skill index check, catalog version check, Markdown
coverage and unit tests ran before the commit. Licence statements come from
the publishers' pages read on 2026-11-29. The CMU FAQ page could not be
fetched, so its terms are cited from the BVH conversion's release notes.

## Version 1.1.0

Ultima's first authored poses showed that two rigs with Unreal mannequin
bone names can differ by up to 140° in bind orientation. Version 1.1.0 adds
the actor-space delta method, the rest-clip identity check, compact
hash-checked export, continuous rendering while a pose animates, and
world-space contact measurement. The package validator, index and version
checks, Markdown coverage and unit tests ran before the commit.

## Version 1.2.0

Ultima's crouch showed that a longer neck on the avatar folds the head
lower than the source clip, and that a renderer path can keep running an
older engine build. Version 1.2.0 adds the forward-kinematics comparison,
torso scaling, depth matching for crouch and seat, and a check that each
renderer path loads the rebuilt code. The package validator, index and
version checks, Markdown coverage and unit tests ran before the commit.
