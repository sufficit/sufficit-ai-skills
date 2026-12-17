# Pairing, session state, disconnections and rate limits

[Sessions and pairing](sessions.md) · [Operations](sessions.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`DisconnectReset`](#disconnectreset) · [`DisconnectStats`](#disconnectstats) · [`OutboundRateObservation`](#outboundrateobservation)
- [`Pairing`](#pairing) · [`PhotoResult`](#photoresult) · [`RateBucket`](#ratebucket)
- [`RateDecision`](#ratedecision) · [`RatePolicy`](#ratepolicy) · [`Result`](#result)
- [`Session`](#session) · [`SessionCompat`](#sessioncompat)

## DisconnectReset

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `token` | string | Required |
| `reset_at` | date-time | Required |

## DisconnectStats

| Field | Type | Presence |
| --- | --- | --- |
| `total` | integer | Required |
| `recent` | integer | Required |
| `last_at` | date-time | Optional |
| `recent_times` | Array of date-time | Optional |
| `reset_at` | date-time | Optional |

## OutboundRateObservation

| Field | Type | Presence |
| --- | --- | --- |
| `available` | boolean | Required |
| `mode` | string | Required |
| `generation` | string | Required |
| `sampled_at` | date-time | Required |
| `last_exceeded_at` | date-time or null | Required |
| `max_delay_ms` | integer | Required |
| `decisions` | Array of `RateDecision` or null | Required |
| `buckets` | Array of `RateBucket` or null | Required |
| `policy` | `RatePolicy` | Required |

## Pairing

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |
| `connected` | boolean | Optional |
| `token` | string | Optional |
| `wid` | string | Optional |
| `qrcode` | string | Optional |
| `rawcode` | string | Optional |
| `pairCode` | string | Optional |
| `formatted` | string | Optional |
| `method` | string | Optional |
| `format` | string | Optional |

## PhotoResult

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |
| `pictureId` | string | Optional |

## RateBucket

| Field | Type | Presence |
| --- | --- | --- |
| `at` | integer | Required |
| `decisions` | Array of `RateDecision` or null | Required |

## RateDecision

| Field | Type | Presence |
| --- | --- | --- |
| `scope` | string | Required |
| `outcome` | string | Required |
| `count` | integer | Required |

## RatePolicy

| Field | Type | Presence |
| --- | --- | --- |
| `api_read_rpm` | integer | Required |
| `api_login_rpm` | integer | Required |
| `api_mutation_rpm` | integer | Required |
| `api_admin_rpm` | integer | Required |
| `outbound_observe_only` | boolean | Required |
| `outbound_enabled` | boolean | Required |
| `outbound_session_rpm` | integer | Required |
| `outbound_session_burst` | integer | Required |
| `outbound_recipient_rpm` | integer | Required |
| `outbound_recipient_burst` | integer | Required |
| `outbound_max_wait_ms` | integer | Required |

## Result

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |

## Session

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Optional |
| `token` | string | Required |
| `wid` | string | Required |
| `contextid` | string | Required |
| `host` | string | Required |
| `state` | string | Required |
| `stateCode` | integer | Required |
| `verified` | boolean | Required |
| `devel` | boolean | Required |
| `manually_stopped` | boolean | Required |
| `user` | string | Required |
| `user_id` | string | Optional |
| `timestamp` | date-time | Required |
| `startTime` | date-time | Required |
| `lastUpdate` | date-time | Required |
| `diagnostic` | `models.QpConnectionDiagnostic` or null | Required |
| `disconnect_stats` | `DisconnectStats` or null | Required |
| `uptimeSeconds` | integer | Required |
| `dispatchCount` | integer | Required |
| `webhookCount` | integer | Required |
| `rabbitmqCount` | integer | Required |
| `hasDispatching` | boolean | Required |
| `hasWebhooks` | boolean | Required |
| `hasRabbitMQ` | boolean | Required |
| `platform` | string | Required |
| `whatsappAccountType` | string | Required |
| `whatsappBusinessName` | string | Required |
| `whatsappPushName` | string | Required |
| `isBusiness` | boolean | Required |
| `listsSupported` | boolean | Required |
| `groups` | boolean or null | Required |
| `broadcasts` | boolean or null | Required |
| `readReceipts` | boolean or null | Required |
| `deliveryReceipts` | boolean or null | Required |
| `calls` | integer or null | Required |
| `calls_effective` | integer | Required |
| `calls_policy` | string | Required |
| `calls_source` | string | Required |
| `calls_locked` | boolean | Required |
| `messages` | boolean or null | Required |
| `messages_effective` | boolean | Required |
| `messages_source` | string | Required |
| `messages_locked` | boolean | Required |
| `server_message_policies` | Map of boolean | Required |
| `readupdate` | boolean or null | Required |
| `direct` | boolean or null | Required |
| `sip_register_enabled` | boolean or null | Required |
| `sip_register_password_set` | boolean | Required |
| `voip_mode` | string | Required |
| `presence` | string | Required |
| `presence_effective` | string | Required |
| `presence_source` | string | Required |
| `presence_locked` | boolean | Required |
| `server_presence` | string | Required |
| `store_retention_days` | integer or null | Optional |
| `dispatch_types` | string | Optional |
| `historysyncdays` | integer | Optional |
| `runtimeHost` | string | Optional |
| `runtimeStale` | boolean | Optional |
| `connection_health` | `whatsapp.ConnectionHealth` | Optional |
| `outbound_rate_observation` | `OutboundRateObservation` | Optional |

## SessionCompat

| Field | Type | Presence |
| --- | --- | --- |
| `session` | `Session` | Required |
| `server` | `Session` | Required |
| `_server` | string | Required |
