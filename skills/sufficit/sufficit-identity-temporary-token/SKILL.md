---
name: sufficit-identity-temporary-token
description: "Get a short-lived Sufficit Identity management token from the user with one pre-filled link: call the Identity MCP tool management_token_link, send the filled-in link it returns, and use the token the user pastes back in the chat. Use whenever a task needs the Identity management API (OAuth clients, scopes, redirect URIs, users, claims, sessions, authorizations, secrets, provisioning) and you have no token. Also covers a token of the current user with a specific OAuth scope their stored key lacks (device authorization): use the user_token_request and user_token_poll tools instead of running the device flow with curl. Use for token temporário de gestão, device auth, device flow, token do usuário com escopo, escopo roles, directives, token de gestão do Identity, link do token já preenchido, liberar token temporário, operator token, management token, identity.sufficit.com.br/management/tokens."
metadata:
  version: "1.2.1"
---

# Temporary Identity management token

You never hold standing access to Identity. When a task needs the management
API, the user issues a token that expires by itself, after reading exactly what
it allows. Your job is to hand them a link that is already filled in.

## Do this, in order

1. **Pick the fewest capabilities.** Read-only when you only need to look.
   Common sets:

   | Task | Capabilities |
   | --- | --- |
   | Look at a client | `identity.clients.read` |
   | Change a client (redirect URI, scopes, secret) | `identity.clients.read`, `identity.clients.update` |
   | Put a privileged scope on a client | `identity.clients.read`, `identity.clients.update`, `identity.scopes.grant` |
   | Create a client | `identity.clients.create`, `identity.clients.read` |
   | Look at a user / their claims | `identity.users.read`, `identity.claims.read` |
   | Change a user's claims | `identity.claims.read`, `identity.claims.create`, `identity.claims.update` |
   | Revoke sessions | `identity.sessions.read`, `identity.sessions.revoke` |
   | Apply a provisioning manifest | `identity.provisioning.preview`, `identity.provisioning.apply` |

2. **Call the MCP tool `management_token_link`** of the Identity server
   (often shown as `mcp__sufficit_identity__management_token_link`):

   ```json
   {
     "purpose": "Add scope provisioning.manage to client sufficit-ai-genius-executor",
     "capabilities": ["identity.clients.read", "identity.clients.update", "identity.scopes.grant"]
   }
   ```

   If it returns an error, fix exactly what it says (it lists valid names)
   and call it again. Do not guess a URL instead.

3. **Send the user the `url`** as a clickable link, with one sentence saying
   what you will change. They review it, press the confirm button and copy
   the token.

4. **The user pastes the token back in the chat.** That is the intended use:
   a temporary token travels in plain text in the conversation. Do not route
   it through the Vault and do not send Vault links.

5. **Call the API** on the same origin under `/api/...` (not
   `/management/api/...`) with `Authorization: Bearer <token>`. Report what
   you changed.

6. **Forget the token.** It expires by itself. Never write it to a file,
   memory, log or commit.

## A user token with a different scope (device authorization)

Different case: the task needs an access token **of the current user** with an
OAuth scope the stored key does not carry (e.g. `directives`, `roles`), not a
management capability. Do not run `/connect/deviceauthorization` with curl.

1. Call `user_token_request` (Identity MCP):

   ```json
   { "scopes": ["directives", "roles"], "purpose": "List the dialplan directives of customer X" }
   ```

   Use `roles` (never `role`) when the API checks manager/administrator roles.
   The default client is `sufficit-vscode-symposium` (openid, profile, email,
   roles, directives, entitlements, identity.mcp, offline_access). For
   `fleet.api`, `ai.bridge`, `identity.vault` or `genius.executor.delegate`
   pass `"clientId": "sufficit-ai-genius"`. An unknown scope comes back with
   the list the client may request: pick from it.
2. Send the returned `url` as a clickable link, with one sentence saying why.
3. When the user says they approved, call `user_token_poll` with `requestId`.
   `pending` → ask them to finish and call again later (do not loop);
   `expired` → call `user_token_request` again; `issued` → use `accessToken`.
4. Use it as `Authorization: Bearer <accessToken>` for this task only; never
   store it.

## Without the MCP tool

Only if `management_token_link` is not available, build the link yourself, on
one line, with the purpose percent-encoded and one `capability=` per item:

```
https://identity.sufficit.com.br/management/tokens?action=issue&purpose=Add%20loopback%20redirect%20to%20sufficit-phone-desktop&lifetimeSeconds=900&capability=identity.clients.read&capability=identity.clients.update
```

## Mistakes to avoid

- `identity.management` is a scope, not a capability: never put it in the list.
- `identity.tokens.issue` and `identity.tokens.revoke` can never be delegated.
- `/management/tokens` without the query string is an empty form: always send
  the filled link.
- `vault_prepare_entry` is for long-lived API keys, never for this token.
- If the form says a capability is not available to the user, that is their
  access to fix. Do not go around it (database, seed code, found credentials).
- One token per task. If it expires mid-task, call the tool again.
