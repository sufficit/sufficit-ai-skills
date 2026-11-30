# Changelog

Newest first.

## 1.1.0 — 2026-11-30

- `--namespace` filter and namespace in the results (the wiki now publishes it
  as a search filter).
- Point to the wiki pending page for planned and in-validation items.

## 1.0.1 — 2026-11-30

- Script header names the wiki files it depends on and the wiki smoke job that
  runs it after every publication. No behavior change.

## 1.0.0 — 2026-11-30

- Search the public wiki through its Pagefind index (bundled `scripts/search.mjs`,
  browser evaluation, or web search fallback), read and cite pages, respect
  availability and report gaps through support threads.
