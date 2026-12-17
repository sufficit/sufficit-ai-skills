# Sessions and pairing

QuePasa 5.26.1125.1212, canonical API v5.

[QuePasa API](../../SKILL.md#complete-api-reference) · [Operations](#operations) · [Behaviors](#behaviors)

## JSON schemas

- [Pairing, session state, disconnections and rate limits](sessions-pairing.md)
- [Creation, updates, search, export and transfer](sessions-management.md)
- [Events, diagnostics, dispatch and WhatsApp state](sessions-events.md)

## Behaviors

- Read configured flags from `session` in `POST /sessions/get`. A JSON `null` means inherit, `false` explicitly disables, and `true` explicitly enables. Keep those three values distinct. The per-option effective fields, when present, report the resolved policy.
- The read names `readReceipts` and `deliveryReceipts` become lowercase `readreceipts` and `deliveryreceipts` in `PATCH /sessions`. To set only groups, send `{"groups":true}`. Omit all unrelated keys. For ordinary pointer-backed Boolean fields such as groups, use numeric `0` to clear the override. JSON `null` is treated as omission in that patch. The call policy has its own presence and null semantics.
- `POST /session/option` accepts the option name in JSON, query, or `X-QUEPASA-OPTION`. Ordinary tri-state flags cycle unset → true → false → unset. The returned `value` is Boolean and cannot tell unset from false. Inspect `session.<field>`. The dedicated call policy cycles inherit → process → reject → ignore → inherit. Use the idempotent patch when the requested value is already known.
- The session reads include a temporary `server` alias for `session`. Prefer the canonical `session` key. Snapshot metadata can mark data from a fallback. Check it before treating a read as current. Session export bundles include linked-device credentials and should be handled as secrets.

### Read and set only the groups option

```bash
curl --fail-with-body --silent --show-error -X POST "$QUEPASA_API/sessions/get" \
  -H "X-QUEPASA-USERKEY: $QUEPASA_USER_KEY" \
  -H "X-QUEPASA-TOKEN: $QUEPASA_SESSION_TOKEN" | jq '.session.groups'
curl --fail-with-body --silent --show-error -X PATCH "$QUEPASA_API/sessions" \
  -H "X-QUEPASA-USERKEY: $QUEPASA_USER_KEY" \
  -H "X-QUEPASA-TOKEN: $QUEPASA_SESSION_TOKEN" \
  -H 'Content-Type: application/json' --data '{"groups":true}'
```

Read the flag with the first request again to verify the update. In JavaScript, use
`option === null` for inherited and `option === false` for explicitly disabled.

## Operations

### `DELETE /api/v5/sessions`

Delete the selected session.

- Unversioned alias `DELETE /api/sessions` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token. Deletion may return an empty body.
- HTTP 200. [`models.QpResponse`](sessions-events.md#modelsqpresponse).
- HTTP 204. Empty body.

### `GET /api/v5/session/events`

Read connection history for one session.

- Unversioned alias `GET /api/session/events` when canonical aliases are enabled.
- Access. Authenticated with read access to the selected resource or session.
- Request. Query id or session token, limit and cursor.
- HTTP 200. [`api.SessionEventsResponse`](sessions-events.md#apisessioneventsresponse).

### `GET /api/v5/session/export`

Export a portable linked-device bundle.

- Unversioned alias `GET /api/session/export` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token. Protect the response as credentials.
- HTTP 200. [`SessionExport`](sessions-management.md#sessionexport).

### `GET /api/v5/session/paircode`

Get a phone pairing code.

- Unversioned alias `GET /api/session/paircode` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and phone query. Optional historysyncdays.
- HTTP 200. [`Pairing`](sessions-pairing.md#pairing).

### `GET /api/v5/session/qrcode`

Get a QR code for a session.

- Unversioned alias `GET /api/session/qrcode` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and optional historysyncdays query.
- HTTP 200. [`Pairing`](sessions-pairing.md#pairing).

### `GET /api/v5/sessions`

List visible sessions and the gateway version.

- Unversioned alias `GET /api/sessions` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Optional limit and cursor for the collection, or id to read one session.
- HTTP 200. [`SessionList`](sessions-management.md#sessionlist) or [`SessionDetail`](sessions-management.md#sessiondetail).

### `PATCH /api/v5/sessions`

Update only the session fields supplied.

- Unversioned alias `PATCH /api/sessions` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and JSON patch. See the session option rules and examples.
- Request schemas. [`SessionPatch`](sessions-management.md#sessionpatch).
- HTTP 200. [`api.InformationResponse`](sessions-events.md#apiinformationresponse) or [`SessionCompat`](sessions-pairing.md#sessioncompat).

### `PATCH /api/v5/sessions/token`

Rename a session token.

- Unversioned alias `PATCH /api/sessions/token` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Current session token and JSON new_token (maximum 100 characters). References must use the returned token after success.
- HTTP 200. [`SessionTokenRename`](sessions-management.md#sessiontokenrename).

### `POST /api/v5/session/debug`

Toggle session debug mode.

- Unversioned alias `POST /api/session/debug` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token. This is a toggle.
- HTTP 200. [`SessionDebug`](sessions-management.md#sessiondebug).

### `POST /api/v5/session/disable`

Request that the selected session stop.

- Unversioned alias `POST /api/session/disable` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token.
- HTTP 200. [`Result`](sessions-pairing.md#result) or [`models.QpResponse`](sessions-events.md#modelsqpresponse).

### `POST /api/v5/session/disconnects/reset`

Reset stored disconnection statistics.

- Unversioned alias `POST /api/session/disconnects/reset` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token.
- HTTP 200. [`DisconnectReset`](sessions-pairing.md#disconnectreset).

### `POST /api/v5/session/enable`

Request that the selected session start.

- Unversioned alias `POST /api/session/enable` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token.
- HTTP 200. [`Result`](sessions-pairing.md#result) or [`models.QpResponse`](sessions-events.md#modelsqpresponse).

### `POST /api/v5/session/import`

Import a portable linked-device bundle.

- Unversioned alias `POST /api/session/import` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. JSON bundle and target token. Treat bundle fields as secrets.
- HTTP 200. [`SessionImport`](sessions-management.md#sessionimport).

### `POST /api/v5/session/option`

Cycle the selected option to its next state.

- Unversioned alias `POST /api/session/option` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and option in the body, query or X-QUEPASA-OPTION. Use PATCH /sessions to set an explicit value.
- HTTP 200. [`SessionToggle`](sessions-management.md#sessiontoggle).

### `POST /api/v5/session/pair`

Link a session using a QR code or phone code.

- Unversioned alias `POST /api/session/pair` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token. JSON method (qrcode or paircode), phone for paircode and optional historysyncdays. Use format=png for raw QR image bytes.
- HTTP 200. [`Pairing`](sessions-pairing.md#pairing) or binary.

### `POST /api/v5/session/restart`

Request that the selected session restart.

- Unversioned alias `POST /api/session/restart` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token.
- HTTP 200. [`Result`](sessions-pairing.md#result) or [`models.QpResponse`](sessions-events.md#modelsqpresponse).

### `POST /api/v5/sessions`

Create a persisted session configuration.

- Unversioned alias `POST /api/sessions` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Optional JSON configuration. Session creation and custom token depend on gateway policy.
- Request schemas. [`api.InfoCreateRequest`](sessions-events.md#apiinfocreaterequest).
- HTTP 201. [`SessionCreated`](sessions-management.md#sessioncreated).

### `POST /api/v5/sessions/get`

Read one session and its configured options.

- Unversioned alias `POST /api/sessions/get` when canonical aliases are enabled.
- Access. Authenticated with read access to the selected resource or session.
- Request. Session token. JSON token is also accepted.
- HTTP 200. [`SessionDetail`](sessions-management.md#sessiondetail).

### `POST /api/v5/sessions/search`

Search and paginate visible sessions.

- Unversioned alias `POST /api/sessions/search` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. JSON query, token, phone, state, page and limit.
- Request schemas. [`SessionSearchRequest`](sessions-management.md#sessionsearchrequest).
- HTTP 200. [`SessionSearch`](sessions-management.md#sessionsearch).

### `PUT /api/v5/session/name`

Set the WhatsApp profile name.

- Unversioned alias `PUT /api/session/name` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and JSON name.
- HTTP 200. [`SessionName`](sessions-management.md#sessionname).

### `PUT /api/v5/session/photo`

Set or remove the WhatsApp profile photo.

- Unversioned alias `PUT /api/session/photo` when canonical aliases are enabled.
- Access. Authenticated with permission to modify the selected resource or session.
- Request. Session token and photo payload.
- HTTP 200. [`PhotoResult`](sessions-pairing.md#photoresult).
