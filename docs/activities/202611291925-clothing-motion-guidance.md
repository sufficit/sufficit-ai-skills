# Clothing motion guidance

Version 1.1.0 of the [game character clothing skill](../../skills/sufficit/game-character-clothing/SKILL.md)
documents separate spring responses by garment, the avatar's local wind
direction, and the cloth response to takeoff, descent, and touchdown. It adds
in-engine checks for the direction of movement, impact, damping and visible
deformation through the frame budget.

The [Ultima garment reaction record](https://github.com/sufficit/sufficit-game-ultima/blob/bc1402b/docs/activities/202611291922-garment-reactions.md)
provides the implementation and browser validation evidence for the example.
The skill leaves spring constants and collision strategy to each game's
garments and performance budget.

The package validator, catalog versions, index, Markdown coverage and unit
suite passed on an isolated copy of the delivery tree.
