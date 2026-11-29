# Sufficit.Graphics skill

The [Sufficit.Graphics skill](../../skills/sufficit/sufficit-graphics/SKILL.md) teaches an agent to use the
`Sufficit.Graphics` C# library as what it is: a Blazor 3D visualisation component, not a game engine. The initial
catalog version is 1.0.0.

It covers when to use the library, the packages, showing a glTF model, building and changing a live scene, animation,
picking, camera and lighting, the browser without WebGPU, asset preparation (meshopt and KTX2), performance and a
checklist to run before reporting that a view works.

The text follows the library at commit `b6dbd96` of
[sufficit-graphics](https://github.com/sufficit/sufficit-graphics): one WebGPU renderer, live scenes, picking,
synchronous frames, meshopt and KTX2. The performance figures come from that repository's plan
(`docs/PLAN-MARKET-EVALUATION.md`).

Validation:

- Every C# and Razor snippet in the skill was compiled in a scratch Razor class library that references the library
  projects at that commit: 0 errors, 0 warnings.
- The package validator, the skill index and catalog version checks, Markdown coverage and the unit tests passed
  against an isolated copy of the delivered tree. The local working tree holds ignored `__pycache__` directories
  inside other packages that change their digests, so the copy represents the files being delivered.

Limit: the skill describes an API that still changes between `1.0.x` builds. It tells the reader to prefer the
installed package when the two differ, and it must be revised when the library changes its public surface.
