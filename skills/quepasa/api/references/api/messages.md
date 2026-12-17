# Messages and WhatsApp Status

QuePasa 5.26.1125.1212, canonical API v5.

[QuePasa API](../../SKILL.md#complete-api-reference) · [Operations](#operations) · [Behaviors](#behaviors)

## JSON schemas

- [Message requests and API responses](messages-api.md)
- [Session, attachments, actions, cards, chats and contacts](messages-models.md)
- [Forms, lists, location, WhatsApp messages, pins and polls](messages-content.md)

## Behaviors

- Send with JSON for text and structured messages or `multipart/form-data` with `file` for streamed media. Use a unique `Idempotency-Key` for retryable sends and preserve it only for the same logical operation. A send timeout can leave delivery unconfirmed. Check message state before resending.
- Status media is a single JPEG, PNG, MP4, GIF, MP3, WAV or Ogg file up to 16 MB. Photos, video and GIF can carry text. Voice status is limited to 30 seconds and has no caption. The session token selects the account whose configured Status audience is used.

## Operations

### `DELETE /api/v5/messages`

Revoke a WhatsApp message.

- Unversioned alias `DELETE /api/messages` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and messageid.
- HTTP 200. [`models.QpResponse`](messages-models.md#modelsqpresponse).

### `DELETE /api/v5/messages/react`

Add or remove a message reaction.

- Unversioned alias `DELETE /api/messages/react` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and api.ReactionRequest JSON.
- Request schemas. [`api.ReactionRequest`](messages-api.md#apireactionrequest).
- HTTP 200. [`models.QpResponse`](messages-models.md#modelsqpresponse).

### `GET /api/v5/me/messages`

List stored messages across owned sessions.

- Unversioned alias `GET /api/me/messages` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Query page, limit, chatid and search.
- HTTP 200. [`UserMessages`](messages-api.md#usermessages).

### `GET /api/v5/messages`

List stored messages for one session.

- Unversioned alias `GET /api/messages` when canonical aliases are enabled.
- Access. Authenticated with read access to the selected resource or session.
- Request. Session token. Query chatid and history/pagination filters.
- HTTP 200. [`api.ReceiveResponse`](messages-api.md#apireceiveresponse).

### `GET /api/v5/messages/pin`

List pins for a WhatsApp chat.

- Unversioned alias `GET /api/messages/pin` when canonical aliases are enabled.
- Access. Authenticated with read access to the selected resource or session.
- Request. Session token and chatid.
- HTTP 200. [`api.PinListResponse`](messages-api.md#apipinlistresponse).

### `PATCH /api/v5/messages`

Edit a sent message.

- Unversioned alias `PATCH /api/messages` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token, messageid and updated text.
- HTTP 200. [`EditResult`](messages-api.md#editresult).

### `POST /api/v5/messages`

Send text, media or other supported content.

- Unversioned alias `POST /api/messages` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and target chatid. JSON or multipart file. See send behavior.
- HTTP 200. [`api.SendResponse`](messages-api.md#apisendresponse).

### `POST /api/v5/messages/actions`

Send an experimental WhatsApp action message.

- Unversioned alias `POST /api/messages/actions` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and api.SendActionRequest JSON.
- Request schemas. [`api.SendActionRequest`](messages-api.md#apisendactionrequest).
- HTTP 200. [`api.SendResponse`](messages-api.md#apisendresponse).

### `POST /api/v5/messages/get`

Read a stored message by its provider ID.

- Unversioned alias `POST /api/messages/get` when canonical aliases are enabled.
- Access. Authenticated with read access to the selected resource or session.
- Request. Session token and messageid.
- HTTP 200. [`api.MessageResponse`](messages-api.md#apimessageresponse).

### `POST /api/v5/messages/interactive`

Send an interactive message.

- Unversioned alias `POST /api/messages/interactive` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and api.SendInteractiveRequest JSON.
- Request schemas. [`api.SendInteractiveRequest`](messages-api.md#apisendinteractiverequest).
- HTTP 200. [`api.SendResponse`](messages-api.md#apisendresponse).

### `POST /api/v5/messages/lid/direct`

Send text directly to a WhatsApp LID.

- Unversioned alias `POST /api/messages/lid/direct` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and api.LIDDirectSendRequest JSON.
- Request schemas. [`api.LIDDirectSendRequest`](messages-api.md#apiliddirectsendrequest).
- HTTP 200. [`api.SendResponse`](messages-api.md#apisendresponse).

### `POST /api/v5/messages/links`

Send a clickable link card.

- Unversioned alias `POST /api/messages/links` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and api.SendLinkRequest JSON.
- Request schemas. [`api.SendLinkRequest`](messages-api.md#apisendlinkrequest).
- HTTP 200. [`api.SendResponse`](messages-api.md#apisendresponse).

### `POST /api/v5/messages/pin`

Pin or unpin a WhatsApp message.

- Unversioned alias `POST /api/messages/pin` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token, messageid and api.PinRequest JSON.
- Request schemas. [`api.PinRequest`](messages-api.md#apipinrequest).
- HTTP 200. [`models.QpResponse`](messages-models.md#modelsqpresponse).

### `POST /api/v5/messages/poll/vote`

Vote on a WhatsApp poll.

- Unversioned alias `POST /api/messages/poll/vote` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token, messageid and api.PollVoteRequest JSON.
- Request schemas. [`api.PollVoteRequest`](messages-api.md#apipollvoterequest).
- HTTP 200. [`api.PollVoteResponse`](messages-api.md#apipollvoteresponse).

### `POST /api/v5/messages/react`

Add or remove a message reaction.

- Unversioned alias `POST /api/messages/react` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and api.ReactionRequest JSON.
- Request schemas. [`api.ReactionRequest`](messages-api.md#apireactionrequest).
- HTTP 200. [`models.QpResponse`](messages-models.md#modelsqpresponse).

### `POST /api/v5/messages/retry`

Re-dispatch a previously stored message through configured transports.

- Unversioned alias `POST /api/messages/retry` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and messageid.
- HTTP 200. [`models.QpResponse`](messages-models.md#modelsqpresponse).

### `POST /api/v5/status/publish`

Publish a WhatsApp Status.

- Unversioned alias `POST /api/status/publish` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token. JSON api.StatusPublishRequest or multipart file with optional caption.
- Request schemas. [`api.StatusPublishRequest`](messages-api.md#apistatuspublishrequest).
- HTTP 200. [`models.QpResponse`](messages-models.md#modelsqpresponse).
