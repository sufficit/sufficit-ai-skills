# Voice agent API reference

Base `https://fleet.sufficit.com.br/api/fleet/v1`, header `Authorization: Bearer <personal Fleet token>`,
`Content-Type: application/json`. Confirm fields in `https://fleet.sufficit.com.br/swagger/v1/swagger.json`; the
deployed schema wins over this page. Errors are RFC 7807 problem details with `title` and `correlationId`; quote both
when reporting a failure.

## Company admission (read only)

`GET contexts/voice?contextId={contextId}`

```json
{ "contextId": "…", "telephonyContextId": "…", "name": "…", "enabled": true,
  "supportEmail": "…", "revision": "…", "providerAgentIds": ["agent_…"] }
```

Admission and the support contact are set by Sufficit; the write route answers 403 to customers.

## Agent

| Step | Route | Body |
|---|---|---|
| Profile | `PUT catalog/profiles?id={profileId}` | `{ contextId, expectedRevision: null, reason, configuration: { id, contextId, name, … } }` — no tools, code, volumes or credential grants (those need Sufficit) |
| Template | `PUT catalog/templates?id={templateId}` | `{ contextId, expectedRevision: null, reason, configuration: { id, contextId, name, profileId, brief } }` |
| Create | `POST Agents` | `{ contextId, profileId, name, runtimeMode, reason }` — `name` is a slug: `^[a-z0-9][a-z0-9-]{1,79}$` (e.g. `atendimento-voz`); the spoken name goes in the persona |
| Read | `GET agents/item?id={agentId}`, `GET Agents?contextId={contextId}` | |
| Persona | `GET` then `PUT agents/persona?id={agentId}` | `{ profile, expectedRevision }` — a new voice agent has no executor: the persona is kept by Fleet (`source: "fleet"`), the first `GET` returns `profile: ""` and `revision: "initial"`; send that revision on the first `PUT` |
| Instructions | `GET` then `PUT agents/instructions?id={agentId}` | `{ instructions, tools, expectedRevision }` — preserve the current `tools` value, including the distinction between `null` and `[]` |

Catalog responses return `{ revision, configuration }`; keep `revision` for the next edit.

## Voice

