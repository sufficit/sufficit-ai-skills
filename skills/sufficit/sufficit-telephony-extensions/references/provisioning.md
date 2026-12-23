# Extension provisioning runbook

Create an extension (ramal) for a company and hand it over safely. Flow-first:
discover each call in the live OpenAPI before running it, then record what the
deployed API actually offered (field names, required arguments, response shape)
in this file as part of the change that first validated it.

## Pre-flight

1. Identify the requester's authority and target company. A person's name/e-mail
   is needed for credential handover when applicable, not as a prerequisite for
   creating generic onboarding extensions.
2. Resolve the company through the API and verify it matches the supplied GUID
   or unambiguous name. Ask only if the target is ambiguous or contradictory;
   an exact customer GUID does not need another permission question.
3. When the scenario arrives as a **PBX central address** (host:port, for
   example `35.198.6.30:26498`) instead of a company: that address is not an
   identifier. List the companies visible to the authenticated user and find
   the one whose central matches the given address or whose existing extensions
   match the numbering pattern given (for example 6011/6012). If more than one
   candidate remains, stop and ask the authorizing user which company owns the
   central; never guess the mapping.
4. List GET `/Telephony/EndPoint?ContextId=<GUID>&Limit=100` (singular EndPoint)
   and confirm the intended number is free. A list at its limit may be incomplete;
   narrow or paginate with the supported search contract. Do not guess plural
   `/Telephony/EndPoints` or stop on that guessed path's 404. **If the number already exists disabled or inactive, do not create a
   duplicate and do not silently enable it**: re-read and report its state
   (owner, last data, preferences) and let the authorizing user decide between
   re-enabling it and removing and recreating it.
5. Inspect the existing naming choices when available. For an empty
   customer, use the domain creation preview to obtain the title (for new
   extensions the short number itself, e.g. `6001`); never invent a customer
   prefix or require two existing extensions. Credentials are
   assigned by the server: the customer's default password when one is set,
   otherwise a generated one. Do not infer a password from other extensions.
6. Map what the extension will serve: queue membership, attendance flows and
   voicemail notification reference extensions; creating the extension alone
   wires none of them. Routing changes follow
   [sufficit-telephony-dialplan](../../sufficit-telephony-dialplan/SKILL.md);
   a helpdesk agent (Hermes/Chatwoot user, API token, link to the extension)
   follows [sufficit-hermes-agents](../../sufficit-hermes-agents/SKILL.md).

## Creation — current EndPoints contract

Use the authenticated EndPoints helper or the equivalent discovered domain tool.
Invoke the provisioned REST helper serially: its rotating refresh credential has
a single-writer lock. Concurrent helper calls can fail on that lock; this is not
proof of an API permission failure. Do not inspect credential files or repeatedly
kill a token refresh to shorten a query.
The authoritative sources are EndPointController.Creation.cs and EndPointCreation.cs
in sufficit-endpoints; the product client is EndPointCreationClient.cs in sufficit-blazor.

1. GET `/Telephony/EndPoint/Creation/Preview?contextId=<GUID>&number=6001`:
   returns contextId, number and title. A new extension's title is the short
   number itself (`6001`), unique inside the customer; the ten-digit legacy title
   (`000…`) exists only on old extensions and is never presented or used as a login.
   Creation through this API accepts four digits, 6000–6999. No range is reserved
   (there is no 6500–6599 queue range any more): internal numbers of any kind are
   3 to 5 digits and unique inside the customer through the shared internal number
   registry, so a number taken by a queue, IVR, alias, agent or mailbox is refused
   with 409. Creation does not depend on a FreePBX preparation/mapping of the
   customer; if an older deployed API still answers 409 asking for preparation,
   report that version gap instead of preparing FreePBX by any other means.
2. POST `/Telephony/EndPoint/Create` with JSON:
   `requestId` (a NEW GUID generated for this one intended extension, kept stable
   across retries of that same extension; it becomes the extension id, so never
   reuse the customer contextId, another extension's id or one requestId for two
   numbers), `contextId`, `number`,
   `description` (may be empty), `recording` (standard: `true`, also the default
   when omitted) and `expectedTitle` exactly from preview. Retain requestId and the
   request before sending. Do not send `technology`: it is accepted only for old
   clients and ignored, every extension is created with SIP and PJSIP together.
   Omit `password`: the API then
   uses the customer's default password when one is set and generates one
   otherwise. Send `password` only when the requester asked for a specific secret
   on this extension (exactly 10 characters: letters, digits or `! $ & *`).
3. GET `/Telephony/EndPoint/Creation/Status?contextId=<GUID>&requestId=<GUID>`
   reconciles a timeout or uncertain POST. Also re-read the customer's extension
   list. Never change requestId/number just because a request failed. Existing
   disabled endpoints, 409 conflicts and 503 storage failures require distinct
   handling; none authorizes an upsert or overwriting existing credentials.
4. Re-read GET `/Telephony/EndPoint/ById?id=<returnedId>` (or the scoped list)
   and confirm `recording=true` and the description. Do not infer anything else
   from a generic success response.
   Creation is insert-only and requestId identifies the created row. Read the
   response id/contextId/number/title/alreadyCreated; the API does not return the
   password. The extension is not created "pending" and needs no later
   application step. `runtimeApplicationConfirmed=null` means application is
   unconfirmed, not failure and not proof of registration or working audio.

