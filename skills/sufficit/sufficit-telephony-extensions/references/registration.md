# Device registration and authentication diagnostics

## Is the extension active now?

Report the administrative state (enabled or disabled) separately from device
registration. In the verified customer context, check the current PJSIP contacts
for the endpoint's canonical AOR and, while an old device may still use it, the
legacy chan_sip registration (devices not yet reprovisioned). Peer and AOR
configuration alone cannot establish registration.

When available, use `GET /Telephony/EndPoint/Registration` with the verified
endpoint `id` and customer `contextId`. Check the returned endpoint, timestamp,
contacts by technology and any node errors. A lookup limited to the numeric
legacy title can miss the GUID AOR. If the canonical PJSIP lookup is missing,
report that gap even when the aggregate `registered` flag is false.

| Evidence at the time checked | Registration conclusion |
| --- | --- |
| Valid registration on either protocol | Registered. Name each protocol with positive evidence; report the other lookup separately, even if unavailable. |
| Both lookups completed for the correct endpoint; neither found a registration | No registration observed on either protocol. |
| No positive evidence; either lookup failed, was partial or could not be run | Inconclusive. Name the missing lookup; do not report the extension as offline. |

A current dynamic PJSIP registration still counts when marked `NonQualified`
(`NonQual`). This label means OPTIONS monitoring is off. Check the contact's
expiry and report reachability separately. Exclude static and expired contacts
as evidence of a current registration.

For multiple extensions, give one row per extension: number, administrative
state, legacy SIP result, PJSIP result and registration conclusion. Include
the observation time and zone. Registration does not prove that the device
will ring, answer or pass audio. A status check needs no configuration change.

## Canonical PJSIP device profile

The native `EndPointRegistrationProfile` in sufficit-blazor is the device setup
contract; `PJSIPRuntimeId` in sufficit-base defines the same runtime identity.
Current new-device defaults (for physical models with account-length limits, see [device provisioning](https://github.com/sufficit/sufficit-ai-skills/blob/main/skills/sufficit/sufficit-provisioning/references/device-provisioning.md#preferred-registration-stack)):

- Host/domain: `voip.sufficit.com.br`, port `26498`, transport TCP (UDP on the
  same port only when the model requires it).
- Account/user and authentication login: the ENDPOINT `id` in GUID N format
  (32 hexadecimal characters, no hyphens). Use it as the registration/AOR user too.
- Device that cannot hold 32 characters: the extension's short login alias, 10
  digits in `0010000000`–`0099999999` (`PJSIPLoginAlias` in sufficit-base),
  enabled per extension; it authenticates with the same password and lands in
  the same GUID AOR. Never use the legacy title for this.
- Password: that endpoint's actual password, read through the API when the
  requester asks for it (delivery follows
  [Credentials and secrets](../SKILL.md#credentials-and-secrets)); never
  substitute the customer default or another endpoint.
- Extension `title`/friendly number, customer `contextId` and linked Identity
  `userId` are different identifiers. New extensions have the short number as
  title (`6001`); a ten-digit legacy title exists only on old extensions. Neither
  is this PJSIP login: `6001` is a number to dial, not the registration identity.
- Naming in answers and reports: customer (name or contextId) + extension number
  (`6001`). The ten-digit legacy title (`000…`) is only the old chan_sip login of
  devices not yet reprovisioned, and the three-digit customer code inside it is
  being retired: use neither to name anything nor as a login in new setups.

Resolve GET `/Telephony/EndPoint/ById?id=<endpoint GUID>` or the scoped extension
list. A known legacy title can be resolved with GET
`/Telephony/EndPoint/ByExtension?extension=<title>`; verify the returned `contextid`.
Derive the login from `id`, not a guessed prefix or customer GUID. If a supplied
"context GUID" resolves to an endpoint, obtain its owning context through the API.
A GUID is not a context merely because it has GUID syntax.

Example: endpoint id `0f8fad5b-d9cb-469f-a165-70867728950e` registers as
`0f8fad5bd9cb469fa16570867728950e`, even if its title is numeric. Do not ask the
technician to copy an ID that the authorized API already returns unambiguously.

Port 26499 (numeric title as user) is legacy chan_sip, kept only for old devices
not yet reprovisioned; never configure it on a new or reprovisioned device. A
missing chan_sip peer is expected and does not establish a PJSIP failure. SIP/PJSIP creation flags do not change the
canonical PJSIP registration username; do not disable a protocol to fix a login.
An explicitly verified server may accept UDP too; do not diagnose credentials
from a transport label alone. New setup follows the native TCP profile.

## Read the failure at the correct layer

1. Confirm the endpoint and owner, then host, protocol/port, registration user,
   auth login and the actual AOR. Treat screenshot OCR as a hint: validate the
   official hostname rather than repeating a misspelling as configuration.
2. Distinguish challenged authentication from its outcome. InvalidPassword or a
   phone's "Senha incorreta" does not prove a person mistyped the password:
   wrong driver, account/auth identity or realm can also invalidate the digest.
3. A GUID-named endpoint/AOR/auth is normal. `AOR '' not found` or404 with a
   numeric PJSIP user first calls for correcting the device identity. Do not
   declare corrupt AOR generation or ask engineering to rename GUIDs until the
   canonical profile was actually used and server evidence still shows a defect.
4. The API helper can redact `password` as a marker. A redacted/masked string,
   even with the expected length, is NOT a password and cannot be compared with
   the technician's value. State that comparison is unavailable. Never disable
   masking, inspect token files or read raw secrets just to bypass this boundary.
5. Offer the complete verified device profile, keeping the existing secret. Do
   not reset credentials, recreate the endpoint, edit generated files or touch
   another driver to compensate for an untested client configuration. If the
   technician retries with the canonical account, correlate time/endpoint and
   actual registration state; a config read alone does not prove registration.

For a requested SIP password, follow
[Credentials and secrets](../SKILL.md#credentials-and-secrets). If the API
returns only a masked marker, report that the value is unavailable. Never
present a marker as a password or bypass masking. An exposed password does
not authorize rotation. For a requested change, follow
[provisioning](provisioning.md#customer-default-password-and-later-changes).

## Current state and historical claims

A current endpoint/auth/AOR read proves current configuration only. A failed lookup
using the numeric legacy title does not prove that the canonical GUID endpoint
was absent at that time. Do not date a repair or attribute it to a person without
an actual change/audit record. SuccessfulAuth alone does not prove REGISTER
completion; correlate the correct account, time and current contact evidence.
Qualify state, registration/contact state and working calls remain distinct.
`NonQual` on a PJSIP extension contact means device monitoring is off for that
extension, not a fault; turn it on through the `qualify` field when dead
contacts must be detected (see [preferences](preferences.md#device-monitoring-qualify)).

## Device identity sent as the domain

If chan_sip REGISTERs arrive with `AccountID="<server host>"` (for example the
PBX domain) and `InvalidPassword`, the device is sending the domain as its
user. On Huawei ONTs this is the SIP line **URI** field. Set URI, register user
and auth user to the same login the line uses (on a legacy chan_sip line still
on 26499, its numeric title) and expect `SuccessfulAuth` with that AccountID on
the next REGISTER; do not reset the password first. When reprovisioning, move
the line to the PJSIP profile above (GUID or short login alias, port 26498).
