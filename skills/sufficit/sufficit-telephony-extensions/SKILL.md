---
name: sufficit-telephony-extensions
description: "Manage Sufficit Telephony extensions (ramais) and their preferences through the live corporate API: list and inspect the extensions of a company, create a new extension with SIP credentials, change per-extension preferences such as call recording, and verify each change. Diagnose silent or one-way audio with the *43 echo test and NAT checks. Use when a request mentions ramais, provisioning de ramal, SIP extension credentials, preferencias do ramal, ligar/desligar gravacao, presenca do ramal, nao perturbe (DND), fila nao toca or ONT Nokia/Alcatel que faz mas nao recebe chamadas. Not for raw Asterisk PJSIP peer files."
metadata:
  version: "0.15.0"
---

# Sufficit Telephony: extensions and preferences

Operate the real telephony system as the authenticated user, within the roles the
API already enforces. Use the current domain contracts and deployed behavior to confirm paths, parameters
and formats; this skill adds the flow and the business semantics of extension
(ramal) management. Routes change between releases: never assume a method, path
or parameter from memory.


## Which carrier carried the call? (por qual operadora saiu?)

- For a diagnostic call originated by the agent, reopen `voice.status` with the
  original request ID. Read `telephony.execution.destinationChannelPrefixes`
  for attempted SIP/PJSIP peers and `answeredDestinationChannelPrefixes` for
  the legs marked ANSWERED. Acceptance and signaling do not establish audio.
- For a call made by a customer's extension, obtain the verified customer
  context, extension and time window. Find matching calls with
  `POST /Telephony/Call/Search`. Take the returned call `key` as the exact
  `linkedid` for `GET /Telephony/Call/Records?contextid={contextId}&linkedid={key}`.
  Inspect `dstchannel`, `start`, disposition and billing seconds per leg,
  including fallback legs. A summary showing only the source extension is a
  reason to read the detailed records through the authenticated API helper.
- Map SIP/PJSIP peer prefixes using trusted trunk inventory. Use the time of
  the peer leg and name the time zone. The destination number and
  `trunk_service` alone cannot identify the carrier. Separate attempted peers
  from the leg that answered. Treat blank results as missing evidence for the
  stated filter and report actual HTTP errors with the path and status.
- For a carrier case, return the verified observations privately to the
  requesting coordinator (for example Marina), with case reference and
  intervals, outbound peer, BINA when confirmed, and the observed symptom.
  Treat CDR `lastdata` as the PBX dial string. Attribute the INVITE fields,
  SIP Call-ID, direction of CANCEL, cause codes or the source of an audible
  announcement only with correlated signaling evidence or carrier confirmation.
  Continue diagnosis by reading existing evidence unless another call is authorized.

## Who changed a resource? (quem fez a alteração?)

For an authorized audit request, consult the audit trail even when the current
resource omits the actor or time. With the agent's authenticated API helper, use
GET /Logging/Events with contextId, reference, timestamp.start and timestamp.end
(UTC ISO 8601), and a small positive limit. For DID assignment and queue routing,
use the customer context GUID and the complete DID digits as reference. This
production route can be absent from Swagger. A schema search alone does not
establish that audit access is unavailable.

Read each matching event's message, timestamp and userId. Verify the principal's
identity using trusted account metadata. Report each operation and time in the
requester's time zone. A service account identifies the credential used; attribute
the human, initiating agent or interface only when independent evidence establishes
it. An empty result is inconclusive; verify the reference format, context used by
the writer and time zone. A denied query should be reported with its method,
path and status. Avoid exposing unrelated records or raw event payloads.

## Customer-bound writes

For every creation, password/preferences change, provisioning, link, disable or
delete, follow the [customer-write guard](../sufficit-api/references/customer-write-context.md).
Require the validated context GUID and resource/preview ownership. A bare endpoint
ID or numeric prefix is insufficient; typed tools may bind context server-side.

## Scope and boundaries

- An **extension (ramal)** belongs to exactly one **company**. Every read and
  write is scoped to a company: confirm the target company before any write and
  never widen an operation to another company because a query returned empty.
