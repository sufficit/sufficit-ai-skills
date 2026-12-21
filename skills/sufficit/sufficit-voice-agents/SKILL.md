---
name: sufficit-voice-agents
description: "Create, change, publish, test or diagnose Sufficit AI voice agents through Fleet APIs. Use for phone greetings, DTMF keypad timeouts, human transfers, CPF/CNPJ or mobile validation, duplicate HTTP calls, WhatsApp confirmation, persona, SIP numbers, virtual extensions, training, test calls and customer integrations such as IXC. Includes how to check for and apply updates of this skill."
metadata:
  version: "1.9.0"
---

# Sufficit voice agents

A voice agent is one Fleet agent that also talks on the phone. The conversation runs at the AI voice provider inside the
Sufficit account (the provider may change; never name it to the customer), the audio goes straight from the Sufficit PBX to the provider over SIP, and the agent appears in your
PBX as a virtual extension. You manage everything through APIs; there is no screen for it and nobody needs to be
contacted for routine work. Each API owns its part:

| API | Owns |
|---|---|
| Fleet `https://fleet.sufficit.com.br/api/fleet/v1` | agent, persona, voice binding, provider agent and SIP number, training, test calls, proposals |
| Telephony `https://endpoints.sufficit.com.br` | extensions, queues, DIDs, campaigns (Fleet calls it for you when creating the virtual extension) |
| Identity `https://identity.sufficit.com.br` | users, tokens and permissions |

The live OpenAPI is the authority on paths and fields: `https://fleet.sufficit.com.br/swagger/v1/swagger.json`.
Read it before the first call of a session; this skill adds the order, the rules and the meaning.

## Check for updates first

Once per session, before working, compare the installed `metadata.version` above with
`https://raw.githubusercontent.com/sufficit/sufficit-ai-skills/main/skills/sufficit/sufficit-voice-agents/release.json`.
If the remote version is higher, read the remote [CHANGELOG](CHANGELOG.md) entries newer than yours and update before
continuing. Details in [updating this skill](references/updating.md). A failed check is not a blocker: say so once and
continue with the installed version. Never claim to be up to date without a successful comparison.

## Talk to Sufficit (support threads)

