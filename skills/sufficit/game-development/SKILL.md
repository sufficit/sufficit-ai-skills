---
name: game-development
description: "Entry point for building or improving a game: scope a playable first build, pick the matching genre and discipline skills from the catalog, translate their engine examples to the project's stack, and validate on a fixed simulation step before a person judges the feel. Use when asked to create a game, add a mechanic, make a game feel better, or decide which game skill to load."
metadata:
  author: "Sufficit"
  version: "1.0.0"
---

# Game development

Use this skill first when the request is about a game. It decides the order of
work and which specialised skill to load. It does not replace them.

## Order of work

1. **Read the project before choosing anything.** Find the engine or
   framework, the language, how the game is built and started, and its
   tests. An existing game keeps its stack. For a new game with no stated
   stack, propose the smallest one that runs where the person will play it
   (a browser game is the easiest to share) and state the choice.
2. **Write the core loop in one sentence**: what the player does every few
   seconds, what the goal is and what ends a run. If the sentence needs
   "and" more than once, cut scope.
3. **Build the smallest playable version first** with placeholder shapes:
   one screen, one mechanic, a win or fail state and a restart. Load
   `prototype-fast` for this step.
4. **Make it run and play it** before adding content. A build that does not
   start is not progress.
5. **Add one system at a time**, each with a check that can fail. Load the
   skill for that system from the table below.
6. **Add feedback last**, on top of mechanics that already work
   (`game-feel`, `audio-design`).
7. **Record decisions** when the game will outlive the session
   (`game-docs`).

## Which skill to load

| Need | Skill |
| --- | --- |
| First playable build, cutting scope | `prototype-fast` |
| Genre rules and the usual failure points | `platformer`, `puzzle`, `roguelike`, `rpg`, `card-game`, `tower-defense`, `fps-shooter`, `survival-crafting`, `visual-novel` |
| Input mapping, buffering, rebinding, gamepad and touch | `input-systems` |
| Camera follow, framing, look-ahead | `camera-systems` |
| Shake, hit-stop, easing, squash and stretch | `game-feel` |
| Stable physics, timestep, tunnelling | `physics-tuning` |
| Enemy and companion behaviour, pathfinding | `game-ai`, `ai-behavior-trees-utility-ai` |
| Levels, pacing, difficulty curve | `level-design` |
| Generated maps, noise, dungeons | `procedural-gen` |
| Menus, HUD, readability | `game-ui-ux` |
| Sound, mixing, adaptive music | `audio-design` |
| Saving, versions and migration of save data | `save-systems` |
| Branching dialogue | `dialogue-systems` |
| Art direction, sprites, 3D assets and their provenance | `create-game-assets` |
| Frame budget, profiling | `performance-optimization` |
| Shaders and screen effects | `shader-programming` |
| Design document, architecture notes | `game-docs` |
| 3D character pace, turning, jump, poses | `game-character-locomotion` |
| Clothes on a 3D character | `game-character-clothing` |
| 3D scenes in C# and Blazor with WebGPU | `sufficit-graphics` |

Load one or two skills for the task at hand, not the whole table.

## Reading the mirrored skills

The genre, discipline and workflow skills are mirrored from
[awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)
without changes. Their code samples are written for Godot and Unity, and
some name engine skills that are not in this catalog.

- Take the rule, the numbers and the pitfalls. Rewrite the sample in the
  project's language and engine; do not add an engine to run a sample.
- Map the engine concepts to what the project has: a signal or C# event is
  any event the game already emits; a tween is an eased value updated per
  frame; `time_scale` is the factor the game applies to its simulation
  delta; a camera offset is a visual-only offset applied after the follow
  logic.
- When a skill points to an engine skill that is not installed
  (`godot-*`, `unity-*`, `unreal-*`, `phaser-*`), read the API of the
  project's own engine instead.
- Do not edit the mirrored files. Project-specific rules belong in the
  project or in a Sufficit skill.

## Validation

- Keep the simulation on a fixed step and measure in simulated time. A
  loaded host or software rendering runs below the display rate, which
  distorts anything measured from frame times.
- Test rules without rendering: movement, collisions, scoring, win and
  fail states, save and load. Add a seed to anything random so a failure
  can be replayed.
- Confirm that the running game loaded the build you changed before tuning
  values.
- Check every input the game supports (keyboard, gamepad, touch) and the
  smallest screen it targets.
- Open the game and play the changed part. Capture a screenshot or a short
  recording as evidence.
- Say plainly that a person still has to judge whether it is fun and how
  it feels. Automated checks cannot answer that.

## Assets and licences

Check the licence of every asset, font, sound and animation before adding
it, and keep the source and licence beside the file. Prefer CC0 or assets
generated for the project. `create-game-assets` covers provenance records;
`game-character-locomotion` lists animation sources with their licences.

## Delivering

A playable build is the deliverable: a link or a file the person can open,
with the controls stated in one line. Report what was tested, on which
inputs and screens, and what was not.
