---
name: game-character-clothing
description: "Create and fit 3D game-character clothing. Tune fabric materials and garment reactions to movement, wind, jumps, and contact, then verify them in the engine."
metadata:
  author: "Sufficit"
  version: "1.2.0"
---

# Game character clothing

Start from the actual avatar mesh, rig, scale, and gameplay poses. For a
correction, capture the current outfit and reproduce the problem at the same
camera distance and lighting used for review. Inspect the silhouette, exposed
body, and garment motion before changing the material.

## Fit and drape

- Author each garment as a separate mesh over the avatar. For a new garment,
  start with an editable pattern or mesh. A two-panel top provides a quick
  check of seam orientation and fit. Sew the matching edges, simulate over
  the reference body, then compare a single pattern change under the same
  camera. Keep the editable source alongside its runtime export. Confirm
  imported dimensions and verify export access and asset usage terms when
  using a third-party service or library. [Style3D pattern and handoff exercise](https://www.style3d.com/blog/what-are-the-best-free-3d-clothes-designer-tools-for-beginners-and-experts/)
- Place support where the garment rests, such as shoulders, neckline, or
  waistband. Give the hem, cuffs, and other free edges room to hang under
  gravity. Adjust clearance locally and compare front and side silhouettes.
  Inspect fit in motion after adding ease around elbows, hips, or knees.
  Blender can simulate sewn panels with weighted pin groups and collisions
  against a posed or animated avatar. [Blender cloth shape settings](https://docs.blender.org/manual/en/latest/physics/cloth/settings/shape.html) · [Blender cloth collisions](https://docs.blender.org/manual/en/latest/physics/cloth/settings/collisions.html)
- Preserve the underlying body wherever the garment can open, shift, or let
  light through. At suspicious holes, inspect body visibility, alpha mode,
  face winding and normals, then check garment-body intersections in the
  offending pose. Prefer opaque materials for ordinary opaque fabric.

## Fabric appearance

- Keep weave UVs stable in the garment's rest space. For close views, use
  a tileable weave appropriate to the fabric, with small normal and roughness
  variation and restrained, dye-tinted sheen. Check for moiré and shimmer at
  gameplay distance. Bake small stitches into texture detail and reserve
  geometry for edges and seams that change the silhouette.
- Give visible hems a modest turned edge and check fold shading from both
  sides. Use fabric transmission only where the textile calls for it. Check
  backlighting over the visible body and check glancing light for plastic
  highlights. Treat shader settings and mesh density from sample scenes as
  examples tied to their renderer and camera. [MengTo cloth material study](https://github.com/MengTo/Skills/blob/main/agent-skills/3d/3d-cloth-material/SKILL.md)

## Runtime motion

- Bind the garment to the avatar rig for the main pose. Check transferred
  weights near joints and preserve the intended drape in the bind pose.
  For low-cost secondary motion, apply bounded damped springs to localized
  blend shapes or secondary bones. Keep shoulders, waistbands and other
  supports stable. Tune drag, stiffness and damping by garment so a cuff
  can settle sooner than a loose hood.
- Drive sway from actual travel velocity, turn rate and stride. Project
  environmental airflow into the avatar's local frame and allow gusts to
  move free edges while the avatar is idle. Source wind from the environment
  and account for shelter when the world provides it. Check that the hem
  trails a turn or stop and returns to its resting shape in calm air.
- Use the movement controller's signed vertical velocity and contact state.
  At takeoff, loose cloth hangs back as the body rises. During descent,
  relative airflow can lift free edges. At touchdown, carry the downward
  momentum through a short drop and damped rebound. Scale the impulse with
  impact speed and apply it once on contact. Clear spring state on teleport
  or respawn. Blend compression or reduce motion in seated and grounded
  poses. For large folds or sustained contact, evaluate baked or runtime
  cloth collision within the target frame budget.

## In-engine acceptance

- Reopen the export and verify scale, skin weights, normals, material alpha,
  and deformation targets before importing into the game. Compare the old
  and new garment in motion with the same avatar, camera and lighting.
  Exercise idle in calm air and crosswind, walking, turning, stopping,
  takeoff, descent, touchdown and relevant seated or ground poses. Inspect
  the free edges for lag, clipping and return to the original silhouette.
  [Blender glTF capabilities](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html)
- Test direction, one-time impact and damping in the simulation. In the
  renderer, verify the relevant targets activate in both directions during
  a real jump. Review footage at gameplay distance and check rendering cost
  on target hardware. On frame-limited renderers, verify that takeoff and
  touchdown remain visible within the draw budget.
- In Ultima, reuse the C# controller and GLB bake. The controller supplies
  separate horizontal and vertical offsets for the shirt, trousers and hood.
  The bake keeps the bind geometry and ground-compression target and adds
  distinct lift and drop targets. Use the editable mesh for silhouette or
  topology changes. Run the outfit scenarios on both the main-thread and
  worker renderers when changing the browser contract. [Ultima garment reaction record](https://github.com/sufficit/sufficit-game-ultima/blob/bc1402b/docs/activities/202611291922-garment-reactions.md)

## Related skills

- `game-development`: order of work for a game and which skill to load.
- `create-game-assets`: art direction and provenance records for assets.
- `performance-optimization`: frame budget when garments add draw calls.
- `game-character-locomotion`: movement and poses of the same avatar.
