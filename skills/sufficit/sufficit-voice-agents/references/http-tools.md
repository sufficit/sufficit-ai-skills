# HTTP tools

Base `https://fleet.sufficit.com.br/api/fleet/v1`, personal Fleet token of a human user of your company. Confirm
fields in the live OpenAPI. Agents and system users cannot create, change or test tools.

## Credential

`POST Credentials?contextId={contextId}`

```json
{ "id": null, "expectedRevision": null, "name": "IXC API", "integration": "ixc", "kind": "basic",
  "description": "Usuário de API do IXC", "fields": { "username": "<IXC user id>", "password": "<IXC token>" } }
```

Kinds: `basic` (fields `username`, `password`), `token` (field `token`), `fields` (up to 16 named fields). Values are
never returned. To rotate, send the same `id` with the current `expectedRevision` and new `fields`.

## Tool definition

List `GET contexts/http/tools?contextId={contextId}` and identify the intended tool by ID. To edit, read
`GET contexts/http/tools/item?contextId={contextId}&toolId={toolId}`, then `PUT` the full writable definition
to that URL. Copy its `revision` to `expectedRevision`. Preserve unrelated parameters, templates, credential
references, response fields and flags. Check other agents sharing the tool before changing it. For creation use
a new tool GUID and `expectedRevision: null`.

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
| `parameters` | up to 20 entries with `name`, `type` (string, number, integer or boolean), `description`, `required` and optional `enum`, `maxLength`, `digitLengths` |
| `credentialId` + `auth` | `{ kind: none }`, `{ kind: basic, field, passwordField }`, `{ kind: bearer, field }`, `{ kind: header, name, field }`, `{ kind: query, name, field }` — `field` names a credential field |
| `responseFields` | dotted paths kept from a JSON response (arrays are mapped); empty keeps everything |
| `timeoutSeconds` | 1–10 |
| `effect` | `read` or `write` |
| `oncePerVoiceConversation` | top-level boolean, defaults to false on creation. Omission preserves the saved value. |
| `enabled` | turn off without deleting |

Rules enforced by Fleet:

- Only public HTTPS addresses. Private, local and internal networks and redirects are refused.
- Parameters are data: they cannot change host, method or headers. Unknown or mistyped parameters are refused
  (`400` with the parameter name).
- Responses are cut to the selected fields and to 8 KB. Up to 60 calls per minute per tool.
- Every call is audited (tool, agent, status, duration), without the request or response content.

## Digit validation and duplicate requests

Merge these examples into existing definitions. Each is a fragment. Keep other required fields and use the
parameter names expected by the destination. On voice, Fleet prefixes tool names with `http_`.

For a regional outage lookup that accepts either CPF or CNPJ as digits, keep leading zeros by using a string.

```json
{
  "name": "parada_regiao",
  "effect": "read",
  "parameters": [
    {
      "name": "cpf", "type": "string", "required": true,
      "description": "CPF com 11 ou CNPJ com 14 dígitos, sem pontuação.",
      "maxLength": 14, "digitLengths": [11, 14]
    }
  ]
}
```

`required: true` rejects missing and null values. `digitLengths` accepts 1–20 positive lengths bounded by
`maxLength` (default 500), only on string parameters. Fleet requires ASCII digits and an allowed length before
dispatch. This checks format only. It cannot verify a checksum, distinguish a partial CNPJ from a complete CPF,
or establish who typed the digits. For an ERP requiring punctuation, see the [IXC example](#example-ixc-customer-lookup-by-cpfcnpj-read).

For a WhatsApp contact request, require the mobile and a confirmation value. Keep the confirmation out of the
outgoing body when the destination expects only the number. Use the [read-back instructions](prompting.md#keypad-and-confirmation).

```json
{
  "name": "abrir_contato_whatsapp",
  "effect": "write",
  "oncePerVoiceConversation": true,
  "parameters": [
    {
      "name": "celular_alternativo", "type": "string", "required": true,
      "description": "Celular digitado e confirmado, com DDD, sem código do país.",
      "maxLength": 11, "digitLengths": [11]
    },
    {
      "name": "confirmacao", "type": "string", "required": true,
      "description": "Informe confirmado apenas após ler o número e receber confirmação explícita.",
      "enum": ["confirmado"]
    }
  ],
  "body": { "celular_alternativo": "{{celular_alternativo}}" }
}
```

The model reports confirmation. Fleet validates the declared value and cannot verify spoken consent.
If the tool is limited to one dispatch, Fleet reserves it for that voice conversation after validation and
before contacting the destination. Invalid arguments leave the attempt available. A failed or uncertain
delivery stays reserved, even after restart. A repeat returns a tool result with `status: 409` and
`body.alreadyRequested: true` without a second HTTP request. Check the earlier outcome. Never resend or
claim success based on the duplicate result. Chat and manual tests fall outside this voice limit.

## Test, grant, publish

- `POST contexts/http/tools/test?contextId={contextId}&toolId={toolId}` with `{ "parameters": { … } }`
  can really send a message or create a ticket. Use an authorized test destination. Inspect `status`, `success`,
  `body`, `truncated` and `durationMs`. A timeout (`status: 0`) can leave the outcome unknown.
- Read `GET agents/http/tools?agentId={agentId}` first. `PUT` to that URL replaces the whole list
  (`{ "tools": [ { "toolId": "…", "allowWrite": false } ] }`). Preserve other grants. A write needs
  `allowWrite: true` and, for public callers, binding `publicAccess: "full"`. Never widen access automatically.
- After granting, changing or revoking tools, publish via `POST agents/voice/publish?agentId={agentId}`.
  Verify the receipt and the grants. A manual test cannot exercise the voice conversation limit.
- `DELETE contexts/http/tools/item?contextId={contextId}&toolId={toolId}` only after removing it from every agent.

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
- In `test`, simulate them in the same object: `{ "parameters": { "cpf": "00000000000", "sufficit_caller_number":
  "+5521999990000" } }`.
- **Call audio never goes through Fleet.** Media flows directly between the PBX and the voice provider. Relaying audio
  through Fleet adds latency and the conversation stops being fluid, so do not design or propose features that route
  call audio via Fleet (including the internal AudioSocket bridge for new flows). Fleet handles configuration, call
  variables and HTTP tools (webhooks), not media.
- The PBX sends RFC 4733 digits to the provider. The agent receives a text sequence after the
  [configured pause or hash key](api.md#inbound-voice-settings). Verify DTMF on the intended inbound path.
  Keep leading zeros and exclude the terminating `#` from arguments.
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
  "parameters": [ { "name": "documento", "type": "string", "required": true, "description": "CPF ou CNPJ completo, com a pontuação exigida pelo IXC.", "maxLength": 18 } ],
  "credentialId": "<id da credencial IXC>",
  "auth": { "kind": "basic", "field": "username", "passwordField": "password" },
  "responseFields": [ "type", "message", "total", "registros.id", "registros.razao", "registros.ativo" ],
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