After the update check, also read the threads waiting for you and act on them; report problems and improvement
requests the same way. It is a two-way channel with Sufficit, with the same token: [support threads](references/support.md)
(general contract: skill [`sufficit-support`](https://github.com/sufficit/sufficit-ai-skills/tree/main/skills/sufficit/sufficit-support)).

## Access

- Send `Authorization: Bearer <token>`. The token is a personal Fleet token of a user of your company, created at
  `https://fleet.sufficit.com.br/api-tokens` (scope `fleet.api`). Keep it in your secret store, never in prompts,
  URLs, logs or files you share.
- The user needs the AI permission (entitlement) in your company context. Agents and system users cannot manage voice:
  a human user's token is required for every route below.
- Your company must be admitted to voice. Read `GET contexts/voice?contextId={contextId}`: `enabled: true` means you can proceed.
  `contextId` is your company id (the telephony context Guid).
- `401`: token expired or revoked, create a new one. `403`: the user lacks the permission or the resource belongs to
  another company; never retry with another context. `409`: state or revision conflict, read the current state first.

## Change an existing phone agent

Resolve the extension to its Fleet agent GUID in the authorized company. Check the binding with
`GET agents/voice?agentId={agentId}`. Keep settings, training and tool revisions separate.

| Request | What to change | When it takes effect |
|---|---|---|
| Opening line, wait between keys, transfer destination | [Inbound voice settings](references/api.md#inbound-voice-settings) via `GET` then `PUT agents/voice/settings?agentId={agentId}` | New inbound calls, without publishing |
| When to collect digits, read them back, ask for consent or transfer | [Agent instructions](references/prompting.md#keypad-and-confirmation) | Publish training and verify the receipt |
| Block incomplete numbers or repeated requests | [HTTP tool constraints](references/http-tools.md#digit-validation-and-duplicate-requests) using `digitLengths` and `oncePerVoiceConversation` | Fleet checks the saved tool at execution. Publish to refresh the phone agent's schema and instructions. |

For a combined change, verify the settings again after publishing. Test the actual inbound path with authorization.
A settings read-back alone cannot establish what the caller heard or how many requests reached the customer API.

## Build a voice agent, in order

All paths are relative to `https://fleet.sufficit.com.br/api/fleet/v1`. Use the agent ID returned by Fleet. Full payloads:
[API reference](references/api.md).

1. **Agent.** Create a public-only privilege profile and a mission template in your context
   (`PUT catalog/profiles?id={profileId}`, `PUT catalog/templates?id={templateId}`), then `POST Agents` (it starts paused). Reuse an
   existing agent when the user names one.
2. **Persona and instructions.** Follow [writing the training](references/prompting.md): say each rule once,
   start with the goal, no tool or closing rules in the persona (Fleet adds the phone and critical-rule sections),
   never edit the prompt in the voice provider dashboard. Use `PUT agents/persona?id={agentId}` (who the agent is, tone, what it may and may not say) and
   `PUT agents/instructions?id={agentId}`. Read first and send the current `expectedRevision` (`"initial"` on the first
   persona save). This is the training source.
3. **Voice provider agent and SIP number.** Choose and audition a Brazilian Portuguese voice that matches the
   spoken persona. Pass its `voiceId` to `POST agents/voice/provider?agentId={agentId}` with optional `firstMessage`
   and, for outbound agents, `voicemailDetection`. Language (Portuguese, Brazil), timezone (São Paulo) and
   the provider name (the agent Id) are set by Sufficit and kept on every publication. It creates the provider agent
   from the Sufficit-tuned template, its SIP number and its tools, and registers them to your company. It is
   idempotent: after any error or timeout, call it again; it never creates a second agent or number.
4. **Voice binding, disabled.** `PUT agents/voice?agentId={agentId}` with `telephonyContextId` (your company id), `templateId`,
   `providerAgentId` and `phoneNumberId` from step 3, optional `extension` (the agent ID always
   identifies its virtual extension), `allowedExtensions` (your extensions
   treated as trusted staff), `mode: "synchronized"`, `memoryAccess` (`none` or `read`; `write` only when the user
   asks; ignored for voice-only agents, see below), `publicAccess` (see below), `whisperApproval` (`manual` default or `auto`, see "Training by whisper"), `enabled: false`, `expectedRevision: null` on creation.
5. **Virtual extension.** For a dialable number, read `GET agents/voice/setup?agentId={agentId}` after the disabled
   binding exists. Save the suggested number as `extension` using the binding revision. Call
   `POST agents/voice/provision?agentId={agentId}` with `telephonyContextId`, the saved number or null for an ID-only
   extension, and the latest binding `revision` as `expectedRevision`. Verify the resulting endpoint for the agent.
6. **Publish training.** `POST agents/voice/publish?agentId={agentId}`. It turns persona and instructions into an immutable
   version and publishes it to the provider agent with read-back. Repeat after every persona or instruction change;
   verify the returned `state` and `versionId`. Optional `model` pins the conversation model.
7. **Enable.** `PUT agents/voice?agentId={agentId}` again with `enabled: true` and the current `expectedRevision`. Enabling checks
   that the SIP number, the extension and the published training all point to the same agent; a failure names the
   step to redo.
8. **Test.** After the voice operator confirms the saved voice ID, place an authorized internal call with
   `POST agents/voice/calls?agentId={agentId}`, a new `requestId`, the internal `number` and the `purpose`.
   Listen for the expected voice, spoken name and Brazilian Portuguese pronunciation before placing an external call.
   Repeat the check after a voice change. See [voice selection and verification](references/api.md#voice-selection-and-verification).

## Voice-only agents

Voice-only agents store their persona in Fleet and can use phone tools and the HTTP tools you grant.
Fleet task and memory tools require an executor. `publicAccess` still controls public callers' access to HTTP tools.

## Tools for your own systems (HTTP tools)

Agents can call your own APIs (ERP, CRM, billing; for example IXC) through **HTTP tools** you declare. They are
declarations, not code: Fleet builds each request from the parameters the agent fills in, adds your credential, calls
your system and returns only the response fields you chose. Full contract and an IXC example:
[HTTP tools](references/http-tools.md).

1. Store the secret once: `POST Credentials?contextId={contextId}` (write-only, kept in the Sufficit Vault).
2. Declare the tool: `PUT contexts/http/tools/item?contextId={contextId}&toolId={toolId}` with method, HTTPS address, typed parameters,
   credential and `responseFields`.
3. Test with authorized data via `POST contexts/http/tools/test?contextId={contextId}&toolId={toolId}`. This calls the real system.
4. Read the grants before `PUT agents/http/tools?agentId={agentId}`. Send the full list. Write tools need `allowWrite: true`.
5. Publish the training after a tool or grant change. Never expand public access without authorization.

On voice calls, templates can use reserved call variables such as `{{sufficit_caller_number}}`, filled by Fleet;
typed keys reach the agent as text and replies are always JSON ([details](references/http-tools.md#call-variables-typed-keys-and-json)).

## Putting an agent in a queue: overflow by default

A request like "coloque o agente na fila de atendimento" means **overflow** (transbordo) unless the user says
otherwise: point the queue's exit destination to the agent (`sufficit-app-directcall,<agentIdN>,1`) so it takes the
calls the people could not, many at the same time. Before changing anything, explain and confirm: as a **queue
member**, mixed with the people, the agent takes **one call at a time**, like a human attendant; as overflow or as a
DID/IVR destination, there is no such limit. Add it as a member only if the user explicitly chooses that. Queue and
destination changes follow the skill `sufficit-telephony-dialplan`.

## Training by whisper

A supervisor who whispers to the agent from the telephony panel is authenticated by the panel. While the whisper
lasts, training the agent proposes is tagged with that supervisor. `whisperApproval` on the voice binding decides:
`manual` (default) keeps it pending in `voice/proposals` for approval; `auto` approves it at once when the agent has a
single live call. Approved training applies from the next calls. Anyone else on the line cannot train the agent.

## Callers from outside (queues, DIDs, IVR)

The agent is a virtual extension of your PBX (Id, optional number) and shows in the telephony panel, where calls can
be followed, listened to and whispered. Anyone who reaches it through a queue, DID or IVR, or from an extension not in
`allowedExtensions`, is a **public caller**: the number is not authenticated. `publicAccess` on the binding decides
what such a call may trigger:

| Value | Public caller gets |
|---|---|
| `none` | training only, no tool |
| `read` (default) | call context and HTTP tools with `effect: "read"` |
| `full` | also the agent's Fleet task, memory and write HTTP tools granted with `allowWrite` |

Write in the persona how the agent confirms identity (for example CPF) before giving personal or financial data.

## Safety

- **`voice/calls` rings a real phone.** Call only numbers the user asked for, with a stated purpose. Test on an
  internal extension of your company before any outside number. Reuse the same `requestId` to retry: a new one can
  place a second call. If the result is `uncertain`, read the state before trying again.
- Outbound campaigns to lists of people are a separate product (skill `sufficit-campaigns`); do not loop over
  `voice/calls` to build one.
- The agent never denies being an AI when sincerely asked. Do not write persona text that tells it to.
- Never put passwords, tokens, card numbers or personal data in persona or instructions: they are published to the
  phone agent.
- Only change agents of your own company. Never reuse a provider agent id you did not get from step 3.
- HTTP tools: prefer `effect: "read"`; grant write tools only to agents that need them and describe in the tool what
  must be confirmed with the caller. Keep `responseFields` minimal: whatever is returned may be spoken aloud.

## Operating

- **What the agent learned.** `GET agents/voice/proposals?agentId={agentId}` lists suggestions the agent made during calls.
  `POST agents/voice/proposals?agentId={agentId}&proposalId={proposalId}` with `{ "approve": true|false }`. Approved training enters the next
  publication (step 7), never the live agent directly.
- **Pause.** Read the binding and preserve its other fields when sending `PUT agents/voice?agentId={agentId}`
  with `enabled: false` and the current `expectedRevision`. Calls stop reaching it.
- **Greeting.** Use `firstMessage` in [inbound voice settings](references/api.md#inbound-voice-settings).
  `voice/provider` sets the initial voice and greeting at creation. Voice selection, language and timezone are
  outside the settings contract.
- **Diagnose.** Read `GET agents/voice?agentId={agentId}`, `GET agents/voice/provider?agentId={agentId}` and `GET agents/voice/setup?agentId={agentId}`
  before changing anything. Report the exact route and status that failed.

## Customer guides

When the customer asks how to follow calls, send the public wiki pages instead of explaining from memory:
call history, recordings (about 5 minutes after the call, kept one year), transcription, tags, listen and whisper at
https://wiki.sufficit.com.br/Sufficit/Telephony/history.html, and voice agents at
https://wiki.sufficit.com.br/Sufficit/Fleet/#agentes-de-voz. Never name the voice provider to the customer.

## Support

Open a support thread ([support threads](references/support.md)) for what the API cannot do: a new voice library,
admitting the company to voice, a failure that persists after reading the state and retrying an idempotent call once,
or an improvement you need. Sufficit answers in the same thread.