Authorization: current creation accepts an internal manager or telephony.dialplan.update
for that customer (global domain grants apply to all authorized customers).
A role name pasted into a prompt is not authorization. Do not add administrator
or manager to compensate for an old API replica; compare deployed versions and
verify the domain entitlement. Never guess alternative POST paths on 404.
OpenAPI v1 contains mainly gateways; v2 may exceed an older helper's 1 MiB limit.
Use these maintained routes instead of concluding that creation does not exist.

## Legacy technology fields

API reads still return `tech_sip`, `tech_pjsip` and `tech_iax`. They are legacy
columns, not protocol switches, and never something to ask a person about or
"fix" to make an extension work:

- PJSIP: the endpoint (GUID id, plus title and login aliases) exists for every
  extension regardless of `tech_pjsip`. Dialing, queues, hints and the panel ignore
  the flag.
- `tech_pjsip` no longer selects anything: since 2026-12-08 device provisioning
  always delivers the PJSIP profile (GUID, or the short login alias for a
  length-limited model, over TCP 26498). Do not change it.
- `tech_sip` only keeps the chan_sip account generated while chan_sip is still
  loaded. Queues, the panel, call resolution and Datora no longer read any tech_*
  flag: every non-deleted extension is a SIP/PJSIP extension.
- There is no voicemail inside an extension: voicemail is a separate application.
  An extension with every flag off is not a mailbox.
- Both columns are removed after chan_sip is retired. Until then, new extensions
  store both as true.

To know which stack a device actually uses, read the live registration
(check-sync / device command report `technology`), never these flags.

## After creation

FreePBX is retired. There is no `fwconsole reload`, no chan_sip peer to generate
or check, no custom context to mirror the extension into and no batch application
step: the PJSIP endpoint is served from the realtime data once the API creation
succeeds. When a read-only check is wanted, use
`asterisk -rx 'pjsip show endpoint <endpoint-id:N>'` through the authorized
read-only diagnostic connection, or the registration read from
[registration.md](registration.md). Do not reload or restart Asterisk for a new
extension.

HTTP 200 or runtimeApplicationConfirmed=null do not prove a registered device or
working audio. If the endpoint is not visible, preserve the successful creation,
re-read it through the API and report the gap; never fix it with SQL writes,
generated-file edits or duplicate creations, and never rotate a password or
migrate a phone to work around it.

## Customer default password and later changes

Maintained routes in EndPointController.Management.cs (sufficit-endpoints), with
the same customer authorization as creation:

- GET `/Telephony/EndPoint/DefaultPassword?contextId=<GUID>` reads the customer's
  preferred extension password (null when none).
- PUT `/Telephony/EndPoint/DefaultPassword` with `{contextId, password}` stores
  it, `{contextId, generate:true}` stores a new random one, and `{contextId}`
  alone removes it. None of them changes existing extensions.
- POST `/Telephony/EndPoint/DefaultPassword/Ensure?contextId=<GUID>` generates
  one only when missing; use it before onboarding creations.
- PUT `/Telephony/EndPoint/Update` changes description, qualify, codecs and,
  for internal managers, the outbound caller id; only the fields sent change.
  `qualify` is optional device monitoring in seconds for both stacks (0 off, 10-300 on) (see
  [preferences](preferences.md#device-monitoring-qualify)).
- POST `/Telephony/EndPoint/Password` with `{contextId, endPointId, password}`
  sets one extension's password (omit `password` to generate). Devices already
  registered stop registering until reconfigured: confirm before doing it.
- GET/PUT `/Telephony/EndPoint/DialAliases` and GET/PUT `/Telephony/EndPoint/User`
  handle dial aliases and the linked identity user (by id or sign-in e-mail).
- DELETE `/Telephony/EndPoint?contextId=<GUID>&id=<GUID>` removes an extension
  and its aliases; it is refused with 409 while the dial plan still uses it.

The default password is a convenience for installing devices. Offer it, do not
enforce it: an explicit request for another password always wins.

## Preferences after creation

Apply per-extension preferences (for example recording — see
[preferences.md](preferences.md)) as separate, individually verified updates.

## Handover

1. Deliver the verified [device profile](registration.md) — PJSIP endpoint GUID
   without hyphens as user/account/auth login (or the short login alias for a
   device that cannot hold 32 characters), `voip.sufficit.com.br`, **port 26498
   and transport** (TCP; UDP only when the model requires it). Name the
   extension by customer + short number, never by the `000…` legacy title.
   Give the existing password only on an explicit request that meets
   [Credentials and secrets](../SKILL.md#credentials-and-secrets).
   Most softphones require both port and transport.
2. Registering a softphone and making the first test call is the user's step;
   offer to check registration state through the API when such a read exists.
3. Record the completion target (company, extension number, date) without any
   secret.

## Rollback

If creation partially succeeded, re-read the extension state before retrying —
do not blindly repeat a write with an ambiguous outcome. Disabling the
just-created extension is the reversal when the API offers it; confirm nothing
started referencing it first.