- This skill covers creation, listing, inspection, update, enable/disable of
  extensions, per-extension preferences (recording and whatever else the API
  exposes) and the SIP credentials an endpoint needs to register.
- Call routing — attendance flows, applications, destinations, queues, voicemail
  as a destination — is covered by
  [sufficit-telephony-dialplan](../sufficit-telephony-dialplan/SKILL.md).
  Attendant-style reads (recordings, listing voicemail boxes) start at
  [sufficit-api](../sufficit-api/SKILL.md).
- Helpdesk agents (Hermes/Chatwoot users, agent API tokens, agent-to-extension
  links) are administered with
  [sufficit-hermes-agents](../sufficit-hermes-agents/SKILL.md).
- Editing literal Asterisk `extensions.conf` or PJSIP peer files inside a
  repository is a different task (`asterisk-dialplan` skill); do not run dialplan
  recipes against the managed telephony API and do not treat this skill as peer
  configuration.

## Default new extensions

SIP and PJSIP are the same extension, not a choice: the PJSIP endpoint exists for
every extension and the API always creates both. Do not send or ask for a
`technology` (the API ignores it) and do not ask whether to record: use
`recording=true`. The legacy `tech_sip`/`tech_pjsip` fields in API reads are not
protocol switches; see [references/provisioning.md](references/provisioning.md#legacy-technology-fields).
Never turn off an existing endpoint or reset its password to apply new defaults.
FreePBX is retired: there is no `fwconsole reload`, no required chan_sip peer and
no custom context to mirror. A new extension's title is just its short number
(`6001`, unique inside the customer); verify the PJSIP endpoint before handover as in
[after creation](references/provisioning.md#after-creation).

## Registering a device

The standard PJSIP profile uses the ENDPOINT `id` without hyphens for user/account/auth/AOR, not the
extension title, number or customer GUID. New-device profile: `voip.sufficit.com.br:26498`,
TCP (UDP only when the model requires it) and the existing endpoint password. For an explicit password request, follow
[Credentials and secrets](#credentials-and-secrets).
A device that cannot hold the 32-character GUID (Cisco SEP and others) uses the extension's short login alias
(10 digits, `0010000000`–`0099999999`) once enabled (see the device provisioning reference). Port 26499 and the
ten-digit legacy title (`000…`) are legacy chan_sip, only for old devices not yet reprovisioned: never hand them
out for a new setup. GUID AORs are expected; a numeric-user 404 does not
prove broken generation. Masked helper fields cannot establish a password mismatch.
Check [current registration on both protocols](references/registration.md#is-the-extension-active-now)
before reporting a device offline, diagnosing a registration failure or proposing
a credential reset.
When the registering device is the customer's own ONT/ATA and its SIP line must
be read or corrected remotely (direct IP or customer VPN), follow
[customer-equipment-access](../customer-equipment-access/SKILL.md); that device
work is first-level support, the PBX confirmation stays with N2.

## NAT and video

For silent or one-way calls, compare the affected call with the
[`*43` echo test](references/nat-and-video.md#echo-test-for-silent-or-one-way-calls)
before recommending a network change.
One-way audio or video, the CGNAT switch and video codecs (SIP devices and the Chrome
softphone) are explained in [nat-and-video.md](references/nat-and-video.md).
An extension on a Nokia or Alcatel-Lucent ONT that places calls but never receives
them needs qualify, the original contact host and a fresh registration; follow
[ONT Nokia / Alcatel-Lucent](references/nat-and-video.md#ont-nokia--alcatel-lucent-places-calls-but-does-not-receive).
Silent or one-way audio only on calls forwarded between voice servers, and the per-extension
channel variables (managers only: `pjsip.node_relay_media`, generic `pjsip.var.NAME`) are in
[channel-variables.md](references/channel-variables.md).

## Presence and Do not disturb

Extension presence (available, away/busy, extended away, Do not disturb, unavailable)
is read and changed by extension GUID through the presence API. Queues skip `dnd` and
`unavailable`. To diagnose "the queue does not ring", tell the confirmed **DND** from
the likely **DND?** (the app's own Do not disturb). See [presence.md](references/presence.md).

## Customer default password

A customer usually keeps **one password for all its extensions**, so installing
phones is easier. The API stores that preferred password per customer and uses
it whenever an extension is created without a password. It is a facilitator,
not an imposition:

- Before creating extensions for a customer, make sure the default exists with
  POST `/Telephony/EndPoint/DefaultPassword/Ensure?contextId=<GUID>`. It generates
  one only when there is none, never replaces an existing one and does not return
  the value. Then create the extensions without a `password`.
- The requester may always ask for a different password on one extension, a
  generated one, or no shared password at all. Follow that request; do not
  argue for the default and do not rewrite it to match.
- Never change existing extensions to "align" them with the default, and never
  replace or remove a customer's default unless the requester asks for exactly that.
- You do not need to read the value to do onboarding. Read it (GET
  `/Telephony/EndPoint/DefaultPassword?contextId=<GUID>`) only for an explicit
  request for that customer-wide password. Check authorization as described in
  [Credentials and secrets](#credentials-and-secrets).

## Customer onboarding

For initial setup (extensions, a waiting queue and the incoming DID), read
[references/customer-onboarding.md](references/customer-onboarding.md). Keep one
customer-scoped checklist across the whole workflow; creating extensions alone
does not complete onboarding. Extension creation no longer depends on a FreePBX
preparation or mapping of the customer; a registered customer can get extensions before contracting services.

## Tools and discovery

Inside Genius, discover each operation with `sufficit_api_search` and run it with
`fetch`; search in English when a Portuguese query finds nothing
(`extension`, `telephony`, `endpoint`, `preference`). Outside Genius, follow the
discovery workflow of the `sufficit-api` skill. A provisioned authenticated domain helper (such as Fleet's
`dotnet /data/support/api-client/api-helper.dll endpoints METHOD /path [json-file]`)
is a supported API transport when discovery tools are unavailable. Never bypass
a refused API with database writes, FreePBX CLI or generated-file edits, and never ask the user for a token, API key or
second login for the same connected API. For a separate provisioning management session, use the dedicated operator flow linked below.

## Operation flow

1. Resolve the target company explicitly (for example via `companies current`)
   and confirm it matches the request. When the scenario names a **PBX central**
   (host:port) instead of the company, first resolve which company owns that
   central — see the pre-flight of
   [references/provisioning.md](references/provisioning.md) — and never assume
   the mapping. Keep the company selected across the follow-up questions of the
   same task.
2. Read before writing: list the company's extensions and inspect the target
   one. An extension number is an identifier, not a quantity; keep it exact.
3. Inspect existing extensions when available, but an empty customer is a normal
   onboarding case. Confirm the title through Creation/Preview and let
   the server assign credentials: the customer's default password when one is set
   (see "Customer default password"), otherwise a generated one. Do not demand existing extensions or invent
   a customer prefix. There is no protocol choice (SIP and PJSIP are the same
   extension) and recording=true is the approved default; do not ask the
   requester about either for normal onboarding.
4. Provisioning a new extension follows
   [references/provisioning.md](references/provisioning.md): one call per logical
   effect, verification by independent reading, safe delivery of credentials.
5. Changing per-extension settings follows
   [references/preferences.md](references/preferences.md).
   For physical device setup, remote commands or firmware, use [sufficit-provisioning](../sufficit-provisioning/SKILL.md).
6. Disabling or removing an extension changes live call handling: confirm the
   exact target (company + extension number), check what references it (queue
   membership, flows, voicemail notification) and report what was and was not
   verified.

## Credentials and secrets

- For an explicit request for an existing SIP password, verify the requester,
  customer, endpoint and intended recipients from trusted account and conversation
  data. Confirm permission for the specific secret. A customer default password
  can affect many devices and requires separate customer-wide authority.
- For authorized users of the owning company or authorized Sufficit staff,
  retrieve only the requested password through the authenticated API. Reply
  with the value in the same conversation when that audience is verified.
  In a group, verify that every recipient is authorized. If the audience is
  unknown or mixed, withhold the value and use an approved delivery channel.
  Never forward it to another customer or an unrelated address.
- Respect API denials and masked values. Never ask someone to paste a password
  into a group. Do not copy secrets into logs, files, memories, audits or
  summaries. Keep API tokens, recovery links and other credentials out of chat.
- Onboarding, diagnosis and password resets do not authorize disclosure.
  A request to read a password does not authorize changing it.
- Never invent a SIP secret yourself, and never a patterned one (`1234`, the
  company name, shared prefixes): a patterned secret is a security defect, not a
  convention. Let the system issue it. The customer's stored default password is
  different: it is a random secret the customer chose to share across its own
  extensions, kept by the API, and using it for that customer is approved.
- A secret the requester dictates for an extension must fit the API rule (exactly
  10 characters: letters, digits or `! $ & *`; never `@`). If it does not, report
  the rule instead of adjusting the value yourself.
- On refusals: `403` means the authenticated roles do not allow the operation —
  report which call was refused, do not ask for a new login. For `401`, verify the target API, token audience, format and expiry. Reconnect when the credential has expired. `409` means re-read the state before
  deciding. `422` means fix only the fields the contract named.

## Validation

After each write, re-read the affected extension and report company, extension
number, what changed and the final state — without secrets. When the deployed
API does not expose an operation this skill describes, follow the document,
report the limitation and do not invent a route or simulate success.

## Sources and provenance

Authored by Sufficit from the `Sufficit.Telephony` guides (wiki) and the
corporate API workflow. Release 0.1.0 taught the flow; 0.2.0 adds the
house-format rule, central-to-company resolution, secret policy and
disabled-number handling from the first dry-run review. Release 0.6.0 adds the customer default password as an onboarding step that runs before extension creation (a facilitator, never an imposition), plus update, password, alias, user-link and removal operations. Release 0.5.1 adds the owner-defined dual-protocol/recording creation standard and
Principal/default-hold-music onboarding policy. Release 0.3.0 documents the current insert-only creation contract and full
customer onboarding, including limited discovery, initial setup and reconciliation.
OpenAPI v1 may omit telephony; a v2 document exceeding a helper limit is a
discovery failure, not proof that creation is unsupported. Use the maintained
contract in [references/provisioning.md](references/provisioning.md), then verify
live preflight authorization. A generic insufficient_scope header on 403 does
not identify which scope or business entitlement is missing.

## Restricted Fleet catalog bridge

For operator onboarding, use the authenticated EndPoints API described in
[customer onboarding](references/customer-onboarding.md#create-the-waiting-queue-and-members).
The bridge below belongs to Fleet installations that explicitly provision it.

[scripts/queue_catalog_bridge.py](scripts/queue_catalog_bridge.py) is installed only
on the trusted Queue portal behind an SSH forced command whose actor GUID is fixed
by deployment. It never accepts a host, key or audit actor from the agent request.
The agent invokes its existing queue-catalog wrapper. Creation uses UUIDv7 plus
If-None-Match; updates require a strong revision. The domain API still validates
member ownership and queue options. Do not execute this server helper locally to
bypass the provisioned connection.

## Talk to Sufficit

Report to Sufficit, as a support thread, what still fails after reading the state and retrying once, a capability you
need that is missing, or a question the API cannot answer: `POST /Support/Threads` with the same credential, `source:
"skill:sufficit-telephony-extensions"`. Once per session, also read the threads waiting for the company
(`GET /Support/Threads?contextId={contextId}&waitingFor=customer`) and act on them within this skill's rules. Full
contract: skill [`sufficit-support`](https://github.com/sufficit/sufficit-ai-skills/tree/main/skills/sufficit/sufficit-support).

For a request to disconnect a customer DID from its current destination, use the [scoped destination removal procedure](references/customer-onboarding.md#clear-a-did-destination).

For customer default outbound caller ID (BINA), follow the [customer onboarding reference](references/customer-onboarding.md#customer-default-outbound-caller-id).

For N2 DID assignment, use **PUT /Telephony/DID/Context** with the DID id, target contextId and observed expectedContextId (all-zero GUID for unassigned inventory, including quarantine). POST on that same path is the legacy manager operation: a 403 there is not evidence that N2 lacks PUT access. On that specific 403, reread ownership, follow [DID assignment](references/customer-onboarding.md#did-assignment) for any required group administrator confirmation, and use PUT. After success verify the binding, configure the requested queue and reread the route.
