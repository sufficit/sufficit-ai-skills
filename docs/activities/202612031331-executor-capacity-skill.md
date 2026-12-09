# Executor capacity skill and public guide

Version 1.0.0 of the [executor capacity skill](../../skills/sufficit/run/sufficit-executor-capacity/SKILL.md)
documents Run account ceilings, administrative personal profiles, and Fleet
capacity requests. It uses the live Fleet contract through the Genius Fleet
tools and requires an authenticated Run administrator client for the Run routes.
It distinguishes accepted requests from verified profiles and explains the
handling of busy and suspended executors.

The public [Fleet guide](https://wiki.sufficit.com.br/Sufficit/Fleet/#capacidade-do-executor-de-um-agente)
documents the profiles, request states, retries, and personal account ceiling.
The Wiki published commit `ed5da61`; the updated section was confirmed live.

The initial skill commit `2e8a738` exposed a pre-existing digest mismatch for
`call-recording-analysis`. A clean worktree at base `96575b9` failed the same
check. The old digest included ignored Python bytecode. Commit `3569811`
recomputed it from checked-in files and made the importer reuse the validator's
digest function, which skips Python cache directories. The regression fails
with the old function and passes with the correction.

The package validator covered 255 skills, the documented catalog and version
checks passed, and the suite passed 79 tests. The Wiki passed its Markdown
coverage check and 27 tests. [Skill CI](https://github.com/sufficit/sufficit-ai-skills/actions/runs/47150779566)
dispatched the [Genius sync](https://github.com/sufficit/sufficit-ai-genius/actions/runs/47150877933).
The public full v2 feed showed the skill at version 1.0.0 and pinned revision
`3569811feeb227f4d975e71d3d16e757c4e97422`. Both downloaded package files matched
the validated working files byte for byte. The legacy subset did not list
the new skill.
