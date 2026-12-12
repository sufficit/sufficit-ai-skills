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
[Customer guide](https://wiki.sufficit.com.br/Sufficit/Telephony/teste-de-eco.html)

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
  `pjsip.direct_media=no`, `pjsip.rtp_keepalive=15`. Turning it off removes them.
  It also keeps writing the legacy FreePBX settings while FreePBX exists.
- Before sufficit-standard `c2add48` (2026-11-19) the switch only wrote the FreePBX
  table: an extension with CGNAT "on" could still have `rtp_symmetric` off on the
  native PBX. Re-save the switch on such extensions.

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
