---
name: sufficit-identity-temporary-token
description: "Get a short-lived Sufficit Identity management token from the user with one pre-filled link: call the Identity MCP tool management_token_link, send the two links it returns in order (token form, then personal Vault entry), and read the token back with vault_resolve. Use whenever a task needs the Identity management API (OAuth clients, scopes, redirect URIs, users, claims, sessions, authorizations, secrets, provisioning) and you have no token. Use for token temporário de gestão, token de gestão do Identity, link do token já preenchido, liberar token temporário, operator token, management token, identity.sufficit.com.br/management/tokens."
metadata:
  version: "1.0.0"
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

3. **Send the user both links, in this order**, in one short message:
   - `url` → "open, review and press the confirm button, then copy the token";
   - `vault.url` → "paste the token there and save".

   Say in one sentence what you will change. Never ask them to paste the token
   in chat.

4. **When they say it is done**, call
   `vault_resolve(name = vault.secretName, confirmPlaintext = true)`.
   If it is missing, check with `vault_get_info` and tell them which step is
   left; do not send other links.

5. **Call the API** on the same origin under `/api/...` (not
   `/management/api/...`) with `Authorization: Bearer <token>`. Report what
   you changed.

6. **Forget the token.** It expires by itself. Never write it to a file,
   memory, log or commit.

## Without the MCP tool

Only if `management_token_link` is not available, build the link yourself, on
one line, with the purpose percent-encoded and one `capability=` per item:

```
https://identity.sufficit.com.br/management/tokens?action=issue&purpose=Add%20loopback%20redirect%20to%20sufficit-phone-desktop&lifetimeSeconds=900&capability=identity.clients.read&capability=identity.clients.update
```

The Vault link for the delivery is
`https://identity.sufficit.com.br/vault/new?name=identity/management/temporary-token`;
read it back as `personal/identity/management/temporary-token`.

## Mistakes to avoid

- `identity.management` is a scope, not a capability: never put it in the list.
- `identity.tokens.issue` and `identity.tokens.revoke` can never be delegated.
- `/management/tokens` without the query string is an empty form: always send
  the filled link.
- A link from `vault_prepare_entry` alone is only the Vault box, not the token
  form. Send the token form first.
- If the form says a capability is not available to the user, that is their
  access to fix. Do not go around it (database, seed code, found credentials).
- One token per task. If it expires mid-task, call the tool again.
