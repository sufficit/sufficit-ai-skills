# NAT and video on extensions

How an extension behaves on the native PBX (Asterisk with PJSIP realtime served by
sufficit-asterisk-api) when the device is behind NAT or the call carries video. Confirm
values on the deployed PBX; this note explains what to look for.

## Echo test for silent or one-way calls

On an extension with `*43` enabled, have the caller use the affected device
and network, dial `*43`, wait for the prompt, speak and listen for the return.
Press `#` or hang up to finish. The default endpoint context includes
`sufficit-app-echo-test`. Asterisk's `Echo()` returns media received on the
calling channel. A local dialplan test bypasses the phone's NAT and RTP path.
[Customer guide](https://wiki.sufficit.com.br/Sufficit/Telephony/echo.html)

| Observation | Next check |
| --- | --- |
| Code rejected or unanswered | Verify registration, dialed digits and access to the echo context. There is no media result yet. |
| Prompt and voice both audible | Both directions worked on this path at this time. Compare the failing call's other leg, carrier and any media destination change after answer. For forwarded calls, check [inter-server media routing](channel-variables.md). |
| Prompt only | The device received audio. Verify mute, microphone choice and permissions, then check whether the PBX received audio from the device. |
| Silence after answer | Check playback device and volume, prompt availability and actual packet flow in each direction. |
| Echo stops while connected | Record elapsed time. Compare the last received and sent media packets with any address change or renegotiation. A timeout is one possible cause. |

Correlate the test and a failed call by extension, direction, timestamp and
time zone. Compare the media addresses and ports negotiated in SDP with the
observed RTP sources and destinations on each affected leg. Account for
renegotiation and the expected route. An answered call record alone cannot
confirm audio. Keep NAT, firewall, endpoint and carrier causes open until the
evidence identifies the failing path.

## CGNAT switch

- The extension page in the panel has a **CGNAT** switch. Through the API it is the
  endpoint property `cgnat` (`true`/`false`).
- Turning it on writes the PJSIP media overrides the native PBX reads:
  `pjsip.rtp_symmetric=yes`, `pjsip.force_rport=yes`, `pjsip.rewrite_contact=yes`,
  `pjsip.direct_media=no`, `pjsip.rtp_keepalive=15`, and since sufficit-standard
  `2f00be7` (2026-12-15) also `pjsip.qualify_frequency=25` and
  `pjsip.restore_orig_contact_host=yes` (see
  [ONT Nokia / Alcatel-Lucent](#ont-nokia--alcatel-lucent-places-calls-but-does-not-receive)).
  Turning it off removes all of them, including a qualify that was turned on
  separately; turn qualify on again afterwards when it is still wanted.
- Before sufficit-standard `c2add48` (2026-11-19) the switch only wrote the FreePBX
  table: an extension with CGNAT "on" could still have `rtp_symmetric` off on the
  native PBX. Re-save the switch on such extensions.

## ONT Nokia / Alcatel-Lucent: places calls but does not receive

Customer guide: [Ramal em ONT Nokia ou Alcatel-Lucent](https://wiki.sufficit.com.br/Sufficit/Telephony/ont.html).
Applies to devices whose registration shows the user agent `NOKIA ONT` or
`Alcatel-Lucent ONT` (same voice firmware), registered over UDP behind the
carrier's CGNAT. Verified on the native PBX on 2026-12-15.

### Symptom

- The extension is registered and calls made from the ONT are answered.
- Calls to the extension never ring: call records show the ONT leg as not
  answered after a short ring, or failed.
- On the PBX, requests to the ONT get no answer (ICMP port unreachable from the
  carrier NAT) or `480 Temporarily Unavailable`, also for qualify `OPTIONS`.

### Causes (both need fixing)

1. **CGNAT mapping closes.** The carrier closes the idle UDP mapping in a few
   minutes, while the ONT registers for one hour and sends no keepalive. Each
   new REGISTER may come from a new public port and leave a dead contact behind.
2. **Rewritten Request-URI.** With `rewrite_contact=yes`, PJSIP addresses the
   INVITE/OPTIONS to the public `IP:port`. The ONT only accepts requests
   addressed to its own declared (private) address and answers 480 to the rest.
   chan_sip kept the declared contact in the Request-URI, so the same ONT worked
   on the legacy server.

### Fix

Per extension, on the native PBX:

| Property | Value | Effect |
| --- | --- | --- |
| `pjsip.qualify_frequency` | `25` | OPTIONS every 25 s keep the CGNAT mapping open. |
| `pjsip.restore_orig_contact_host` | `yes` | Requests carry the declared contact host:port (Sufficit PJSIP patch, upstream asterisk/asterisk#2312). |

Preferred: turn the **CGNAT** switch on (`cgnat=true`), which writes both plus
the NAT media overrides. Alternatives, managers only:

- `POST /Telephony/EndPoint/Property` with `{ contextId, endPointId, key, value }`
  for each property above (value `null` removes it).
- Panel: **Qualify** in the extension details and **Manter o endereço do aparelho
  nas chamadas recebidas** in **Variáveis do ramal**.

Values are read by the node's realtime API within about a minute; the endpoint
object may stay cached in Asterisk for up to five minutes.

### The change only applies to a new contact

`restore_orig_contact_host` is decided when the REGISTER that **creates** the
contact is received: the contact then stores the internal `x-ast-restore-host`
URI parameter. A renewal from the same address only refreshes the expiry and
keeps the old URI without the parameter. With qualify holding the CGNAT port
open, the address no longer changes, so an ONT registered before the change
keeps failing indefinitely. Rebooting the ONT may not help: it can come back
through the same public port and be treated as a renewal.

Procedure for an ONT that is already registered (N2/infra with access to the
voice node):

1. Confirm the device: registration user agent `NOKIA ONT` / `Alcatel-Lucent ONT`.
   Many register with the legacy title (`000XXXXNNNN`); map it to the extension
   GUID through the extension aliases before writing properties, which are keyed
   by GUID.
2. Write the properties (CGNAT switch or the two properties above).
3. Wait until the node serves them: `pjsip show endpoint <id>` shows
   `restore_orig_contact_host : true` (the legacy title also resolves).
4. Find the current contact (`pjsip show aor <endpoint GUID>`). If its URI has
   no `x-ast-restore-host`, discard it through the node's realtime API contact
   route `pjsip/contacts/destroy` with the full contact id
   (`<aor>;@<hash>`), on the node where the contact is registered.
5. Wait for the ONT to register again by itself (it renews within its one-hour
   expiry; observed 15–60 min). Until then the extension receives no calls, which
   is no worse than before: it was refusing them with 480.
6. Verify: the new contact URI contains `x-ast-restore-host=<private host:port>`,
   the contact is `Avail`, and qualify OPTIONS go to the private host in the
   Request-URI and get `200 OK`. Finish with a real incoming call that rings and
   is answered.

### Side effect of discarding through the API

The destroy route removes the contact from the realtime store but Asterisk is
not notified, so its qualify scheduler keeps sending OPTIONS to the old address
(480 or no answer). `pjsip show aor` lists only the new contact and calls use
it; the stray OPTIONS stop at the next Asterisk restart. Do not reload
`res_pjsip` on the primary node only to clean this.

### Finding affected extensions

- Registrations whose user agent is `NOKIA ONT` or `Alcatel-Lucent ONT` on the
  native PBX, and legacy chan_sip peers on the remaining legacy server with the
  same user agent (they work there and will break when they move).
- Extensions already fixed have both properties; contacts already fixed have
  `x-ast-restore-host` in the URI.
- Other ONT brands (Huawei, Fiberhome, TP-Link) were not observed with this
  behavior; do not apply the fix to them without evidence (480 or 404 to requests
  addressed to the public IP).

### Example (fictitious)

Extension 6001 of a fictitious customer is registered by an `Alcatel-Lucent ONT`
from a carrier CGNAT. Outgoing calls work; incoming calls end unanswered. The
technician turns CGNAT on, sees `restore_orig_contact_host : true` on the node,
finds the contact URI without `x-ast-restore-host`, discards it and waits. The
ONT registers again 40 minutes later; the new contact carries
`x-ast-restore-host`, OPTIONS get 200 and a test call to 6001 rings and is
answered.

## Symptom: one-way media, video worst

- With `rtp_symmetric` off, Asterisk sends RTP to the address in the device's SDP,
  usually its private LAN address. Small audio packets may still arrive through some
  internal route, so the call "works", while video (large packets) never arrives.
- Read the endpoint on the PBX node that serves the device:
  `pjsip show endpoint <endpoint id>` → `rtp_symmetric`, `direct_media`.
- During an authorized call, `rtp set debug ip <device public IP>` restricts output
  to that address. A different destination can fall outside the filter. Stop
  the trace immediately after the sample with `rtp set debug off`.
- If the PBX sends media to an unreachable private address while receiving
  packets from a different mapped address, review symmetric RTP and the CGNAT
  switch. Apply any authorized change to the affected extension only. Verify
  with a new call over the original failing route.

## Video calls

- The PBX only relays video, it never converts it: both ends need one codec in
  common. Allow `vp8` and/or `h264` in the extension's codecs (panel or
  PUT `/Telephony/EndPoint/Update` with the full allowed list).
- SIP devices (Sufficit Phone, Linphone, Zoiper) negotiate video once a video codec
  is allowed.
- Browser endpoints (`wss-<endpoint id>`, the Chrome softphone) stay audio only unless
  the extension explicitly allows VP8 or H.264; the default codec list never turns
  video on for them (sufficit-standard `ApplyWebRTCVideo`), on all three voip nodes since
  2026-11-19. The Chrome softphone (2.21+) offers "Vídeo" and "Atender com vídeo".
- `voip.sufficit.com.br` is the default server name (DNS with failover and location). The
  nodes are `apoint-voip`, `eveo-voip` and `google-voip`; the Chrome softphone can pin one in
  Settings › Diagnostics › Voice server, for tests only.
- A computer without a camera still receives the other side's video in the Chrome
  softphone; it just sends none.
