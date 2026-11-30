# Chat writing skill

Date: 2026-11-30.

## Request

The owner reported that Caio, the N1 agent that answers customers in Hermes, sent
unformatted paragraphs ("caio respondendo sem formatação, falta a skill de chat").
Example: a WhatsApp reply listing 12 DIDs and their destinations in one paragraph,
whose opening total (10) also disagreed with the list.

## Decision

- New package [`sufficit-chat-writing`](../../skills/sufficit/sufficit-chat-writing/SKILL.md)
  1.0.0 is the single source for chat length, data layout and per-channel markup.
- The chat section of
  [`clear-technical-writing`](../../skills/sufficit/clear-technical-writing/SKILL.md)
  (now 1.3.0) and its notifications reference point to the new skill instead of
  repeating the rules.

## Evidence used for the markup rules

Hermes renders outgoing text with CommonMark before the channel send
(`Messages::MarkdownRendererService`; QuePasa and Meta WhatsApp declare
`markdown_renderer: :render_whatsapp`). In that renderer `**text**` becomes
WhatsApp `*text*`, while a single `*text*` is emphasis and reaches WhatsApp as
`_text_` (italic). The Instagram renderer outputs `*text*`, which Instagram shows
literally. The Telegram renderer turns a single line break into a space. Direct
QuePasa sends (Fleet WhatsApp groups) do not pass through this renderer, so they
use native WhatsApp `*bold*`.

## Validation

`scripts/validate.py` (226 packages), `build_skill_index.py --check`,
`catalog_versions.py --check`, `markdown_coverage.py` and the unit tests passed.

## Limits

The Fleet binding, the Hermes brief pointer and the rehearsal are recorded in the
Fleet repository (`docs/activities/*-caio-chat-formatting.md`).
