---
name: quepasa-api
description: "Use the QuePasa HTTP API (gateway WhatsApp in Go) the right way — send text and media, list conversations and groups, manage groups, read and set the options of a session, download shared media and contacts, check history and configure/interpret webhooks — with the session token (X-QUEPASA-TOKEN) and never the user key outside your scope. Use when the request involves QuePasa, WhatsApp via gateway, WhatsApp groups, Hermes/Chatwoot message or integration webhooks with QuePasa."
metadata:
  version: "0.2.1"
---

# QuePasa API

QuePasa exposes a WhatsApp session (one number) per token. This skill teaches the routes that work in production, correct authentication and the known production pitfalls. [references/endpoints.md](references/endpoints.md) is the short table of the routes used in Sufficit, with the legacy surface, and [references/webhook-payload.md](references/webhook-payload.md) has the webhook format.

## Complete API reference

QuePasa generates the description of its own API from its source. The twelve files below are that reference, copied unchanged for version `5.26.1125.1212`. Each lists the operations of one family, with the request fields and the response schema:

- [Sessions and pairing](references/api/sessions.md)
- [Chats and conversation history](references/api/chats.md)
- [Joined groups and membership](references/api/groups.md)
- [Messages and WhatsApp Status](references/api/messages.md)
- [Media and profile pictures](references/api/media.md)
- [Conversation lists](references/api/lists.md)
- [WhatsApp channels](references/api/channels.md)
- [Dispatches and dead letters](references/api/dispatches.md)
- [Contacts and identity resolution](references/api/contacts.md)
- [Authentication and accounts](references/api/auth.md)
- [Gateway settings](references/api/settings.md)
- [Health, capabilities, audit and jobs](references/api/system.md)

Read only the family of the operation at hand. Every operation also has an unversioned alias (`/api/groups` beside `/api/v5/groups`) when the gateway enables the aliases.

QuePasa publishes the current reference, with a machine-readable `contract.json`, at `https://quepasa-axu.pages.dev/skills/quepasa-api/SKILL.md`. When `GET /api/v5/system/version` reports a version other than `5.26.1125.1212`, prefer the published one.

## Address and credentials

- `QUEPASA_URL` is the gateway base URL without a trailing slash. Use the URL supplied for this task or the URL configured for this session. Verify the environment before sending credentials. A token marked active in Vault is a stored credential, with no proof that the selected gateway recognizes or can route the session.
- `GET $QUEPASA_URL/api/v5/system/version` and `GET /api/v5/health` are public: use them to confirm that the gateway responds and which version is running.
- Session token — header `X-QUEPASA-TOKEN: <token>`. Identifies one number. It is the default credential for everything: upload, groups, media, webhook.
- User key — `X-QUEPASA-USERKEY: <key>` header. See several sessions (of various numbers/clients) and `GET /api/v5/sessions` even returns their tokens. It is powerful: use it only for the purpose and session for which it was delivered, never to read, send or change other sessions, and never to "discover" someone else's token.
- Never show token or key in response, log, echoed command, file, issue or message. When quoting, mask (`abcd…`). Don't stick the list of raw sessions in the conversation.

## Rules for reading answers

