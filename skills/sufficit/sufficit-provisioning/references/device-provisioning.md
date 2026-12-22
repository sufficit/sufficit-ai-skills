# Device auto-provisioning (phones and intercoms by MAC)

Device provisioning is not extension creation. Creating an extension
(see the sufficit-telephony-extensions skill) produces SIP credentials; device
provisioning lets a physical phone or softphone download a configuration file
that already carries those credentials. Use this reference when a request
mentions provisionamento/autoprovisionamento, MAC, TFTP, "servidor de
provisionamento", a phone model (Intelbras TIP 125i, Grandstream, Cisco) or a
Linphone QR code.

## Preferred registration stack

Since 2026-12-08 hardware provisioning always delivers the PJSIP profile: the
PJSIP endpoint exists for every extension and the `tech_pjsip` flag is no longer
consulted (see sufficit-telephony-extensions, "Legacy technology fields"). Do not ask the
technician to choose SIP versus PJSIP.
By default, Account/User and authentication Login use endpoint id in GUID N format; host
voip.sufficit.com.br, port 26498, default TCP (UDP only when the model requires it). Use the actual configured PjsipServer
if it differs. Keep the existing extension secret and friendly dial number. Never
use the ten-digit legacy title (`000…`) as user/login in a new configuration.
HTTP/HTTPS/TFTP download transport is separate from the SIP account transport.

The maintained physical profiles (Intelbras TIP125, Grandstream V1, Cisco SEP)
now select this PJSIP profile; Linphone already did. They must not combine a GUID
account with a legacy SipServerSecondary/26499 fallback. A secondary is allowed
only when explicitly configured as another compatible PJSIP server.

This is not authorization to disable SIP globally, rotate passwords or migrate
unrelated devices; never use direct SQL or generated-file edits.

A model that cannot hold the 32-character GUID registers with the extension's short
login alias: 10 digits in `0010000000`–`0099999999`, same password, enabled per
extension by whoever manages the customer's extensions. Without it enabled there is
no profile for an extension whose title is the short number (`6001`): the renderer
refuses rather than hand out the legacy title. Enable the short login first.

### Devices that need the short login (10 digits)

| Device | Why | What to set |
| --- | --- | --- |
| Cisco SEP | 31-character account limit | Automatic (model limit); enable the short login |
| Intelbras ATA 200 | 31-character account limit | Automatic (model limit); enable the short login |
| Intelbras TIP 120 (firmware 2.x) | Downloads the GUID/TCP profile but never registers anywhere, although the manual allows 50 characters and TCP (seen 2026-12-15; it worked with a 10-digit user over UDP) | Register it as model `Intelbras/TIP120`: it asks for the TIP 125i file, the registered model renders it (short login only, UDP by default), and saving the device enables the extension's short login through the Endpoints API |
| Any other phone whose user field holds fewer than 32 characters | Truncates or rejects the GUID | Device field "Usuário SIP" = "Login curto" (`account_max_length=20`); saving it also enables the short login |

