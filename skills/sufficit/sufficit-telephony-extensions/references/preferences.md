# Extension preferences

Per-extension settings of Sufficit Telephony. The semantics below come from the
product guides; the deployed API is the authority on field names and values.

## Call recording

- Calls handled by a company extension are recorded by default; recording only
  stops when the company itself turns it off **on that extension**.
- The switch lives in the extension details of the panel; through the API,
  discover the extension update operation and the recording field it exposes.
- Recorded: direct inbound calls answered by the extension, queue calls answered
  by it, internal extension-to-extension calls, outbound calls from it, and
  transferred or picked-up calls (also on the receiving end).
- Outbound calls that fall into the carrier voicemail usually count as answered
  and may be recorded (dialing, ring and carrier messages included): the system
  cannot identify carrier voicemail.
- Ring-only, unanswered calls have no conversation to record.

## Device monitoring (qualify)

- One optional field: `qualify` (integer, seconds) on PUT `/Telephony/EndPoint/Update`.
  Omitted leaves monitoring as it is; `0` turns it off; `10` to `300` turns it on
  with that interval (anything else is refused with 400). Use `30` when the
  requester does not name an interval. Do not send raw SIP parameters; the API
  translates the value for each stack.
- On: chan_sip keeps its legacy qualify (on/off only) and the PJSIP AOR of the
  extension gets `qualify_frequency=<seconds>` (stored as the extension property
  `pjsip.qualify_frequency`). The PBX sends OPTIONS to each registered contact;
  one that stops answering becomes Unavailable and calls/queues skip it instead
  of ringing a dead connection (typical case: a customer PBX on TCP that froze
  but kept the socket open, calls ending in 0 s).
- Off (`qualify=0`) removes the PJSIP property; without it the AOR keeps
  qualify off, which is the default for extensions never switched on.
- Sending a non-zero `qualify` on an extension whose legacy record already had
  qualify still applies the PJSIP side (older extensions need this once).
  The audit lists the field `pjsip_qualify` when the PJSIP side changed.
- Verify: re-read the property with GET `/Telephony/EndPoint/Properties?contextid=..&endpointid=..&prefix=pjsip.`
  (managers) and, on the PBX, `pjsip show aor <endpoint-guid>` shows
  `qualify_frequency : <seconds>` and the contact status `Avail`/`Unavail` instead of
  `NonQual`. The PBX picks the change up within one realtime refresh (about 15 s).
- A device that does not answer OPTIONS (some PBXs/ATAs block them) will show
  Unavailable and stop receiving calls: if that happens right after turning it
  on, turn it off and report the device limitation.

## Changing a preference

1. Read the extension and its current preference values first; report them as
   they are, not as the requester expects them to be.
2. Change one logical preference per call, with company and extension confirmed;
   do not batch unrelated preferences.
3. Re-read the extension and confirm the new value; report the final state.
4. If the API does not expose the preference, say so plainly; do not simulate
   the change or present a panel-only effect as done.