| Step | Route | Body / result |
|---|---|---|
| Create provider | `POST agents/voice/provider?agentId={agentId}` | `{ voiceId, firstMessage?, voicemailDetection? }` (language pt-br and timezone America/Sao_Paulo are fixed) → `{ providerAgentId, phoneNumberId, sipUri, toolIds, created }` |
| Read provider | `GET agents/voice/provider?agentId={agentId}` | same shape, or empty when not created |
| Setup | `GET agents/voice/setup?agentId={agentId}` | Read after saving the disabled binding to obtain `{ telephonyContextId, customerName, number, providerAgentId, phoneNumberId, ready }`. |
| Binding | `GET` / `PUT agents/voice?agentId={agentId}` | see below |
| Inbound settings | `GET` / `PUT agents/voice/settings?agentId={agentId}` | [Greeting, DTMF and transfer](#inbound-voice-settings) with a separate revision |
| Virtual extension | `POST agents/voice/provision?agentId={agentId}` | `{ telephonyContextId, number, expectedRevision }` → `{ id, contextId, number, title, virtual, canRegister }` |
| Publish training | `POST agents/voice/publish?agentId={agentId}` | `{ model? }` → `{ versionId, state, message }` |
| Test call | `POST agents/voice/calls?agentId={agentId}` | `{ requestId, number, purpose }` → `{ id, state }`; `state`: `accepted`, `rejected`, `uncertain` |
| Proposals | `GET agents/voice/proposals?agentId={agentId}` | newest first, `state`: `pending`, `approved`, `rejected` |
| Decide | `POST agents/voice/proposals?agentId={agentId}&proposalId={proposalId}` | `{ approve }` |

Binding body (`PUT agents/voice?agentId={agentId}`):

```json
{
  "telephonyContextId": "<your company id>",
  "templateId": "<template id>",
  "historyGroupId": null,
  "providerAgentId": "agent_…",
  "phoneNumberId": "phnum_…",
  "extension": "6050",
  "allowedExtensions": ["6001", "6002"],
  "enabled": false,
  "expectedRevision": null,
  "mode": "synchronized",
  "memoryAccess": "none"
}
```

- The response carries `revision`; every later `PUT` and `provision` must send it.
- `telephonyContextId` must be your own company and `providerAgentId` must come from `voice/provider`; anything else
  answers 403.
- `extension`: 3–10 digits, free in your PBX (use `voice/setup`). `allowedExtensions`: up to 100, the extensions
  allowed to call the agent.
- `enabled: true` is refused (409) until the training of that same provider agent is published and the virtual
  extension exists. The message says which part is missing.
- Changing the binding while a call is running answers 409; retry after the call.
- `voice/calls` `number`: an internal extension (`6xxx`) or 10–15 digits with area code. A previous `uncertain` call in
  the last 20 minutes blocks a new one: read the state first.

## Voice selection and verification

Choose the voice from the provider catalog and audition an introduction with
the persona's spoken name in Brazilian Portuguese. Treat `voiceId` as required
for the provisioning workflow. The API accepts omission and then inherits the
template's voice. The create operation applies it only on initial creation.
For an existing profile, a voice operator must use the authorized provider
settings to update the voice for the registered agent and read back the saved
TTS voice ID and language.

Keep the intended voice ID and the listening result in the test record. Before
the first external call or after a voice change, verify the voice, spoken name
and pronunciation on an authorized internal call. A synthesis preview helps
choose the voice. The internal call checks the configured telephone path.

## Inbound voice settings

Use an authorized human operator's Fleet token (`fleet.api`) for the admitted company. The agent needs a voice
binding, a registered provider agent and its assigned SIP number. Use the Fleet GUID for `agentId`. A dialable
extension, provider ID or provider credential cannot identify the agent here.

1. Read `GET agents/voice/settings?agentId={agentId}`. Inspect `revision`, `firstMessage`, `dtmfInputTimeout`,
   `transferNumber` and `transferEditable`. Keep the binding revision for binding edits only.
2. Send `PUT agents/voice/settings?agentId={agentId}` with this settings revision as `expectedRevision`
   and at least one change. Omit unchanged fields. Null greeting, timeout or number values preserve the current
   values. Exclude read-only fields such as `transferEditable`.
3. Compare the returned values with the request and keep the returned revision. A no-op can keep the same
   revision. Changes apply to new inbound calls immediately. Publishing training preserves them. Outbound scripts
   can override the opening.

Example for a greeting and a seven-second pause between keys, leaving the transfer unchanged

```json
{
  "expectedRevision": "<revision from settings GET>",
  "firstMessage": "Olá! Aqui é a assistente virtual. Como posso ajudar?",
  "dtmfInputTimeout": 7
}
```

- `firstMessage` accepts 1–500 characters of nonblank text without control characters. Put the exact spoken
  opening here. Re-running `voice/provider` on an existing agent does not update it.
- `dtmfInputTimeout` accepts 0.5–10 seconds of inactivity after the last key. Each digit restarts the wait.
  `#` ends input immediately. No fixed digit count triggers this timer. Enforce valid lengths separately
  [in the tool](http-tools.md#digit-validation-and-duplicate-requests).
- Only edit a destination when `transferEditable` is true. With a custom or multiple route, this flag is false
  and `transferNumber` can be null. Preserve the routing and change only the greeting or timeout.

To set or replace a transfer, substitute an active inbound DID of the agent's own company for the illustrative
number below. Include the country code and 10–15 ASCII digits in total, with an optional leading `+` and no
leading zero, spaces or punctuation. Fleet verifies the line with Telephony and builds the SIP REFER destination.
It rejects a direct route back to the agent. Check IVR branches and queue exits for indirect loops too.

```json
{
  "expectedRevision": "<fresh revision from settings GET>",
  "transferNumber": "+551130000001"
}
```

Replacing the number preserves the transfer condition. Teach the agent **when** to invoke `transfer_to_number`
in its [instructions](prompting.md#keypad-and-confirmation). To remove the destination, omit `transferNumber` and send

```json
{
  "expectedRevision": "<fresh revision from settings GET>",
  "clearTransfer": true
}
```

A `400` indicates invalid input. For `409` or a lost response, read settings again before taking action.
Check for a stale revision, an unconfirmed line, custom routing or an unconfirmed provider update. If the desired
values already match, avoid another write. Otherwise resolve the cause and preserve any concurrent changes.

## Idempotency summary

| Route | Safe to repeat |
|---|---|
| `voice/provider` | yes, always |
| `PUT agents/voice/settings?agentId={agentId}` | read settings again before retrying, then use their current revision |
| `voice/provision` | yes, with the same revision |
| `voice/publish` | yes; republishing the same text keeps the same version |
| `voice/calls` | only with the same `requestId`; a new id is a new call |
| `PUT voice`, persona, instructions | with the current `expectedRevision` |
