---
name: game-character-clothing
description: "Create, fit, animate, and review separate 3D clothing meshes for game characters, including garment drape, fabric materials, rigging, and in-engine validation."
metadata:
  author: "Sufficit"
  version: "1.0.0"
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

## Runtime motion and acceptance

- Bind the garment to the avatar rig for the main pose. Check transferred
  weights near joints and preserve the intended drape in the bind pose. For
  low-cost secondary motion, drive localized blend shapes or secondary bones
  with damped springs fed by velocity, turns, stride, and wind. Leave the
  anchor areas stable and let loose sections lag on direction changes and
  settle after stopping. Use contact poses to reduce sway or blend a
  compression shape. For pieces that need large folds or contact, evaluate
  baked cloth or runtime cloth with collision against the target frame budget.
- Reopen the export and verify scale, skin weights, normals, material alpha,
  and deformation targets before importing into the game. Test the old and
  new outfit on the same avatar in idle, walking, turning, jumping, landing,
  and relevant seated or ground poses. Check for clipping, silhouette growth,
  delayed motion, and settling. Check rendering cost on the target hardware
  when adding simulation, geometry, or shader passes. [Blender glTF capabilities](https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html)
- In Ultima, use the existing C# garment motion and GLB tooling when fitting
  a compatible garment. The runtime springs drive authored deformation
  targets while the garment follows the avatar's rig. The existing bake
  command processes an authored mesh, so make silhouette and topology
  changes in the editable source. [Ultima garment motion record](https://github.com/sufficit/sufficit-game-ultima/blob/main/docs/activities/202611291110-independent-garment-motion.md) · [Ultima asset tools](https://github.com/sufficit/sufficit-game-ultima/blob/a3df01e1975b341dd79b13fcbd7070f9e4f74121/tools/Ultima.Tools/GarmentBake.cs)