- Read the HTTP status, the safe error fields in the body and `X-QuePasa-Forward-Error` when present. Bodies vary by route. `success: false` means the operation failed even with HTTP 200.
- For a session preflight, use `GET /api/v5/health` with the session token and check the returned session state and account. A public health or readiness check only proves service availability. Before a send, verify the intended account and destination with read-only calls to the same gateway.
- HTTP 401 with `missing user id` means the route did not resolve an authenticated identity. Check the gateway, route and supported credential. HTTP 503 with `owner_unknown` means the gateway could not resolve a live owner for the session. That request stopped before reaching group or message handling. Neither result alone establishes that a token expired or that the account needs pairing. See the [production session runbook](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/quepasa/production/references/runbooks.md#session-not-ready) for operator diagnosis.
- For 404 or 405, check the API prefix, route and HTTP method. For example, `/api/v5/groups/get` uses POST.
- An accepted send returns a `message.id`. Keep it for replies (`inreply`), reactions, edits and reconciliation. A Fleet chat turn accepted for processing is a separate operation. For an agent reply to a group, look for the WhatsApp delivery receipt.

## Identifiers (JID)

- Person: `<digits-with-country-code>@s.whatsapp.net` (e.g. `5511999999999@s.whatsapp.net`).
- Group: `<id>@g.us`.
- LID (new WhatsApp opaque identifier): `<number>@lid`. Convert with `GET /api/v5/contacts/identifier?phone=…` or `?lid=…` when needed.

## Conversations and groups

- `GET /api/v5/chats` lists **direct chats only**. The gateway builds it from the stored messages and leaves groups out by design, whether or not their messages are stored. A group never appears there, and neither does a search made through it. Missing history can also leave a direct chat absent.
- `GET /api/v5/groups` lists the groups the session joined: `{"success":true,"status":"groups","total":N,"groups":[…]}`, with `total` and `groups` omitted when there are none. Each group keeps the gateway's field casing: `JID` (a string ending in `@g.us`), `Name`, `Topic`, `ParticipantCount`, `Participants`, `OwnerJID`. `Participants` can be null or empty in this list; read one group with `POST /api/v5/groups/get?groupid=…` when member details are needed.
- The group list may come from a ten-minute cache. Send `?refresh=1` to bypass it.
- For one combined conversation list, merge `chats[].chat_id` with `groups[].JID`, treating a missing array as empty.
- Read the messages of a group with `GET /api/v5/messages?chatid=<jid@g.us>`.

## Send message

For a recording requested directly through QuePasa, recover and verify the audio using
[Sufficit telephony](../../sufficit/sufficit-api/references/telephony.md#resposta-na-conversa-de-origem).
Send the authorized attachment using the originating session and chat ID.
A request received in Hermes stays in its
[Hermes conversation](../../hermes/api/SKILL.md#call-recording-attachments),
even when QuePasa backs the inbox.

Before an authorized text send to a person, apply [human-readable notification guidance](../../sufficit/clear-technical-writing/references/notifications.md) when drafting an incident notice or support request. Use WhatsApp `*bold*` titles, real newlines, blank lines and short blocks; do not send a dense diagnostic dump. Review the exact `text` payload before sending. A request to improve future formatting does not authorize resending or editing an existing message.

`POST $QUEPASA_URL/api/v5/messages` with `X-QUEPASA-TOKEN`:

```json
{ "chatid": "<jid>", "text": "Hello!", "trackid": "my-system", "inreply": "<optional-id>" }
```

- `chatid` is the group (`…@g.us`) or the person (`…@s.whatsapp.net`).
- `trackid` identifies the system you sent; webhook returns this value and allows you to ignore the echo itself (prevents bot loops).
- File: same endpoint with `url` (downloaded by the server) or `content` (`data:<mime>;base64,…`) and `fileName`; view fields `poll`, `location`, `contact`, `sticker`, `link` in reference.
- Confirm `success: true` and a nonempty `message.id` before reporting that QuePasa accepted the send. The recipient’s read status requires separate evidence. If the outcome is uncertain, check the group history or delivery record before any retry.

## Pin a message

`POST $QUEPASA_URL/api/v5/messages/pin` with `X-QUEPASA-TOKEN` pins (or unpins) a message for everyone in its chat:

```json
{ "messageid": "<id>", "action": "pin", "duration": 604800 }
```

- `action` is `pin` (default) or `unpin`. `duration` is in seconds and must be `86400` (24 h), `604800` (7 days, default) or `2592000` (30 days); it is ignored when unpinning.
- Only `messageid` identifies the message: it must be in this session's cache (sent or received). The chat and the author come from the cache.
- In groups the session may need to be an admin, depending on the group's settings; WhatsApp's refusal comes back as `success: false`.
- **List pins:** `GET $QUEPASA_URL/api/v5/messages/pin?chatid=<chat>` returns `pins[]` (`messageid`, `pinnedby`, `eventat`, `expiresat`), newest first, only those still in force. WhatsApp has no query for pins: the list is what this session recorded from pin/unpin events since the gateway started tracking them, so an older pin can be missing. Say so when the list is empty.
- **Pins by others:** a pin/unpin made by anyone arrives on the webhook as `type: "system"` with `inreply` = target and `pin` = `{action, messageid, duration, expiresat}`.
- These routes exist only in builds newer than `5.26.1016.2016`. An older gateway answers a plain `404 page not found`: report that the gateway needs an update, not that the message or group is missing. Check `GET /api/v5/system/version` when in doubt.

## Vote on a poll

Received polls arrive as `type: "poll"` with `poll` = `{question, options, selections}` (`selections` 0 = any number).

```json
POST $QUEPASA_URL/api/v5/messages/poll/vote
{ "messageid": "<poll id>", "options": ["Sunday 16:00"] }
```

- Choose by `options` (names, case-insensitive) and/or `indexes` (1-based). Both empty removes this account's vote; a new vote replaces the previous one.
- Vote only when the person you act for asked you to, and say which option you voted.
- Only polls received or sent while the session was connected can be voted on (the vote is encrypted with the poll's secret). Builds up to `5.26.1016.2016` lack the route (plain `404 page not found`) and deliver polls as unhandled messages.

## Administer groups

All with `X-QUEPASA-TOKEN`; the session needs to be group admin to change. The group goes in `?groupid=<jid@g.us>` and/or in the body as `group_jid`.

| Action | Route v5 |
| --- | --- |
| List session groups | `GET /api/v5/groups` |
| Create | `POST /api/v5/groups` `{"title":"…","participants":["<jid>",…]}` |
| Details | `POST /api/v5/groups/get?groupid=…` |
| Participants | `PUT /api/v5/groups/participants` `{"group_jid":"…","action":"add\|remove\|promote\|demote","participants":[…]}` |
| Name | `PUT /api/v5/groups/name` `{"group_jid":"…","name":"…"}` |
| Description | `PUT /api/v5/groups/description` `{"group_jid":"…","topic":"…"}` |
| Photo | `PUT /api/v5/groups/photo` `{"group_jid":"…","image_url":"…"}` or `"remove_img":true` |
| Permissions | `PUT /api/v5/groups/permissions?groupid=…` `{"members_can_send_messages":bool,"members_can_edit_group_settings":bool}` |
| Invitation link | `GET /api/v5/groups/invite?groupid=…` → `url` |
| Revoke link | `DELETE /api/v5/groups/invite?groupid=…` (returns the new) |
| Pedidos de entrada | `GET /api/v5/groups/requests?groupid=…`; aprovar/recusar com `POST` `{"group_jid":"…","action":"approve\|reject","participants":[…]}` |
| Quit | `POST /api/v5/groups/leave?groupid=…` |

The old surface (without `v5`) remains active and uses other names: `GET /api/groups/getall`, `GET /api/groups/get?groupId=…`, `POST /api/groups/create`. Do not mix: `/api/v5/groups/getall` and `/api/v5/groups/create` do not exist (404).

- **Create** answers HTTP 200 with `{"success":true,"groupinfo":{…}}`. The title is required and limited to 25 UTF-8 bytes (an accented letter counts as two), and at least one participant is required. WhatsApp adds each participant on its own: in `groupinfo.Participants[]`, `Error` equal to `0` means added and any other value is a refusal. **The group exists even when some participants were refused**: report the refusals instead of creating the group again.
- Refusals answer `400` or `500` with `{"result":"…"}` and no `success` field: read the HTTP status and `result`.

### Invite people

Direct Add (`action: add`) may fail for contact privacy. The preferred pattern is to send the invitation link in private to each person:

1. `GET /api/v5/groups/invite?groupid=<group>` → `url`.
2. For each person, `POST /api/v5/messages` with `chatid` = `<digits>@s.whatsapp.net` and a short text with the link.
3. If the group requires approval, follow `GET /api/v5/groups/requests` and approve only those invited.

Never publish the link in a group of others or public channel; revoke it if it leaks.

## Media, shared and historical contacts

- Download media from a message: `GET /api/v5/media/messages?messageid=<id>` returns the binary with the original `Content-Type`. The old route `/api/v5/download` does not exist (404).
- Shared contact (`type: "contact"`): the webhook text only brings the displayed name; the full vCard (`text/x-vcard`, with the phone) comes through the same media route.
- See message/historical: `GET /api/v5/messages?messageid=<id>` (also accepted `chatid`, `type`, `fromme`, `search`, `page`, `limit`); an exact message: `POST /api/v5/messages/get?messageid=<id>`.

## Session options

`POST /api/v5/sessions/get` returns the session and its options under `session`. Groups, broadcasts and receipts each have three states: `true` and `false` are set on the session; `null` means inherited, so the default of the gateway applies. With groups disabled, group messages are neither stored nor delivered: no group shows up and none can be read.

- The read names are `groups`, `broadcasts`, `readReceipts` and `deliveryReceipts`.
- To change them, `PATCH /api/v5/sessions` with only the keys that should change, for example `{"groups":true}`. In the patch the receipts are lowercase: `readreceipts`, `deliveryreceipts`.
- Send the number `0` to return an option to inherited. JSON `null` is read as "option not sent" and changes nothing.
- Never use `POST /api/v5/session/option` to set a value. It takes the option name in the query, the body or the `X-QUEPASA-OPTION` header, and only cycles it: unset, true, false.
- An option belongs to someone's number: change it only on an explicit request.

## Webhooks

- Configure with session token: `POST $QUEPASA_URL/webhook` (legacy, without a prefix) with `{"url":"https://…","forwardinternal":false,"trackid":"…"}`; `GET /webhook` list and `DELETE /webhook` removes. There is no `/api/v5/webhooks`; the equivalent v5 is `/api/v5/dispatches/webhooks`.
- Payload useful fields: `id`, `chat.id`, `text`, `type`, `fromme`, `frominternal`, `fromhistory`, `timestamp`, `participant`, `attachment`, `wid`. Details and types in [references/webhook-payload.md](references/webhook-payload.md).
- `wid` is the session number itself (e.g. `<digits>:48@s.whatsapp.net`). In group, a `@<wid-digits>` mention in `text` is someone talking to the bot.
- Ignore `fromme: true`/`frominternal: true` when deciding to respond, so as not to talk to yourself.

## Traps (lived in production)

- Restart the QuePasa service disconnects all sessions for a few moments (all numbers, all customers). Never restart to "test"; if inevitable, it is a human decision during an agreed maintenance window.
- Never test with a copy of a real session: two clients using the same session make WhatsApp take down the legitimate (`stream_replaced`). Use a test session of your own.
- `success: false` with HTTP 200 is error — never report success without `success: true`.
- Route v5 with legacy name (`getall`, `create`, `download`) → 404; check out the table before trying blind variations.
- Do not create, delete, pair (`/session/pair`, QR code) or disable sessions without explicit request: this affects someone's production number.
- Do not use the user key to bypass a 401 session token.
- `GET /api/v5/chats` never lists a group, stored messages or not. That is by design, not a permission problem: read `GET /api/v5/groups`.
- `POST /api/v5/session/option` does not set an option, it cycles it. Use `PATCH /api/v5/sessions`.
