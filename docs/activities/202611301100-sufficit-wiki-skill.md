# Sufficit wiki search skill

## Context

The public wiki (wiki.sufficit.com.br) gained a Pagefind full-text index on
2026-11-30, published by its GitHub Pages workflow. No skill told agents to
consult the wiki before explaining a product rule; three skill references only
linked individual pages.

## Changes

- Added the [sufficit-wiki skill](../../skills/sufficit/sufficit-wiki/SKILL.md)
  at version 1.0.0 with `scripts/search.mjs`. The script loads the live
  Pagefind module from the site and prints titles, absolute URLs, excerpts and
  the matching sections ranked by hits (`--json`, `--limit`).
- The skill documents three routes: the script, browser evaluation of
  `/pagefind/pagefind.js` (for Genius `web_open` + `web_eval`) and web search
  with `site:wiki.sufficit.com.br`. It covers reading before answering,
  respecting the availability line, citing anchor links and reporting gaps
  through the support skill.
- Added the skill to both catalog files, the skill index and a unit test for
  the script arguments.

## Validation

The script returned the expected pages from the live index for "caixa postal",
"renovacao" (accent-free), "nao perturbe" and a term with no result; the
browser snippet ran in headless Chromium against the live site. The package
validator, index and version checks, Markdown coverage and unit tests passed
before the commit. Genius picks the revision up through its skill catalog sync.
