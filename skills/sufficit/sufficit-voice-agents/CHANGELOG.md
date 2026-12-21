# Changelog

Newest first. **required** marks updates to apply before the next voice operation.

## 1.9.0 — 2026-12-20

- **required** Choose and verify an explicit voice for the spoken persona. Confirm the saved voice ID and listen to an internal test before external calling.
- Create the disabled voice binding before asking for an extension number.

## 1.8.0 — 2026-12-15

- Manage an existing agent's greeting, DTMF timeout and transfer line through [Fleet settings](references/api.md#inbound-voice-settings).
- Validate keypad input and limit a voice tool to one dispatch per conversation with [HTTP tool constraints](references/http-tools.md#digit-validation-and-duplicate-requests).
- Add [read-back, confirmation and transfer checks](references/prompting.md#keypad-and-confirmation) and align the management routes with Fleet OpenAPI.

## 1.7.6 — 2026-12-08

- HTTP tools: call variables `sufficit_*` (caller number, conversation id, call kind and other PBX data) usable as
  reserved placeholders, typed keys (DTMF) delivered to the agent as text, and JSON-only replies; see
  [references/http-tools.md](references/http-tools.md#call-variables-typed-keys-and-json).
- **required** Call audio never goes through Fleet (latency, non-fluid conversation): media and typed keys (DTMF) stay
  between the PBX and the voice provider; Fleet only handles configuration, call variables and HTTP tool webhooks.

## 1.7.5 — 2026-12-07

- HTTP tools: documented how a voice call uses a tool (one provider webhook per grant, executed by Fleet with the
  credential, latency and limits) in [references/http-tools.md](references/http-tools.md#how-a-voice-call-uses-a-tool).

## 1.7.4 — 2026-12-07

- Provider-neutral wording: the voice provider is not named in this skill. It may change, and customers must not
  depend on it. Do not name it to customers; say "provedor de voz com IA".
- Customer guides moved to the public wiki: call history, recordings (available about 5 minutes after the call,
  kept one year), transcription, tags, listen and whisper
  (https://wiki.sufficit.com.br/Sufficit/Telephony/history.html) and voice agents
  (https://wiki.sufficit.com.br/Sufficit/Fleet/#agentes-de-voz).

## 1.7.3 — 2026-11-14

- HTTP tools: IXC tool pack link follows the `ixc-api` move to `skills/ixc/api`.

## 1.7.2 — 2026-11-14

- HTTP tools: point IXC integrations to the `ixc-api` skill's Fleet tool pack.

## 1.7.1 — 2026-11-14

- Support threads: report issues and improvements and read Sufficit's requests through skill `sufficit-support`.

## 1.7.0 — 2026-11-14

- **required**: two-way support threads at `endpoints.sufficit.com.br/Support/Threads`, same Fleet token. Check
  threads waiting for you each session; report issues and improvements there instead of e-mail.

## 1.6.0 — 2026-11-13

- Voice-only agents (no executor): persona kept by Fleet (`source: "fleet"`, first revision `"initial"`); no task or
  memory tools on the phone. Previously the persona of such agents could not be saved.

## 1.5.0 — 2026-11-13

- Training by panel whisper: per-agent `whisperApproval` (`manual` default, `auto`).

## 1.4.0 — 2026-11-13

- New `references/prompting.md`: how to write persona and instructions for the phone (structure, each rule once,
  goal first, trust on calls, tools that match the prompt, provider standards, skeleton). Never edit the prompt in
  the voice provider dashboard; fix it in Fleet and publish.

## 1.3.1 — 2026-11-13

- `voice/provider` no longer takes `language`: every agent speaks Portuguese (Brazil) with the São Paulo timezone, and
  its provider name is the agent Id.

## 1.3.0 — 2026-11-13

- A request to put an agent in a queue means overflow (queue exit destination) by default; confirm with the user and
  explain that a queue member takes one call at a time.

## 1.2.0 — 2026-11-13

- The extension number is optional; the agent Id always identifies its virtual extension.
- New `publicAccess` on the voice binding (`none`, `read` default, `full`) for callers from queues, DIDs and IVR.

## 1.1.0 — 2026-11-12

- New: HTTP tools so agents can call your own systems (ERP, CRM; IXC example) through
  `contexts/{contextId}/http-tools` and `agents/{agentId}/http-tools`. See `references/http-tools.md`.
- Voice agents receive tool changes on `voice/publish`.

## 1.0.0 — 2026-11-12

- First release: build, publish, test and operate voice agents through the Fleet API (`voice/provider`,
  `voice/setup`, `voice`, `voice/provision`, `voice/publish`, `voice/calls`, `voice/proposals`).
- Update check against `release.json` and folder replacement procedure.
