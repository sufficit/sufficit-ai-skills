# HTTP tools

Base `https://fleet.sufficit.com.br/api/fleet/v1`, personal Fleet token of a human user of your company. Confirm
fields in the live OpenAPI. Agents and system users cannot create, change or test tools.

## Credential

`POST credentials?contextId={contextId}`

```json
{ "id": null, "expectedRevision": null, "name": "IXC API", "integration": "ixc", "kind": "basic",
  "description": "Usuário de API do IXC", "fields": { "username": "<IXC user id>", "password": "<IXC token>" } }
```

Kinds: `basic` (fields `username`, `password`), `token` (field `token`), `fields` (up to 16 named fields). Values are
never returned. To rotate, send the same `id` with the current `expectedRevision` and new `fields`.

## Tool definition

`PUT contexts/{contextId}/http-tools/{toolId}` (new `toolId` Guid, `expectedRevision: null` to create; to edit, send
the `revision` you read).

| Field | Rule |
|---|---|
| `name` | `a-z`, digits, `_`; 3–48 characters; what the agent sees (prefixed `http_` on voice) |
| `description` | what it does and when to use it, up to 1000 characters; the agent decides from this |
| `method` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| `baseUrl` | `https://` host and optional base path; no user, query or fragment |
| `pathTemplate` | appended path; `{{param}}` is URL-encoded |
| `query` | object name → template |
| `headers` | object of non-secret headers; `Authorization`, `Cookie`, `Host` and similar are refused |
| `body` | JSON template (not for GET/DELETE). A string that is exactly `"{{param}}"` becomes the typed value |
| `parameters` | up to 20: `{ name, type: string|number|integer|boolean, description, required, enum?, maxLength? }` |
| `credentialId` + `auth` | `{ kind: none }`, `{ kind: basic, field, passwordField }`, `{ kind: bearer, field }`, `{ kind: header, name, field }`, `{ kind: query, name, field }` — `field` names a credential field |
| `responseFields` | dotted paths kept from a JSON response (arrays are mapped); empty keeps everything |
| `timeoutSeconds` | 1–10 |
| `effect` | `read` or `write` |
| `enabled` | turn off without deleting |

Rules enforced by Fleet:

- Only public HTTPS addresses. Private, local and internal networks and redirects are refused.
- Parameters are data: they cannot change host, method or headers. Unknown or mistyped parameters are refused
  (`400` with the parameter name).
- Responses are cut to the selected fields and to 8 KB. Up to 60 calls per minute per tool.
- Every call is audited (tool, agent, status, duration), without the request or response content.

## Test, grant, publish

- `POST contexts/{contextId}/http-tools/{toolId}/test` `{ "parameters": { … } }` →
  `{ status, success, body, truncated, durationMs }`. `status: 0` means the call did not reach your system (network
  refused or timeout); `body` says why.
- `PUT agents/{agentId}/http-tools` `{ "tools": [ { "toolId": "…", "allowWrite": false } ] }` replaces the agent's
  list. `GET` reads it.
- Voice agents: run `POST agents/{agentId}/voice/publish` after granting, changing or revoking tools.
- `DELETE contexts/{contextId}/http-tools/{toolId}` only after removing it from every agent.

## How a voice call uses a tool

Each granted, enabled tool is published to the voice provider as its own webhook tool `http_<name>`, with your
description and typed parameters. The provider's model decides when to call it; the call itself always goes through
Fleet:

1. The provider posts the chosen parameters to `/api/fleet/agent-voice/{agentId}/tools/http/{toolId}`.
2. Fleet checks the live call and the grant, builds the request from your template, injects the credential and calls
   your API.
3. The projected response (≤ 8 KB) returns to the provider and is used in the conversation.

Consequences:

- Credentials never leave Fleet; the provider only knows the Fleet webhook. Changing the voice provider does not
  require redoing integrations.
- Latency = your API time + a small Fleet hop. The provider waits `timeoutSeconds + 5`. Keep voice tools fast (aim for
  2–3 s), narrow `responseFields`, and measure with `durationMs` from `test`.
- Publishing reuses the same provider tool per grant and updates it when the tool revision changes. Republish
  (`voice/publish`) after granting, changing or revoking.
- `write` tools get "confirme com a pessoa antes de chamar" appended to the description and are refused in calls with
  limited public access.

## Call variables, typed keys and JSON

Fleet fills `sufficit_*` variables from the call metadata forwarded by the PBX, never from the model. All values are
strings (up to 200 characters):

| Variable | Value |
|---|---|
| `sufficit_caller_number` | caller number, `+` and digits only (empty when not trustworthy) |
| `sufficit_conversation_id` | conversation id |
| `sufficit_call_kind` | call kind (e.g. `public`) |

Other PBX headers (origin extension, entry kind/id, owner context, campaign attempt/target) appear with the same
prefix. The agent sees them as conversation variables.

- Use them in any template: `{{sufficit_caller_number}}` in path, query, headers or body. They are reserved: a
  parameter named `sufficit_*` is refused, and the model cannot set them.
- In `test`, simulate them in the same object: `{ "parameters": { "documento": "123", "sufficit_caller_number":
  "+5521999990000" } }`.
- **Call audio never goes through Fleet.** Media flows directly between the PBX and the voice provider. Relaying audio
  through Fleet adds latency and the conversation stops being fluid, so do not design or propose features that route
  call audio via Fleet (including the internal AudioSocket bridge for new flows). Fleet handles configuration, call
  variables and HTTP tools (webhooks), not media.
- Typed keys (DTMF) are handled only between the voice services: the PBX sends RFC 4733 digits to the provider, whose
  DTMF input delivers the sequence to the agent as text. For calls from outside this is still being validated; do not
  promise it to customers until confirmed. Declare parameters that receive keys as `string` to keep leading zeros.
- JSON only: the request body is your JSON template; the reply to the agent is your API's JSON. A non-JSON reply
  becomes `{ "error": "A resposta da API não é JSON válido.", "text": "<first 1000 chars>" }`.

## Example: IXC customer lookup by CPF/CNPJ (read)

```json
{
  "name": "ixc_buscar_cliente",
  "description": "Busca o cliente no IXC pelo CPF ou CNPJ informado pela pessoa. Use antes de falar de contrato ou fatura.",
  "method": "POST",
  "baseUrl": "https://<seu-ixc>/webservice/v1",
  "pathTemplate": "/cliente",
  "headers": { "ixcsoft": "listar" },
  "body": { "qtype": "cliente.cnpj_cpf", "query": "{{documento}}", "oper": "=", "page": "1", "rp": "5" },
  "parameters": [ { "name": "documento", "type": "string", "description": "CPF ou CNPJ, com ou sem pontuação, como a pessoa disse", "maxLength": 18 } ],
  "credentialId": "<id da credencial IXC>",
  "auth": { "kind": "basic", "field": "username", "passwordField": "password" },
  "responseFields": [ "total", "registros.id", "registros.razao", "registros.ativo" ],
  "timeoutSeconds": 8,
  "effect": "read",
  "enabled": true,
  "expectedRevision": null
}
```

For a full IXC integration (contracts, connection status, open invoices, PIX, tickets, trust unblock and the
persona block), use the tested tool pack in the
[IXC skill](../../../ixc/api/references/fleet-tools.md).

IXC searches are `POST` with header `ixcsoft: listar`; other tables follow the same pattern (`/cliente_contrato`,
`/fn_areceber`, `/su_oss_chamado`). Check the format of `query` (punctuation, zeros) with `test` before granting the
tool. A tool that opens a ticket uses `effect: "write"`, no `ixcsoft` header, and is granted with `allowWrite: true`.
