# Publish a PBX announcement or greeting

Use this flow for native audio in announcements, IVR menus, business hours and
voicemail greetings. Queue music supplied in chat follows the separate
[hold music procedure](hold-music-attachments.md).

## Replace the recording once

1. Confirm the customer, the announcement or greeting in use, and the exact
   `audioId` it references. Check for other consumers before replacing a shared
   recording. Preserve the reference and routing when only the audio changes.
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
the approved message immediately to the existing audio reference. For example,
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
