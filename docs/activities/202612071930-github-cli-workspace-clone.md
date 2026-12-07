# github-cli 1.3.0: repositories through workspace_clone

Date: 2026-12-07

## Change

The `github-cli` skill told agents to fetch local code with `gh repo clone`. Genius now keeps one
shared workspace per repository for every conversation of an agent, so the skill points to
`workspace_clone` instead: reuse of the workspace that already holds the remote, `attach` (with
`mode: "read"` for dependencies) for builds across repositories, `isolated` for a private branch, the
returned `root_path`/`stable_path` for shell commands, and the Sufficit AI Genius Git companion
(`br.com.sufficit.genius.git`) when Android has no git.

## Sources

- Genius behavior and validation: sufficit-ai-genius `docs/activities/202612072100-multi-repository-workspaces.md`
  and `docs/activities/202612071920-android-git-companion.md`.
- Public page: Sufficit wiki `Sufficit/AI/Genius/repositorios.md`.

## Validation

`scripts/validate.py` (256 packages), `scripts/markdown_coverage.py`, `pytest tests` (79 passed).
Catalog digest and version updated (`catalog/import-manifest.json`, `catalog/upstream-v2.json`).
