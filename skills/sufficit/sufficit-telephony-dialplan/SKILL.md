---
name: sufficit-telephony-dialplan
description: "Manage Sufficit PBX call routing, attendance flows, applications, destinations, queues, members, voicemail greetings, inbound DIDs, carrier SIP onboarding, SIP REGISTER tests and outbound trunk selection through the corporate API. Publish or troubleshoot announcements and IVR audio, including partial delivery during maintenance. Use for fluxo de atendimento, aplicações e destinos, filas, áudio da URA, aviso de indisponibilidade, caixa postal, número de entrada, horário de atendimento, tronco or testar registro SIP. Use asterisk-dialplan for raw extensions.conf edits."
metadata:
  version: "0.8.24"
---

# Sufficit Telephony: dialplan, applications and destinations

Operate the routing layer of Sufficit Telephony as the authenticated user: how an
inbound call travels from the DID through the attendance flow to a destination.
The deployed OpenAPI is the authority on paths, parameters and formats; this
skill adds the flow and the business semantics. Routes change between releases:
never assume a method, path or parameter from memory.

## Scope and boundaries

- Covers attendance flows (fluxos), the applications they run, their
  destinations, queues and members, voicemail **as a destination**, PBX announcements
  and greetings, inbound DID numbers and outbound trunk behavior.
- Creating or changing extensions (ramais) and their preferences is
  [sufficit-telephony-extensions](../sufficit-telephony-extensions/SKILL.md).
- Attendant-style reads of call recordings and voicemail messages start at
  [sufficit-api](../sufficit-api/SKILL.md).
- Editing literal Asterisk `extensions.conf` in a repository is the
  `asterisk-dialplan` skill; this skill never edits raw dialplan files.

- Helpdesk agents (Hermes/Chatwoot users, agent API tokens) are
  administered with
  [sufficit-hermes-agents](../sufficit-hermes-agents/SKILL.md); queues
  route calls to extensions, not to agents.

## Customer selection

Keep the authenticated customer binding when one is supplied. For an authorized
lookup by name, use `contact_search` with `{"value":{"text":"ACME","keys":["titulo"]},"keys":["titulo"]}`.
Use the unambiguous contact's top-level `id` as a candidate `contextId`.
Never substitute `idproprietario` (directory owner) or `idgrupo` (membership).
Resolve ambiguous matches or a conflict with the binding before proceeding.

For a DID, prefer the [customer read](references/customer-scoped-requests.md)
and verify both the returned `contextId` and the requested number. A `403` applies
to the submitted request. Check the response, parameters and source of the ID
before diagnosing permissions. A refused administrative search does not establish
whether the caller can read the customer's DIDs.

## Customer-bound writes

Every mutation requires the validated customer context and an ownership read of
all affected resources, including uploads and ID-only APIs. Follow the shared
[customer-write guard](../sufficit-api/references/customer-write-context.md).
A typed server-bound context satisfies this rule; do not add unsupported arguments.

## Routing model

- Inbound: the call arrives at a **DID** (inbound number) and follows that
  number's **attendance flow**.
- A **flow** is an ordered sequence of steps; each step runs an **application**
  (announce, route to queue, drop to voicemail, transfer, etc.) and ends in a
  **destination** — an extension, a queue, a voicemail box, an external number
  or another flow.
- Destinations reference concrete resources: confirm the resource exists in the
  same company before referencing it. Relationships are GUIDs; names are
  presentation only.
- A **DID is the inbound number**, not a voicemail box: voicemail is a separate
  resource; never answer a voicemail question by listing DIDs.

## Internal queue dialing

For an intercom or extension calling a queue number, read the internal-number
section in [queues, DIDs and trunks](references/queues-dids-trunks.md). Numeric
compatibility routing is separate from the GUID-based queue catalog. Inspect the
actual caller context and loaded map before declaring an API or number missing.

## Incoming-call diagnosis

