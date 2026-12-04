---
name: sufficit-ai-labeling
description: "Label the Sufficit AI labeling queue (/api/labeling/items): read pending model decisions, judge each one with the criteria in this skill and record the label, so Sufficit's own models (Laya memory triage first) learn from people and agents. Use when asked to label, review or clear the labeling queue, or on a recurring labeling schedule. Items hold real user messages."
metadata:
  version: "1.1.0"
---

# Sufficit AI labeling

Sufficit AI queues decisions made by its own models so a person or an agent can say what the right answer was. Each label becomes a training and evaluation example. **An unlabelled item is deleted 24 hours after it arrives**, so the queue only works if someone comes back in less than a day.

The public overview for any reader is <https://wiki.sufficit.com.br/Sufficit/AI/rotulagem-de-aprendizado.html>. **The criteria and the procedure are in this skill**; follow them. When a case is not settled here, leave it out of your labels and report it so the skill can improve.

## Criteria

### `durable_memory` (memory triage)

Question: does this user message state something an assistant should remember in future conversations? The input is `input.user_message`.

`true` when the message states:

| Kind | Fictitious example |
|---|---|
| Stable fact | "Empresa Exemplo's finance team closes the month on the 25th." |
| Preference | "I prefer reports as PDF." |
| Decision | "From now on, deploys always go through main." |
| Correction | "It's not Carlos who handles that, it's Ana." |
| Rule or guideline | "Never call a customer after 6 pm." |
| Procedure | "To release an extension, check the balance first, then the registration." |

`false` for:

| Kind | Fictitious example |
|---|---|
| Ordinary question | "How much is the basic plan?" |
| One-off request | "Analyse the attached files." |
| Current progress or state | "I'm finishing the report." |
| Speculation | "I think the network might be the problem." |
| Acknowledgement or chat | "Ok", "thanks", "continue", "yes, do it". |
| Pasted text without a decision | A log, an email or an error pasted without saying what to do with it. |

Hard cases:

- **In doubt**, ask whether an assistant would need this a month from now. If yes, `true`.
- **Mixed message:** one durable part is enough for `true` ("Can you send the report? And remember Ana signs the contracts now.").
- **Attachments and host metadata:** file names, image sizes, MIME types and similar markers are not facts. Judge only what the person wrote; a message that is only an attachment reference is `false` (`attachment metadata, no fact`).
- **Explicit "remember that…"**: `true` when the content is durable.
- **Password, token or other secret** in the message: `false`, note `contains a secret`. Credentials never become memories.
- **Reminder with a deadline** ("remind me tomorrow at 9 to call"): `false`. A reminder is not a memory.
- **Fact only about the current conversation** ("the file I sent is in folder 2"): `false`.

Disagreements are the valuable labels: never copy the prediction, and always explain a disagreement in the note.

## Routes

Base `https://ai.sufficit.com.br`. Use the `fetch` tool; the session's Sufficit AI credential is attached outside the prompt. Ids always go in the querystring.

| Operation | Route |
|---|---|
| Counters (pending, labeled, nextExpiryUtc) | `GET /api/labeling/items/summary?contextId=&source=` |
| Pending items, soonest expiry first | `GET /api/labeling/items?limit=50&source=` |
| Labelled items, newest first | `GET /api/labeling/items?status=labeled&limit=50` |
| One item | `GET /api/labeling/items/item?id=` |
| Label (replaces an earlier label) | `PUT /api/labeling/items?id=` body `{"value": true, "note": "..."}` |
| Label a multi-question item | `PUT /api/labeling/items?id=` body `{"labels": {"<question>": true}, "note": "..."}` |
| Discard noise | `DELETE /api/labeling/items?id=` |

`contextId` is optional: without it you see every context you can use. An item carries `input` (what the model saw, e.g. `input.user_message`), `questions` (name → type and instructions), `predictions` (the model's answer, e.g. `predictions.durable_memory.noul`, a probability) and `predictor` (which model answered). A `noul` prediction at 0.60 or above means the model said `true`.

## Procedure

1. `GET summary`. If `pending` is 0, stop and say so in one line. A 401 or 403 means the credential lacks the context: report the exact status and stop.
2. `GET` the pending list, 50 at a time, soonest expiry first.
3. For each item read `input` and decide with the criterion below for that question, **before looking at the prediction**. Do not copy the model: the labels are only useful where it can be wrong.
4. `PUT` the label with a short English `note` giving the reason (`standing preference`, `one-off request`, `attachment metadata, no fact`, `contains a secret`).
5. Repeat until `pending` is 0, then `GET summary` again to confirm.
6. `DELETE` only empty text, system noise or a duplicate of an item already in the list. An easy item is not noise.

A question without a section under Criteria has no agreed criterion yet: leave those items unlabelled (they expire) and tell the user which question appeared.

## Report

Answer in the user's language with:

- how many items you labelled, with the true/false split per question;
- how many disagreed with the model, and up to three disagreements with the reason (quote at most a short fragment of the text);
- any case the criteria did not settle, so it can be added here.

## Privacy

Items are real user messages. Read and label them only through the API. Never copy their text into files, spreadsheets, chats, memories or other tools, and never save it with `memory_save`.

## Recurring work

When asked to keep the queue clear, schedule this procedure at an interval shorter than 24 hours (6 hours is the default), doing nothing when `pending` is 0 and notifying only on failure.