Recognize the TIP 120 case by a delivered configuration followed by no
REGISTER from that device on any node. A TFTP `transfer-failed` right after a
`delivered` for the same file is usually the phone repeating its read request: the
first transfer completed. Public page: [wiki — Aparelhos que exigem login curto](https://wiki.sufficit.com.br/Sufficit/Telephony/short-login.html).

Verify provisioning download and registration on the selected stack separately. A
saved device, enabled checkbox or delivered document alone does not prove which
stack the phone used. Do not fetch a customer's credential-bearing configuration
to inspect it. If the serving node still runs an old SIP-only renderer, report
that publication gap instead of blaming the device or changing its password.

## Server

- Public host: `provisioning.sufficit.com.br`. The same service runs on the
  three *-apps nodes; the public name resolves to one of them.
- Transports, all serving the same generated file:
  - TFTP: UDP 69.
  - HTTP: port 80.
  - HTTPS: port 443 and port 26511 (both with a valid public certificate).
- Device downloads use **no authentication**. The file is generated at request
  time from the registered MAC, so it carries the extension secret.

## Paths by model

The device appends its own MAC (12 hex digits, no separators). Ask only for the
base path; never ask the technician to type the MAC into the path.

| Model (catalog) | Requested file | Path field to configure |
|-----------------|----------------|-------------------------|
| Intelbras TIP125i (registered as "TIP 125") | `intelbras/tip125i/<MAC>.xml` | `intelbras/tip125i/` |
| GrandStream V1 | `grandstream/v1/cfg<mac>.xml` | `grandstream/v1/` |
| Cisco SEP | `SEP<MAC>.cnf.xml` (TFTP root) | server only |
| Linphone softphone | `/linphone/configuration` (installation, not MAC) | QR code / link |

Read the live list with `GET /api/management/v1/catalog/models` before claiming
a model is unsupported. Requests for generic files such as `tip125system.xml`
answer 204; that is normal and not a failure.

Answering "which values do I put in the device" for a TIP 125i: protocol HTTPS,
server `provisioning.sufficit.com.br` (port 443 is the default; 26511 also
works), path `intelbras/tip125i/`, authentication none. HTTP on 80 and TFTP
on 69 are valid alternatives. Port 26511 is not required. If the device has a
separate port field, fill it consistently with the protocol chosen.

## Management API (provisioning target of the authenticated helper)

All calls are scoped by customer context; an absent device in another
customer's scope returns 404, which is not proof that the MAC is unknown.

- `GET /api/management/v1/devices?search=<MAC or extension digits>&take=20`
  (optional `context_id`, `vendor`, `model`, `enabled`). Summary includes
  `contextId`, `extensionId`, `extensionNumber`, `enabled`, `lastRequestAt`,
  `lastDelivered`.
- `GET /api/management/v1/devices/{MAC}`: vendor, model, displayName and the
  properties `context_id`, `extension_id`, `extension_number`, `enabled`,
  `match`. Secret properties are never returned.
- `GET /api/management/v1/diagnostics/requests?mac=<MAC>&take=20`: download
  attempts of registered devices with `requestedFile`, `client` (device public
  IP), `transport` (`tftp`/`http`/`https`), `outcome`, `detail`, `matched`,
  `delivered`, `timestamp` (UTC). Filters: `mac`, `client=<IP>`,
  `outcome=<slug>`, `transport=<tftp|http|https>`, `since=<UTC ISO time>`,
  `delivered`. Add `unregistered=true` to see requests with no registered
  device (unknown MAC, wrong path, static files). Rows written before
  2026-11-11 18:20 UTC have no transport/outcome.
- `GET /api/management/v1/diagnostics/summary?window_hours=24`: totals.
- `GET /api/management/v1/diagnostics/policy?mac=<MAC>&test_ip=<IP>`: networks
  learned for the device and whether that public IP would be accepted now.
- `DELETE /api/management/v1/diagnostics/policy/networks?mac=<MAC>`: forgets the
  learned networks. The next valid download is accepted from any network and
  becomes the new reference. Returns 409 when the device uses a fixed list
  (`Enforcing`), which an administrator maintains by hand.
- `GET /api/management/v1/discoveries?window_hours=24`: physical MACs that
  requested a file but are not registered, and Linphone installations without
  an extension. Use it when the technician does not know the MAC.
- `PUT /api/management/v1/devices/{MAC}` registers or updates a device:
  `{"vendor","model","displayName","description","properties":{"context_id",
  "extension_id","extension_number","enabled":"true"}}`. Properties are merged,
  not replaced. This is a business write: do it only when an authorized person
  asked for that MAC and that extension, after confirming the extension belongs
  to the same customer and resolving existing device links as described below. Follow the
  existing naming (Intelbras / "TIP 125", displayName = full extension number)
  and re-read the device afterwards. Never move a MAC already linked to
  another customer; report it instead.

## Choose a model and resolve existing links

Prefer an explicit model or an exact-MAC record. When it is not supplied, use the
MAC OUI/vendor, known devices with that prefix, customer fleet and correlated
request/profile evidence to choose the most plausible supported catalog model.
The owner's policy is to register that provisional model first and ask for
confirmation afterwards, minimizing blocking questions. An OUI is useful evidence
for the inference, not proof of the exact hardware model. A requested path shows
the profile requested; an extension's User-Agent is not automatically tied to a
physical MAC merely because its extension or public NAT address matches.

Proceed with the already authorized MAC/customer/extension operation using the
best supported inference. In the short completion message, name the assumed
model and its basis, then ask the technician to confirm/correct it. Do not label
it confirmed or wait for a model answer before registering the plausible profile.
A reply authorizing replacement is enough to continue that replacement with a
provisional model; keep the pending model confirmation explicit. Re-read after
any subsequent model correction. If there is no plausible supported profile or
evidence conflicts materially, ask the missing detail rather than inventing one.
Never infer a different target MAC, customer or extension from a model guess.

The current properties-based management contract permits multiple devices linked
to one extension; the historical unique extension_id index was removed. Do not
claim "one device per extension" as a system restriction. Inspect all existing
links, enabled flags and pagination. If the request does not distinguish addition
from replacement and an active device exists, ask that one decision. Addition
keeps existing links. For an authorized replacement, first create/update the new
MAC with the explicit or provisionally inferred model and re-read its
customer/extension/enabled state, then
disable only the explicitly replaced old MAC; retain its record. If either step
fails or its reply is lost, re-read both records before another write and report
the partial state. Never disable all devices found on that extension.

## Acting for the technician

When a technician installs or configures a device, do the provisioning work
for them instead of asking them to operate the server:

1. **Find the device.** Ask for nothing you can read. List what appeared
   recently: `GET .../discoveries?window_hours=24` (unregistered MACs with
   model, public IP, first/last seen and request count) and
   `GET .../diagnostics/requests?unregistered=true&since=<UTC>&take=50`.
   Correlate by the time the technician says they configured it and by the
   site's public IP (the `client` of the customer's other devices, or the
   address its registered SIP extensions come from). Several candidates or no
   candidate: show what you saw (model, MAC, IP, time) and ask which one, or
   ask for the MAC on the label. Never pick a target MAC by guess.
   MACs made of zeros or other obvious placeholders (`000000000000`,
   `0000000000AA`) are test requests, not devices: mention them only as such.