For “the line only makes calls” or calls not reaching attendants, read
[inbound diagnostics](references/inbound-diagnostics.md). Trace arrival, the
active time/IVR/queue path and the affected terminals. Keep attempted dialing,
ringing signaling, PBX answer and human/audio acceptance as separate evidence.
The shared queue members catalog always returns a zero node ID and
`dispatchEnabled=false`. These are expected catalog values. Determine actual
dispatch from the visit and offers on the node that handled the call. A connected
visit verifies that call on that node only. Check existing visits on an affected
node before requesting another call. See [queue dispatch diagnosis](references/inbound-diagnostics.md#queue-dispatch-by-node).
For customer-facing follow-up and mobile-origin tests requested privately from
the managers over WhatsApp, read [first-contact training](references/first-contact.md).
When agents never ring, check the extension card for **DND** (confirmed presence, queues skip it) or **DND?** (the app's own Do not disturb answering busy while free); see the extensions skill [presence reference](../sufficit-telephony-extensions/references/presence.md).
On a live PBX, use only one-shot `asterisk -rx` reads or a log tail bounded by
`timeout -s KILL`. Never feed the remote console endless input such as
`asterisk -r </dev/zero`. See [safe console reads](references/inbound-diagnostics.md#safe-asterisk-console-reads).

## Operation flow

1. Resolve the target company explicitly and keep it selected for the whole
   task; never let a routing change touch another company.
2. Read the current routing before proposing changes: the DID, its flow, each
   step's application and destination, and the resources referenced.
3. Change one logical thing per call: a step, a destination, a queue membership.
   Do not reorder or rewrite unrelated steps while editing.
4. After each write, re-read the flow and report the resulting path
   (DID → flow → steps → destination) plus what was verified.
5. Removing or disabling a flow or destination changes live call handling:
   check what still references it (other flows, queues, voicemail notification)
   before removing, and report what was and was not verified.

## Carrier SIP line onboarding

When reviewing an existing incident, recover the owner and context from the case history, then look up the existing interconnection in the customer catalogue with your own identity (GET /Telephony/interconnection/catalog with contextId). A 403 on the system catalogue describes that scope only. Check the matching resource ID and its authorized registration and call evidence before requesting credentials or proposing a new registration. The catalogue projection omits registrations, credentials and matches. Empty lists there are expected. Its provisioningStatus (including draft) is administrative metadata. Neither value invalidates a verified runtime registration or warrants reopening onboarding. Use the catalogue projection for ownership checks and avoid pulling credential-bearing detail. A catalogue match confirms visibility; a dated Registered event confirms registration at that time. Trace inbound greeting, queue offers, human answer and two-way audio separately. Treat a reported credential exposure separately from service status and keep the secret out of summaries.

For “cadastrar linha SIP” with carrier credentials or a request to repeat
the Datora workflow for another carrier, read
[carrier SIP line onboarding](references/carrier-sip-line-onboarding.md).
Identify who contracted and administers the line before choosing between
Sufficit-managed carrier activation and a customer-owned interconnection.

## Test SIP registration

For “testar registro SIP” on a customer interconnection, use the
[SIP credential check](references/sip-registration-test.md). Validate the
registrar and credentials in the selected customer context before configuring
the permanent registration.

## Customer onboarding

For a complete initial setup (extensions, waiting queue, members and DID), follow
[customer onboarding](../sufficit-telephony-extensions/references/customer-onboarding.md).
The approved default queue is **Principal**, containing every intended new
onboarding extension. Use default hold music only, without custom greeting,
periodic/agent announcements or spoken position/estimated wait. Do not ask those
choices again or choose a differently named existing queue as the default.
Use the [EndPoints queue catalog](references/queues-dids-trunks.md#queue-operations-through-endpoints)
with conditional creation and updates. The queue ingress is
`sufficit-app-queue,<queueId:N>,1`. The queue's own destination is its fallback.

## Customer-scoped requests for support agents

A support agent restricted to one customer uses the requests in
[customer-scoped requests](references/customer-scoped-requests.md) (DIDs, destinations, queues, members, time
conditions, hold music), discovered through the Endpoints MCP catalog. No Fleet or per-action tool replaces them.

## Hold music supplied as an attachment

For an authorized request to add music sent in chat, use the original attachment,
not its transcription. Read [original audio and additive uploads](references/hold-music-attachments.md);
the track is added by reference to the attachment's signed URL. Preserve current tracks for “adicionar”; do not
invent a recording-catalog approval or ask for a second portal upload. Existing
queue-to-class mappings determine scope; an audio upload alone is not live playback.

## Publish or replace PBX audio

For announcements, IVR prompts and voicemail greetings, follow
[audio publication and delivery checks](references/audio-publication.md).

**Check who owns the audio first.** An audio whose `contextId` is empty or is not the
customer's is global: many customers hear it. It must stay generic, with no company name,
business hours or other customer detail, and only Sufficit's owner orders changes to it.
For a personalized message, create an audio in the customer's context and point that
customer's flow to it. See [global audio](references/audio-publication.md#global-audio-is-never-customer-audio).

**Never invent customer audio.** Publish only a text the customer ordered and approved. A
missing recording, an alert or a known holiday is not an order. Never announce closing,
recess or lack of staff on your own initiative: many customers prefer to let the phone
ring. See [customer audio](references/audio-publication.md#never-invent-customer-audio).

Publish once even during maintenance. The first verified installation activates
the revision. Until then the request stays queued and any previous revision stays
active. Name pending nodes and explain that each retries automatically.
Never force activation or ask for another upload just because a node is offline.

## AI voice agents and queues: overflow by default

When someone asks to "put agent X in queue Y" (coloque o agente na fila), they almost always mean **overflow**
(transbordo): calls the people in the queue could not take go to the AI. Do this by default:

1. Set the queue's exit destination (`queue.destination`, used when the configured wait ends or nobody can answer)
   to the agent: `sufficit-app-directcall,<agentIdN>,1` (agent Id from the Fleet agent / destination search). The
   queue keeps only humans as members.
2. Before writing, tell the user, in plain words: "Vou colocar o agente como transbordo da fila: quando ninguém
   atender dentro do tempo configurado, a ligação vai para ele, e ele atende várias ligações ao mesmo tempo. Se eu o
   colocar como membro da fila, junto com as pessoas, ele vai atender **uma ligação por vez**, como um atendente
   humano." Ask which they want; proceed with overflow unless they explicitly choose membership.
3. Only on explicit confirmation, add the agent as a queue member (by its Id, like any extension). Say again that it
   then takes one call at a time.
4. Read the queue back and report the configured wait and the final destination or member list.

The same applies to a DID or IVR option: routing it straight to the agent has no one-call limit.

## Transfer from the voice agent to a person

When the AI already answered and must hand the caller to a team, use the agent's
[Fleet transfer setting](../sufficit-voice-agents/references/api.md#inbound-voice-settings).
Keep queue membership, overflow and inbound destinations intact. Resolve the requested active DID in the same
company and trace the path through menus, time conditions and queue exits. Fleet rejects a direct return to the
agent. An indirect route can still loop, for example if the team's queue overflows to the same agent.

Check `transferEditable` before setting `transferNumber`. Preserve custom routes. The agent's instructions
determine when to transfer. Confirm the team actually receives the call in an authorized inbound test.

## References

- Applications, destinations and voicemail drop semantics:
  [references/applications-and-destinations.md](references/applications-and-destinations.md).
- Queues, inbound DIDs and outbound trunks:
  [references/queues-dids-trunks.md](references/queues-dids-trunks.md).
- PBX audio, including urgent ISP announcements and partial delivery — see
  [publication and availability](references/audio-publication.md).

## Validation

Verify every change by an independent read; present count and truncated flags
honestly (a truncated listing is not a total). When the deployed API does not
expose an operation this skill describes, follow the document, report the
limitation and do not invent a route or simulate success.

## Sources and provenance

Authored by Sufficit from the `Sufficit.Telephony` guides (wiki) — voicemail
notification, per-extension recording, individual trunk rules — and the corporate
API workflow. Release 0.1.0 teaches the flow; the exact routing calls must be
confirmed against the live OpenAPI on first real use and recorded in the
references in that same change.

## Talk to Sufficit

Report to Sufficit, as a support thread, what still fails after reading the state and retrying once, a capability you
need that is missing, or a question the API cannot answer: `POST /Support/Threads` with the same credential, `source:
"skill:sufficit-telephony-dialplan"`. Once per session, also read the threads waiting for the company
(`GET /Support/Threads?contextId={contextId}&waitingFor=customer`) and act on them within this skill's rules. Full
contract: skill [`sufficit-support`](https://github.com/sufficit/sufficit-ai-skills/tree/main/skills/sufficit/sufficit-support).
