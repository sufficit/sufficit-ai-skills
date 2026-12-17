# Events, diagnostics, dispatch and WhatsApp state

[Sessions and pairing](sessions.md) · [Operations](sessions.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`api.InfoCreateRequest`](#apiinfocreaterequest) · [`api.InformationResponse`](#apiinformationresponse) · [`api.SessionEventsResponse`](#apisessioneventsresponse)
- [`models.QpConnectionDiagnostic`](#modelsqpconnectiondiagnostic) · [`models.QpDispatching`](#modelsqpdispatching) · [`models.QpMetadata`](#modelsqpmetadata)
- [`models.QpResponse`](#modelsqpresponse) · [`models.QpSessionEvent`](#modelsqpsessionevent) · [`models.QpTimestamps`](#modelsqptimestamps)
- [`models.QpWhatsappSession`](#modelsqpwhatsappsession) · [`whatsapp.CallPolicy`](#whatsappcallpolicy) · [`whatsapp.ConnectionHealth`](#whatsappconnectionhealth)
- [`whatsapp.NullableCallPolicy`](#whatsappnullablecallpolicy) · [`whatsapp.VoIPMode`](#whatsappvoipmode) · [`whatsapp.WhatsappBoolean`](#whatsappwhatsappboolean)

## api.InfoCreateRequest

| Field | Type | Presence |
| --- | --- | --- |
| `broadcasts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `calls` | `whatsapp.NullableCallPolicy` | Unspecified |
| `contextid` | string | Unspecified |
| `deliveryreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `devel` | boolean | Unspecified |
| `direct` | `whatsapp.WhatsappBoolean` | Unspecified |
| `groups` | `whatsapp.WhatsappBoolean` | Unspecified |
| `messages` | `whatsapp.WhatsappBoolean` | Unspecified |
| `presence` | string | Unspecified |
| `readreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `readupdate` | `whatsapp.WhatsappBoolean` | Unspecified |
| `sip_register_enabled` | `whatsapp.WhatsappBoolean` | Unspecified |
| `sip_register_password` | string | Unspecified |

## api.InformationResponse

| Field | Type | Presence |
| --- | --- | --- |
| `_server` | string | Unspecified |
| `connection_health` | `whatsapp.ConnectionHealth` | Unspecified |
| `debug` | Array of string | Unspecified |
| `diagnostic` | `models.QpConnectionDiagnostic` | Unspecified |
| `server` | `models.QpWhatsappSession` | Unspecified |
| `session` | `models.QpWhatsappSession` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |
| `version` | string | Unspecified |

## api.SessionEventsResponse

| Field | Type | Presence |
| --- | --- | --- |
| `active_restriction` | `models.QpConnectionDiagnostic` | Unspecified |
| `diagnostic` | `models.QpConnectionDiagnostic` | Unspecified |
| `events` | Array of `models.QpSessionEvent` | Unspecified |
| `next_cursor` | string | Unspecified |
| `session_id` | string | Unspecified |

## models.QpConnectionDiagnostic

| Field | Type | Presence |
| --- | --- | --- |
| `code` | string | Unspecified |
| `disconnect_cause` | string | Unspecified |
| `disconnect_details` | string | Unspecified |
| `force_manual_refresh` | boolean | Unspecified |
| `logout_reason` | string | Unspecified |
| `message` | string | Unspecified |
| `occurred_at` | string | Unspecified |
| `pair_code_retryable` | boolean | Unspecified |
| `pair_code_stage` | string | Unspecified |
| `requires_reauth` | boolean | Unspecified |
| `restriction_expires_at` | string | Unspecified |
| `restriction_type` | string | Unspecified |
| `suggested_action` | string | Unspecified |

## models.QpDispatching

| Field | Type | Presence |
| --- | --- | --- |
| `broadcasts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `call_policy` | `whatsapp.NullableCallPolicy` | Unspecified |
| `connection_string` | string | Unspecified |
| `deliveryreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `direct` | `whatsapp.WhatsappBoolean` | Unspecified |
| `extra` | JSON value | Unspecified |
| `failure` | string | Unspecified |
| `forwardinternal` | boolean | Unspecified |
| `groups` | `whatsapp.WhatsappBoolean` | Unspecified |
| `historysyncdays` | integer | Unspecified |
| `id` | string | Unspecified |
| `messages` | `whatsapp.WhatsappBoolean` | Unspecified |
| `owner_user_id` | string | Unspecified |
| `presence` | string | Unspecified |
| `readreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `readupdate` | `whatsapp.WhatsappBoolean` | Unspecified |
| `success` | string | Unspecified |
| `timestamp` | string | Unspecified |
| `trackid` | string | Unspecified |
| `type` | string | Unspecified |
| `voipmode` | `whatsapp.VoIPMode` | Unspecified |

## models.QpMetadata

Map of JSON value

## models.QpResponse

| Field | Type | Presence |
| --- | --- | --- |
| `debug` | Array of string | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## models.QpSessionEvent

| Field | Type | Presence |
| --- | --- | --- |
| `diagnostic` | `models.QpConnectionDiagnostic` | Unspecified |
| `id` | string | Unspecified |
| `occurred_at` | string | Unspecified |
| `session_id` | string | Unspecified |
| `type` | string | Unspecified |

## models.QpTimestamps

| Field | Type | Presence |
| --- | --- | --- |
| `event` | string | Unspecified |
| `message` | string | Unspecified |
| `start` | string | Unspecified |
| `update` | string | Unspecified |

## models.QpWhatsappSession

| Field | Type | Presence |
| --- | --- | --- |
| `broadcasts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `call_policy` | `whatsapp.NullableCallPolicy` | Unspecified |
| `contextid` | string | Unspecified |
| `deliveryreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `devel` | boolean | Unspecified |
| `direct` | `whatsapp.WhatsappBoolean` | Unspecified |
| `dispatchTypes` | string | Unspecified |
| `dispatching` | Array of `models.QpDispatching` | Unspecified |
| `groups` | `whatsapp.WhatsappBoolean` | Unspecified |
| `historysyncdays` | integer | Unspecified |
| `host` | string | Unspecified |
| `id` | string | Unspecified |
| `manually_stopped` | boolean | Unspecified |
| `messages` | `whatsapp.WhatsappBoolean` | Unspecified |
| `metadata` | `models.QpMetadata` | Unspecified |
| `presence` | string | Unspecified |
| `readreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `readupdate` | `whatsapp.WhatsappBoolean` | Unspecified |
| `reconnect` | boolean | Unspecified |
| `sip_register_enabled` | `whatsapp.WhatsappBoolean` | Unspecified |
| `storeRetentionDays` | integer | Unspecified |
| `timestamp` | string | Unspecified |
| `timestamps` | `models.QpTimestamps` | Unspecified |
| `token` | string | Unspecified |
| `user` | string | Unspecified |
| `user_id` | string | Unspecified |
| `verified` | boolean | Unspecified |
| `voipmode` | `whatsapp.VoIPMode` | Unspecified |
| `wid` | string | Unspecified |

## whatsapp.CallPolicy

integer

## whatsapp.ConnectionHealth

| Field | Type | Presence |
| --- | --- | --- |
| `keepalive_failures` | integer | Unspecified |
| `observed_at` | string | Unspecified |
| `reason` | string | Unspecified |
| `send_failures` | integer | Unspecified |
| `status` | string | Unspecified |

## whatsapp.NullableCallPolicy

| Field | Type | Presence |
| --- | --- | --- |
| `policy` | `whatsapp.CallPolicy` | Unspecified |
| `valid` | boolean | Unspecified |

## whatsapp.VoIPMode

string

## whatsapp.WhatsappBoolean

integer
