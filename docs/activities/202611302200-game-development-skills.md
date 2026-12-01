# Game development skills

Date: 2026-11-30.

## Request

The owner asked to improve the game skills using what is good in
<https://github.com/gamedev-skills/awesome-gamedev-agent-skills>, because several
games are being built with Genius.

## Investigation

- The collection (revision `93d39af1870675611f2542b4aa417cd42b2314a0`, Apache-2.0,
  original work per its NOTICE) has 73 packages: engines (Godot, Unity, Unreal,
  Roblox, Ebitengine, web and others), 15 engine-neutral disciplines, 9 genres,
  5 workflows and a router.
- Our catalog had three game packages: `game-character-locomotion`,
  `game-character-clothing` and `sufficit-graphics`. Nothing covered scoping a
  first build, genres, input, camera, feedback, AI, levels, saves, audio or UI.
- Our game in production (Ultima) is C# on Blazor WebAssembly, so engine packages
  do not apply. The engine-neutral packages do, although their samples are in
  Godot and Unity.
- The mirrored files were scanned for network calls, process execution and
  instructions addressed to the agent. None found; the four helper scripts are
  local, offline checks.

## Changes

- New source `gamedev` in the catalog and 26 packages mirrored unchanged under
  `skills/gamedev/{disciplines,genres,workflows}`, with ids `gamedev-<name>`:
  all 15 disciplines, all 9 genres, `prototype-fast` and `game-docs`.
- New Sufficit package [`game-development`](../../skills/sufficit/game-development/SKILL.md)
  1.0.0: order of work, which skill to load, how to read the mirrored samples in
  another stack, validation and delivery.
- `game-character-locomotion` 1.3.0 and `game-character-clothing` 1.2.0 gained a
  related skills section.
- Licence and NOTICE copied to `licenses/`; `THIRD_PARTY_NOTICES.md` and the
  README updated. The README total was stale (217) and now matches the catalog (253).

## Preferred stack (owner decision, same day)

The owner asked that the development skill prefer Sufficit.Graphics and the Ultima
game engine. `game-development` 1.1.0 gained a "Preferred stack" section: C# on
Blazor WebAssembly, `Sufficit.Graphics*` for rendering and fixed stepping, and
Ultima's `engine/Ultima.Terrain` as the game layer, with the facts checked in the
Ultima repository (the engine is source under MIT, not a package; the Graphics
renderer is still behind `?renderer=graphics` with Babylon.js as default). It also
states when not to force the stack. `sufficit-graphics` 1.4.0 no longer says "do
not use it as a game engine": it is the renderer, and the game layer comes from
the game.

## Validation and delivery

`scripts/validate.py` (253 packages), `build_skill_index.py --check`,
`catalog_versions.py --check`, `markdown_coverage.py` and the unit tests passed.

## Limits

- Not imported: engine packages, the router, `game-jam`, `itch-publish` and
  `steam-publish`. The import script accepts at most 256 catalog entries and the
  catalog now has 253.
- The mirrored packages name engine skills that are not in this catalog;
  `game-development` tells the agent what to do in that case.
- No game was built with the new skills in this delivery, so their effect on
  Genius output is not measured. Genius only sees them after its catalog is
  synchronised to this revision.
