---
name: sufficit-ai-admin
description: "Read and change Sufficit AI administration (ai.sufficit.com.br): Genius Auto routing (classifier instructions, destinations, simulation), Genius application presets by capability, presets, providers, onboarding and credit balances. Use when asked to inspect or adjust Genius Auto, the Genius application or AI presets. Requests go through the Genius fetch tool, which attaches the signed-in credential."
metadata:
  version: "1.0.0"
---

# Sufficit AI administration

The Sufficit AI control API lives at `https://ai.sufficit.com.br/api/ai/...`. It publishes no OpenAPI document, so this skill is the reference for its routes. In Genius, call them with `fetch` (like JavaScript `fetch`): the signed-in Genius credential is attached automatically on this host. Never ask the user for a token and never set `Authorization`.

The server authorizes every call against the user's roles. A `403` means the user lacks the role (administrator for `admin/...`, AI control or manager for the rest): report it as-is; do not try another identity.

## Safety

- Read before writing. Every write replaces what the user sees in the admin screens.
- A write needs a user request that states the change. Show what will change when the text is long.
- `PUT` routes take the full object: send back every field from the `GET`, changing only what was asked. A missing field resets it.
- After a timeout on a write, `GET` again before repeating it.

## Genius Auto

Screen: Sufficit AI → Aplicação Genius → Genius Auto (`/ai/application/genius`). Administrator only.

| Method | Path | Body |
|---|---|---|
| GET | `/api/ai/admin/application/genius/auto` | — |
| PUT | `/api/ai/admin/application/genius/auto` | full configuration (below) |
| POST | `/api/ai/admin/application/genius/auto/simulate` | `{ "text": "user message" }` (1–16000 chars) |

Configuration fields: `enabled`, `isDefault`, `displayName`, `classifierPresetId`, `fallbackPresetId`, `instructions` (the classifier prompt), `destinations` (list of `{ presetId, description, maxReasoningEffort }`), `timeoutSeconds`, `maxTokens`, `auxiliaryPresetId` (nullable), `revision`.

- `revision` is the concurrency token: keep the value from the `GET`. `409` means someone saved in between; `GET` again and reapply the change.
- `400` returns the validation problem in `detail`; fix the field it names.
- To check a new instruction or description, `simulate` a few typical messages after saving and report the chosen `presetId` and `decision`. Simulation spends real credits from the classifier.

Example: change only the classifier instructions.

```text
fetch { url: "https://ai.sufficit.com.br/api/ai/admin/application/genius/auto" }
fetch { url: "https://ai.sufficit.com.br/api/ai/admin/application/genius/auto", method: "PUT",
        body: { ...every field from the GET..., "instructions": "<new text>" } }
```

## Genius application presets

Administrator only. Assigns which preset serves each Genius capability.

| Method | Path | Body |
|---|---|---|
| GET | `/api/ai/admin/application/genius` | — |
| GET | `/api/ai/admin/application/genius/capabilities` | — |
| PUT | `/api/ai/admin/application/genius/{capability}` | `{ "presetId": "<guid>" }` |
| DELETE | `/api/ai/admin/application/genius/{capability}` | — |

## Presets and providers

| Method | Path | Notes |
|---|---|---|
| GET | `/api/ai/presets` | all presets the user can manage; large |
| GET | `/api/ai/presets/{id}` | one preset |
| GET | `/api/ai/presets/usage-summary` | usage per preset |
| PUT | `/api/ai/presets/{id}` | full preset from the `GET` |
| GET | `/api/ai/presets/{id}/backends` | backends of a preset |
| GET | `/api/ai/providers` | providers; secrets are never returned |
| GET | `/api/ai/providers/{key}` | one provider |

Creating or deleting presets, providers and backends is possible (`POST`/`DELETE` on the same paths), but do it only when the user asks for exactly that.

## Workspaces and credits

| Method | Path | Notes |
|---|---|---|
| GET | `/api/ai/onboarding/snapshot` | authorized workspaces (context ids) and balances |
| GET | `/api/ai/credits/{contextId}/balance` | balance of one workspace |
| GET | `/api/ai/credits/{contextId}/transactions` | ledger |

Take `contextId` from the onboarding snapshot; never guess it. Credit adjustments have their own Genius tools with approval; do not post to `credits/adjust` with `fetch`.
