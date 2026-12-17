# Authentication and accounts

QuePasa 5.26.1125.1212, canonical API v5.

[QuePasa API](../../SKILL.md#complete-api-reference) · [Operations](#operations) · [Provider routes](#provider-defined-routes)

## JSON schemas

- [Accounts, contexts, login, users and API keys](auth-accounts.md)
- [Sessions, rate limits, grants and connection diagnostics](auth-sessions.md)

## Operations

### `DELETE /api/v5/auth/contexts`

Remove a context access grant.

- Unversioned alias `DELETE /api/auth/contexts` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Provide contextid in query or JSON.
- HTTP 200. [`Removed`](auth-sessions.md#removed).

### `DELETE /api/v5/auth/contexts/members`

Remove a context member.

- Unversioned alias `DELETE /api/auth/contexts/members` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Context identifier and target member.
- HTTP 200. [`Removed`](auth-sessions.md#removed).

### `DELETE /api/v5/auth/contexts/owned`

Remove an owned context.

- Unversioned alias `DELETE /api/auth/contexts/owned` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Context identifier.
- HTTP 200. [`Removed`](auth-sessions.md#removed).

### `DELETE /api/v5/users/{id}`

Delete a user by ID.

- Unversioned alias `DELETE /api/users/{id}` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path id.
- HTTP 200. [`ResultID`](auth-sessions.md#resultid).

### `DELETE /api/v5/users/{id}/apikey`

Revoke the current managed user API key.

- Unversioned alias `DELETE /api/users/{id}/apikey` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path id.
- HTTP 200. [`Revoked`](auth-sessions.md#revoked).

### `GET /api/v5/auth/account`

Read account identity and session count.

- Unversioned alias `GET /api/auth/account` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. No request body.
- HTTP 200. [`Account`](auth-accounts.md#account).

### `GET /api/v5/auth/config`

Read login and onboarding options.

- Unversioned alias `GET /api/auth/config` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. No request parameters.
- HTTP 200. [`LoginConfig`](auth-accounts.md#loginconfig).

### `GET /api/v5/auth/contexts`

List visible context access grants.

- Unversioned alias `GET /api/auth/contexts` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. No request body.
- HTTP 200. [`ContextItems`](auth-accounts.md#contextitems).

### `GET /api/v5/auth/contexts/owned`

List contexts owned by the caller.

- Unversioned alias `GET /api/auth/contexts/owned` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. No request parameters.
- HTTP 200. [`OwnedContexts`](auth-sessions.md#ownedcontexts).

### `GET /api/v5/auth/contexts/sessions`

List sessions shared with the caller through contexts.

- Unversioned alias `GET /api/auth/contexts/sessions` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Query context filters.
- HTTP 200. [`ContextSessionItems`](auth-accounts.md#contextsessionitems).

### `GET /api/v5/auth/session`

Read the authenticated identity and directives.

- Unversioned alias `GET /api/auth/session` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. Bearer token or supported user key.
- HTTP 200. [`AuthSession`](auth-accounts.md#authsession).

### `GET /api/v5/users`

List users visible to the caller.

- Unversioned alias `GET /api/users` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. No request parameters.
- HTTP 200. [`Users`](auth-accounts.md#users).

### `PATCH /api/v5/auth/contexts`

Create or update a context access grant.

- Unversioned alias `PATCH /api/auth/contexts` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. JSON context and grant fields. Requires context management permission.
- HTTP 200. [`ContextItem`](auth-accounts.md#contextitem).

### `PATCH /api/v5/users/{id}/role`

Set a user role.

- Unversioned alias `PATCH /api/users/{id}/role` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path id and JSON role.
- HTTP 200. [`UserRole`](auth-accounts.md#userrole).

### `POST /api/v5/auth/contexts`

Create or update a context access grant.

- Unversioned alias `POST /api/auth/contexts` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. JSON context and grant fields. Requires context management permission.
- HTTP 200. [`ContextItem`](auth-accounts.md#contextitem).

### `POST /api/v5/auth/contexts/members`

Add or update a context member.

- Unversioned alias `POST /api/auth/contexts/members` when canonical aliases are enabled.
- Access. Authenticated. Resource-specific ownership and directives still apply.
- Request. JSON context identifier, target user and role.
- HTTP 200. [`ContextItem`](auth-accounts.md#contextitem).

### `POST /api/v5/auth/login`

Exchange login credentials for a JWT.

- Unversioned alias `POST /api/auth/login` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. Form fields email and password. Success sets the HttpOnly jwt cookie.
- HTTP 200. [`LoginResult`](auth-accounts.md#loginresult).

### `POST /api/v5/auth/oauth/exchange`

Exchange an OAuth provider token for a QuePasa JWT.

- Unversioned alias `POST /api/auth/oauth/exchange` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. Use Authorization: Bearer with a token issued by the configured identity provider.
- HTTP 200. [`OAuthExchange`](auth-accounts.md#oauthexchange).

### `POST /api/v5/auth/setup`

Create the initial account through public bootstrap.

- Unversioned alias `POST /api/auth/setup` when canonical aliases are enabled.
- Access. Public. Some routes expose additional fields to an authenticated caller.
- Request. JSON account credentials. Bootstrap policy applies.
- HTTP 200. [`ResultID`](auth-sessions.md#resultid).

### `POST /api/v5/users`

Create a QuePasa user.

- Unversioned alias `POST /api/users` when canonical aliases are enabled.
- Access. System administrator.
- Request. JSON account credentials and role.
- HTTP 200. [`User`](auth-accounts.md#user).

### `POST /api/v5/users/{id}/apikey`

Issue a managed user API key.

- Unversioned alias `POST /api/users/{id}/apikey` when canonical aliases are enabled.
- Access. System administrator.
- Request. Path id. Treat the one-time response as a secret.
- HTTP 200. [`APIKey`](auth-accounts.md#apikey).

## Provider-defined routes

These registered passthrough routes are exempt from fixed QuePasa response schemas.
- `CONNECT /api/v5/auth/oauth/resource/*` (alias `CONNECT /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `DELETE /api/v5/auth/oauth/resource/*` (alias `DELETE /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `GET /api/v5/auth/oauth/resource/*` (alias `GET /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `HEAD /api/v5/auth/oauth/resource/*` (alias `HEAD /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `OPTIONS /api/v5/auth/oauth/resource/*` (alias `OPTIONS /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `PATCH /api/v5/auth/oauth/resource/*` (alias `PATCH /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `POST /api/v5/auth/oauth/resource/*` (alias `POST /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `PUT /api/v5/auth/oauth/resource/*` (alias `PUT /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
- `TRACE /api/v5/auth/oauth/resource/*` (alias `TRACE /api/auth/oauth/resource/*`). The OAuth resource proxy forwards requests to the configured upstream provider. The provider defines the suffix paths, supported methods, response status, content type and schema.
