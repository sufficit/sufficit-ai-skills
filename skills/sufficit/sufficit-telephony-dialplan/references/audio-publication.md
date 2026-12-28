# Publish a PBX announcement or greeting

Use this flow for native audio in announcements, IVR menus, business hours and
voicemail greetings. Queue music supplied in chat follows the separate
[hold music procedure](hold-music-attachments.md).

## Global audio is never customer audio

A flow can play an audio that does not belong to its customer. Compare the audio's own
`contextId` with the customer's `contextId` **before every change**, even when the
announcement, IVR or queue itself belongs to that customer.

| Audio `contextId` | What it is | What an agent may do |
| --- | --- | --- |
| The customer's | The customer's own recording | Replace it with the customer's authorization |
| Empty (`00000000-0000-0000-0000-000000000000`) | Global system audio, heard by many customers | Read and reference only |
| Any other company, Sufficit included | Shared audio, heard by many customers | Read and reference only |

- Global and shared audio stays generic. It never contains a company name, business
  hours, department, phone number, address, offer or anything else that is true for a
  single customer. Example: "No momento não há atendentes disponíveis, deixe seu recado
  que entraremos em contato."
- Never publish, mix, generate speech into, restore, withdraw or rename global or shared
  audio to serve a customer request. Every other customer would hear it. This holds
  even when the signed-in person is a manager and the API accepts the write.
- Only Sufficit's owner orders a change to global audio. "Change my message" from a
  customer or an operator is not that order. A 403 here is the intended protection:
  do not look for another route or credential.

When a customer that uses a global audio asks for a personalized message:

1. Create an audio in the **customer's** context:
   `POST /Telephony/Audio/PlaceHolder?placeHolderName={title}&contextId={contextId}`.
   A title already in use returns 409; choose another.
2. Upload the recording with the same `contextId` and publish it to the **new** audio ID
   by the steps below. Wait until `activeRevisionId` is set.
3. Point only that customer's announcement, IVR or queue to the new audio ID, keeping
   destination and options. If this write is refused, hand it to Sufficit support.
4. Read both back: the customer's flow references the new audio, and the global audio
   still has the same `activeRevisionId` as before.

If global audio already carries one customer's message, report it to Sufficit at once
with the audio ID and revision. Do not restore it on your own.

## Never invent customer audio

The customer decides what their callers hear. Create, replace or generate speech for a
customer's audio only when that customer, or their authorized representative, ordered
that change and approved the exact text. An explicit order from Sufficit's owner for that
customer and text also counts.

These are **not** an order:

- a missing, silent or unpublished recording, or a monitoring alert about one;
- a holiday, a recess or opening hours learned from a conversation, a website or a record;
- a request for a different change, or a text the agent considers better.

**Never announce that nobody is available on your own initiative.** This covers holidays,
recess, closing times, staff shortages, queues and delays. Many customers prefer to let
the phone ring on a holiday rather than say there is no service. How a company presents
its availability is its commercial decision, even when the information is true.

When a recording is missing or seems outdated:

1. Leave the current audio and routing as they are.
2. Tell the team what callers hear now, with the customer, the flow and the audio ID.
3. Ask the customer for the text. You may suggest a draft, marked as a suggestion.
   If the draft mentions closing or absence, ask about that sentence explicitly.
4. Publish only the approved text. No answer means no change.

If invented audio is already live, tell Sufficit at once and propose restoring the previous
revision. Do not replace it with another text of your own.

## Replace the recording once

1. Confirm the customer, their order and approved text, the announcement or greeting
   in use, and the exact `audioId` it references. Read the audio and stop unless its `contextId` is the
   customer's; otherwise follow the section above. Preserve the reference and
   routing when only the customer's own audio changes.
2. Verify write access to the audio owner and read access to the source file.
   Check `GET /Telephony/Audio/Publication/Capabilities?contextId={contextId}`.
   An offline PBX node does not disable native publication.
3. Read `GET /Telephony/Audio/{audioId}/Publication`. Send
   `PUT /Telephony/Audio/{audioId}/Publication` with the authorized `sourceFileId`
   and the current publication's `version` as `expectedVersion`. Use null for
   `expectedVersion` only on a confirmed first publication.
4. HTTP 202 means the API accepted the request. Keep the returned
   `desiredRevisionId`. Read the publication again to verify activation. If the
   response was lost, reconcile the existing publication before another write.

Treat invalid audio, denied access, a missing file or disabled publication as
separate errors. On HTTP 409, reload and check for a competing change. Stop if
the requested revision was replaced or withdrawn (`withdrawnAtUtc` is set).

## Interpret the result

`Publication` reports installation receipts for the **desired** revision.
Compare its ID with the one you submitted before reporting success.

| Evidence | What to tell the customer |
| --- | --- |
| No node has `installed: true` | The request is queued, even if every node is down. Any previous revision remains active. A first publication has no active recording yet. |
| `activeRevisionId` equals `desiredRevisionId` and some nodes are pending | The first verified installation activated the recording. List each pending `nodeId`. Calls on those nodes may still play the previous recording. |
| The IDs match and all nodes confirmed installation | All nodes received the revision. Verify current availability separately if needed. |
| A receipt exists but the IDs still differ | Recheck the publication. If the mismatch persists, report it for investigation with the revision and node IDs. |

Each pending node retries independently, including after maintenance. A queue
can select a partially delivered recording. Do not mark nodes manually, send
the file again or call `Publication/Force` or `Publication/Retry` to clear a
pending node. Report persistent delivery errors without exposing transport logs.

## Check availability now

Use **Verificar disponibilidade nas centrais** in the portal or read
`GET /Telephony/Audio/{audioId}/Publication/Availability`. This checks the
**active** revision, which may still be the previous recording. Match
`activeRevisionId` to the requested revision before naming a node as ready.
Only `available` confirms the file is present and valid on that node.
`unknown` means the check was inconclusive. Investigate `missing` or `invalid`.
An installation receipt or a preview alone cannot confirm current playback.

## Urgent ISP outage notice

If an ISP asks to replace an outage notice while a PBX is offline, publish
the approved message immediately to the existing audio reference, provided that audio
belongs to the ISP. Urgency does not allow replacing a global audio. For example,
when Central A confirms availability and Central B still awaits delivery, say
“O novo aviso está disponível na Central A. A Central B ainda pode tocar o
aviso anterior. A sincronização é automática e você não precisa reenviar o áudio.”

## Production routing and queue playback

Check the PBX that runs the call flow. Google may register a legacy handset
and relay the call to Eveo Alpha. In that case check availability on
`eveo-alpha`. If the original Google channel runs an IVR through remote
FastAGI, Google still plays the WAV locally. Check the exact revision and
the common playback path on Google too. Keep Google in the delivery list
until the remaining local calls have migrated.
The API delivers directly to Alpha from central storage. A failed delivery
to another node does not require copying files between PBXs.

For greetings, periodic announcements and agent announcements on Alpha,
compare the owner and audio ID with the active revision and its local receipt.
The queue controller resolves published revisions during catalogue refresh.
The stored queue options can contain an older revision. Check the runtime
catalogue before editing a queue. Keep approved shared recordings and music
on hold separate. An audio that was never published needs a verified source.