2. **Register it** (authorized business write, see the PUT contract above):
   resolve the target extension through the EndPoints API of the same
   customer (GUID, full number), inspect existing links and confirm the MAC is not
   linked to another customer. Resolve model and replacement/addition below before
   PUT, then re-read.
3. **Trigger the authorized action.** Read the device command catalog and use the supported remote sync or reboot. Ask for local interaction only if remote execution is unavailable or the device requires it. Follow [device commands and firmware](device-commands-and-firmware.md).
4. **Verify:** start at the [Blazor diagnosis by MAC](device-commands-and-firmware.md#read-diagnostics-by-mac-in-blazor). Use `GET .../diagnostics/requests?mac=<MAC>&since=<UTC>` to inspect the configuration history and report
   transport, outcome and time. Then check the SIP registration of the
   extension separately. Report each step as verified or not verified.

## Diagnosing failures

Read the requests for the MAC, then for the site IP (`client=<IP>` with and
without `unregistered=true`) in the window of the test. Map what you see:

| Evidence | Meaning | Next step |
|----------|---------|-----------|
| No request at all from the device or site IP | The device is not reaching the server: wrong server name, protocol/port, path field empty, provisioning disabled on the device, DNS or firewall at the site | Ask for the exact values on the device screen and compare with the table above; HTTPS 443 is the safest choice |
| `outcome=no-model` | Path does not match any model (typo, wrong folder or file name; letter case does not matter) | Show the `requestedFile` received next to the expected pattern |
| `outcome=device-unresolved` | MAC not registered, disabled or without extension | Register or fix the link (Acting for the technician, step 2) |
| `outcome=policy-blocked` | Credentials withheld: the public IP belongs to an internet provider not known for this device nor for the customer's other devices (`detail`) | Follow [Release a blocked network](#release-a-blocked-network) |
| `outcome=credential-error` / `credential-missing` | The extension secret could not be read | Check the extension exists and is enabled; otherwise engineering |
| `outcome=empty` | The model produced no document | Engineering |
| `outcome=delivered` then `transfer-failed` (tftp) | The generated file was handed to TFTP and the transfer failed | Check the error detail and service log. A static firmware transfer can produce a standalone transfer-failed row without a MAC. Correlate by time and path before attributing it to a device |
| `outcome=delivered` over http/https, extension not registered | Provisioning worked; the problem is SIP registration | Diagnose registration (credentials, network), not provisioning |
| Many `static`/204 rows for generic files (e.g. `tip125system.xml`) | Normal model housekeeping | Ignore |
| 5xx on device or management routes | Server failure | Report status and time; engineering |

### Release a blocked network

A device is accepted from any address of an internet provider already seen on it
or on another device of the same customer. An IP change inside the same provider
is not blocked. A block usually means the customer changed provider or moved the
device; it can also be someone else using that MAC.

1. List the refusals with `GET .../diagnostics/requests?mac=<MAC>&outcome=policy-blocked`
   and note `client` (origin IP), time and `detail` (known networks).
2. Check with `GET .../diagnostics/policy?mac=<MAC>&test_ip=<client>`.
3. Confirm that the new network belongs to the customer: an extension of that
   customer is registered from the same public IP, or an authorized contact
   confirms the change of provider or location. A blocked request alone is not
   confirmation.
4. If confirmed and your access allows it, call `DELETE .../policy/networks` for
   one device that is online on the new network. Without write access, send the
   MAC, origin IP and evidence to an administrator.
5. Restart or resync that device soon after, because until its next delivery it
   accepts any network. Verify a new `outcome=delivered` from the expected IP.
   The customer's other devices are then accepted from that provider, without
   clearing each one.
6. If the network is not confirmed, clear nothing and report the MAC, origin IP
   and times.

General rules:

- A request from a MAC proves only that device; resolve MAC to customer and
  extension before attributing it to the technician's device.
- `delivered=true` alone, on rows without `transport`, says nothing about the
  protocol or port the device used.
- Delivered configuration is not SIP registration, and registration is not a
  working call. Check each separately.
- Times in the API are UTC; convert to Brasília when talking to people.

## Boundaries

- Never download a device configuration yourself to "test" it and never paste
  its content: it contains the SIP secret. Use the management API evidence.
- Do not change server, port, certificate or nginx; those are engineering.
- When the API is unavailable (5xx on every route), report the outage with the
  exact status and time instead of telling the technician the values are wrong.
