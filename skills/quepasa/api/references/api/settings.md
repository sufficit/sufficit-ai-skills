# Gateway settings

QuePasa 5.26.1125.1212, canonical API v5.

[QuePasa API](../../SKILL.md#complete-api-reference) · [Operations](#operations)

## JSON schemas

- [Gateway, OAuth, preferences, rate limits and runtime settings](settings-schemas.md)

## Operations

### `DELETE /api/v5/settings/oauth`

Clear OAuth provider overrides.

- Unversioned alias `DELETE /api/settings/oauth` when canonical aliases are enabled.
- Access. System administrator.
- Request. No request parameters.
- HTTP 200. [`OAuthSettings`](settings-schemas.md#oauthsettings).

### `DELETE /api/v5/settings/rate-limits`

Read, set or reset the global rate policy.

- Unversioned alias `DELETE /api/settings/rate-limits` when canonical aliases are enabled.
- Access. System administrator.
- Request. PUT accepts a JSON policy patch. DELETE restores inherited policy.
- HTTP 200. [`RateLimits`](settings-schemas.md#ratelimits).

### `DELETE /api/v5/settings/rate-limits/sessions/{sessionID}`

Read, set or reset a session rate-policy override.

- Unversioned alias `DELETE /api/settings/rate-limits/sessions/{sessionID}` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path sessionID. PUT accepts a JSON policy patch.
- HTTP 200. [`RateLimits`](settings-schemas.md#ratelimits).

### `DELETE /api/v5/settings/runtime-limits`

Read, set or restore global runtime limits.

- Unversioned alias `DELETE /api/settings/runtime-limits` when canonical aliases are enabled.
- Access. System administrator.
- Request. PUT accepts api.RuntimeLimitsRequest JSON.
- Request schemas. [`api.RuntimeLimitsRequest`](settings-schemas.md#apiruntimelimitsrequest).
- HTTP 200. [`api.runtimeLimitsResponse`](settings-schemas.md#apiruntimelimitsresponse).

### `DELETE /api/v5/settings/scoped`

Delete a scoped setting.

- Unversioned alias `DELETE /api/settings/scoped` when canonical aliases are enabled.
- Access. System administrator.
- Request. Query key, contextid and userid.
- HTTP 200. [`DeletedSetting`](settings-schemas.md#deletedsetting).

### `GET /api/v5/settings`

Read current gateway configuration.

- Unversioned alias `GET /api/settings` when canonical aliases are enabled.
- Access. System administrator.
- Request. No request parameters.
- HTTP 200. [`GatewaySettings`](settings-schemas.md#gatewaysettings).

### `GET /api/v5/settings/cable`

Read Cable connection policy.

- Unversioned alias `GET /api/settings/cable` when canonical aliases are enabled.
- Access. System administrator.
- Request. No request parameters.
- HTTP 200. [`CableSettings`](settings-schemas.md#cablesettings).

### `GET /api/v5/settings/oauth`

Read configured OAuth providers and overrides.

- Unversioned alias `GET /api/settings/oauth` when canonical aliases are enabled.
- Access. System administrator.
- Request. No request parameters.
- HTTP 200. [`OAuthSettings`](settings-schemas.md#oauthsettings).

### `GET /api/v5/settings/preferences`

Read preference definitions and effective values.

- Unversioned alias `GET /api/settings/preferences` when canonical aliases are enabled.
- Access. System administrator.
- Request. No request parameters.
- HTTP 200. [`Preferences`](settings-schemas.md#preferences).

### `GET /api/v5/settings/rate-limits`

Read, set or reset the global rate policy.

- Unversioned alias `GET /api/settings/rate-limits` when canonical aliases are enabled.
- Access. System administrator.
- Request. PUT accepts a JSON policy patch. DELETE restores inherited policy.
- HTTP 200. [`RateLimits`](settings-schemas.md#ratelimits).

### `GET /api/v5/settings/rate-limits/sessions/{sessionID}`

Read, set or reset a session rate-policy override.

- Unversioned alias `GET /api/settings/rate-limits/sessions/{sessionID}` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path sessionID. PUT accepts a JSON policy patch.
- HTTP 200. [`RateLimits`](settings-schemas.md#ratelimits).

### `GET /api/v5/settings/restart`

Read gateway restart status.

- Unversioned alias `GET /api/settings/restart` when canonical aliases are enabled.
- Access. System administrator.
- Request. No request parameters.
- HTTP 200. [`Restart`](settings-schemas.md#restart).

### `GET /api/v5/settings/runtime-limits`

Read, set or restore global runtime limits.

- Unversioned alias `GET /api/settings/runtime-limits` when canonical aliases are enabled.
- Access. System administrator.
- Request. PUT accepts api.RuntimeLimitsRequest JSON.
- Request schemas. [`api.RuntimeLimitsRequest`](settings-schemas.md#apiruntimelimitsrequest).
- HTTP 200. [`api.runtimeLimitsResponse`](settings-schemas.md#apiruntimelimitsresponse).

### `GET /api/v5/settings/scoped`

List settings in the selected scope.

- Unversioned alias `GET /api/settings/scoped` when canonical aliases are enabled.
- Access. System administrator.
- Request. Query contextid and userid.
- HTTP 200. [`ScopedSettings`](settings-schemas.md#scopedsettings).

### `POST /api/v5/settings/oauth/test`

Test configured OAuth discovery.

- Unversioned alias `POST /api/settings/oauth/test` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON provider settings or provider identifier.
- HTTP 200. [`OAuthTest`](settings-schemas.md#oauthtest).

### `POST /api/v5/settings/restart`

Request a gateway restart.

- Unversioned alias `POST /api/settings/restart` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON restart mode.
- HTTP 200. [`Restart`](settings-schemas.md#restart).

### `PUT /api/v5/settings`

Replace the global message configuration.

- Unversioned alias `PUT /api/settings` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON message configuration.
- HTTP 200. [`MessageSettings`](settings-schemas.md#messagesettings).

### `PUT /api/v5/settings/cable`

Update Cable connection policy.

- Unversioned alias `PUT /api/settings/cable` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON Cable settings.
- HTTP 200. [`CableSettings`](settings-schemas.md#cablesettings).

### `PUT /api/v5/settings/oauth`

Write OAuth provider overrides.

- Unversioned alias `PUT /api/settings/oauth` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON provider settings.
- HTTP 200. [`OAuthSettings`](settings-schemas.md#oauthsettings).

### `PUT /api/v5/settings/preferences`

Set an environment preference.

- Unversioned alias `PUT /api/settings/preferences` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON key and value string for a supported preference.
- HTTP 200. [`Setting`](settings-schemas.md#setting).

### `PUT /api/v5/settings/rate-limits`

Read, set or reset the global rate policy.

- Unversioned alias `PUT /api/settings/rate-limits` when canonical aliases are enabled.
- Access. System administrator.
- Request. PUT accepts a JSON policy patch. DELETE restores inherited policy.
- HTTP 200. [`RateLimits`](settings-schemas.md#ratelimits).

### `PUT /api/v5/settings/rate-limits/sessions/{sessionID}`

Read, set or reset a session rate-policy override.

- Unversioned alias `PUT /api/settings/rate-limits/sessions/{sessionID}` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path sessionID. PUT accepts a JSON policy patch.
- HTTP 200. [`RateLimits`](settings-schemas.md#ratelimits).

### `PUT /api/v5/settings/runtime-limits`

Read, set or restore global runtime limits.

- Unversioned alias `PUT /api/settings/runtime-limits` when canonical aliases are enabled.
- Access. System administrator.
- Request. PUT accepts api.RuntimeLimitsRequest JSON.
- Request schemas. [`api.RuntimeLimitsRequest`](settings-schemas.md#apiruntimelimitsrequest).
- HTTP 200. [`api.runtimeLimitsResponse`](settings-schemas.md#apiruntimelimitsresponse).

### `PUT /api/v5/settings/scoped`

Write a scoped setting.

- Unversioned alias `PUT /api/settings/scoped` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON key, value, contextid and userid.
- HTTP 200. [`Setting`](settings-schemas.md#setting).
