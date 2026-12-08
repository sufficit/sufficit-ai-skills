# Forcing an audio publication while a node is unavailable

Telephony audios (announcements, IVR greetings, voicemail greetings, business-hours
messages) are published natively: `PUT /Telephony/Audio/{audioId}/Publication`
creates a desired revision and every PBX node (for example eveo, google, apoint)
installs it. The revision only becomes **active** after the required nodes confirm
installation. When one node is in maintenance or not answering, the new revision
stays pending and callers keep hearing the previous recording.

`POST /Telephony/Audio/{audioId}/Publication/Force?expectedVersion=<version>`
activates the desired revision anyway. It exists in the deployed API since
2026-12-08 (sufficit-endpoints#53) and in the portal's audio page as the
**"Publicar mesmo assim"** button (sufficit-blazor#214).

## When to use it

Use it only when all of these hold:

- the publication was accepted and the file itself is valid (format/content errors
  are not solved by forcing: fix the file and publish again);
- at least one node has installed the desired revision;
- the remaining nodes are unavailable (maintenance, timeout, IOException), not
  rejecting the file;
- the person responsible for the customer asked for the change to go live now.

Do not force to hide a rejected file, a conflict with someone else's change or a
withdrawn publication.

## Procedure

1. Confirm the right audio: resolve the customer context and the audio actually used
   by the destination (announcement, IVR, voicemail greeting). An audio ID is not a
   consumer slot; check which consumer references it before acting.
2. Read the state: `GET /Telephony/Audio/{audioId}/Publication` (take its `version`)
   and `GET /Telephony/Audio/{audioId}/Publication/Availability` (per-node state).
3. Call `POST /Telephony/Audio/{audioId}/Publication/Force?expectedVersion=<version>`
   with the version just read. It needs write permission on the audio owner.
4. Read `Publication` and `Availability` again and report per node.

Responses:

| Result | Meaning | What to do |
| --- | --- | --- |
| 200 | Desired revision is now active; returns the new status | Verify availability per node |
| 400 | `expectedVersion` missing | Read the current version first |
| 409 `Publication changed` | Someone changed the audio meanwhile | Reload and decide again; never overwrite blindly |
| 409 `No node has installed the desired revision yet` | No node has the file | Wait/diagnose; forcing cannot help |
| 409 `Publication was withdrawn` | Publication was removed | Publish again if requested |
| 404 | Audio or publication not found in that context | Check the context/audio |
| 503 | Native publication disabled for that context | Report the limitation |

## What forcing does and does not do

- The request and the result are audited, including which nodes were skipped.
- Pending nodes keep retrying and install the **same** revision when they come back.
  Nothing else needs to be republished.
- Forcing does not make the skipped node play the new audio. Until it returns, calls
  handled by that node still play the previous recording.

## Reporting to the customer

Say that the new audio is live only on the nodes where `Availability` shows the
active revision as available. Name the pending node and that it updates by itself
when it returns, then check `Availability` again after the maintenance and confirm.
