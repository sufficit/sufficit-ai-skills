# Gateway, OAuth, preferences, rate limits and runtime settings

[Gateway settings](settings.md) · [Operations](settings.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`CablePolicy`](#cablepolicy) · [`CableSettings`](#cablesettings) · [`DeletedSetting`](#deletedsetting)
- [`GatewaySettings`](#gatewaysettings) · [`MessageDefaults`](#messagedefaults) · [`MessageSettings`](#messagesettings)
- [`MinMax`](#minmax) · [`OAuthEffective`](#oautheffective) · [`OAuthReadiness`](#oauthreadiness)
- [`OAuthSettings`](#oauthsettings) · [`OAuthTest`](#oauthtest) · [`Preference`](#preference)
- [`Preferences`](#preferences) · [`RateLimits`](#ratelimits) · [`RateOverride`](#rateoverride)
- [`RatePolicy`](#ratepolicy) · [`RateSession`](#ratesession) · [`Restart`](#restart)
- [`ScopedSettings`](#scopedsettings) · [`Setting`](#setting) · [`api.RuntimeLimitsRequest`](#apiruntimelimitsrequest)
- [`api.runtimeLimitsResponse`](#apiruntimelimitsresponse) · [`runtimelimits.Field`](#runtimelimitsfield) · [`runtimelimits.Response`](#runtimelimitsresponse)

## CablePolicy

| Field | Type | Presence |
| --- | --- | --- |
| `presence_disconnect_grace_seconds` | integer | Required |

## CableSettings

| Field | Type | Presence |
| --- | --- | --- |
| `effective` | `CablePolicy` | Required |
| `defaults` | `CablePolicy` | Required |
| `bounds` | `MinMax` | Required |
| `propagation_seconds` | integer | Required |

## DeletedSetting

| Field | Type | Presence |
| --- | --- | --- |
| `deleted` | boolean | Required |
| `key` | string | Required |
| `contextid` | string | Required |
| `userid` | string | Required |

## GatewaySettings

| Field | Type | Presence |
| --- | --- | --- |
| `env` | `MessageDefaults` | Required |
| `global` | `MessageSettings` | Required |

## MessageDefaults

| Field | Type | Presence |
| --- | --- | --- |
| `store_retention_days` | integer | Required |
| `dispatch_types` | string | Required |
| `profile_picture_cache_seconds` | integer | Required |

## MessageSettings

| Field | Type | Presence |
| --- | --- | --- |
| `store_retention_days` | integer | Optional |
| `dispatch_types` | string | Optional |
| `profile_picture_cache_seconds` | integer | Optional |

## MinMax

| Field | Type | Presence |
| --- | --- | --- |
| `min` | integer | Required |
| `max` | integer | Required |

## OAuthEffective

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Required |
| `provider_url` | string | Required |
| `client_id` | string | Required |
| `redirect_uri` | string | Required |
| `scopes` | Array of string or null | Required |
| `resource_url` | string | Required |
| `client_secret_configured` | boolean | Required |
| `auto_provision` | boolean | Required |
| `context_claim_mapping_enabled` | boolean | Required |
| `context_claim_names` | Array of string | Required |
| `context_claim_entry_pattern` | string | Required |
| `claim_role_mappings` | Map of string | Required |

## OAuthReadiness

| Field | Type | Presence |
| --- | --- | --- |
| `ready` | boolean | Required |
| `active` | boolean | Required |
| `missing` | Array of string | Required |

## OAuthSettings

| Field | Type | Presence |
| --- | --- | --- |
| `effective` | `OAuthEffective` | Required |
| `override_configured` | boolean | Required |
| `sources` | Map of string | Required |
| `status` | `OAuthReadiness` | Required |

## OAuthTest

| Field | Type | Presence |
| --- | --- | --- |
| `checked_at` | date-time | Required |
| `latency_ms` | integer | Required |
| `issuer` | string | Required |
| `authorization_endpoint` | string | Required |
| `token_endpoint` | string | Required |
| `userinfo_endpoint` | string | Required |

## Preference

| Field | Type | Presence |
| --- | --- | --- |
| `key` | string | Required |
| `category` | string | Required |
| `label` | string | Required |
| `description` | string | Optional |
| `type` | string | Required |
| `restartRequired` | boolean | Required |
| `scoped` | boolean | Required |
| `environmentOverride` | boolean | Optional |

## Preferences

| Field | Type | Presence |
| --- | --- | --- |
| `catalog` | Array of `Preference` | Required |
| `environment` | Map of JSON value | Required |

## RateLimits

| Field | Type | Presence |
| --- | --- | --- |
| `scope` | string | Required |
| `revision` | integer | Required |
| `defaults` | `RatePolicy` | Required |
| `global` | `RatePolicy` | Required |
| `override` | `RateOverride` | Required |
| `effective` | `RatePolicy` | Required |
| `session` | `RateSession` | Optional |

## RateOverride

| Field | Type | Presence |
| --- | --- | --- |
| `api_read_rpm` | integer | Optional |
| `api_login_rpm` | integer | Optional |
| `api_mutation_rpm` | integer | Optional |
| `api_admin_rpm` | integer | Optional |
| `outbound_observe_only` | boolean | Optional |
| `outbound_enabled` | boolean | Optional |
| `outbound_session_rpm` | integer | Optional |
| `outbound_session_burst` | integer | Optional |
| `outbound_recipient_rpm` | integer | Optional |
| `outbound_recipient_burst` | integer | Optional |
| `outbound_max_wait_ms` | integer | Optional |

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

## RateSession

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Required |
| `token` | string | Required |

## Restart

| Field | Type | Presence |
| --- | --- | --- |
| `accepted` | boolean | Required |
| `already_running` | boolean | Required |
| `mode` | string | Required |
| `phase` | string | Required |
| `reason` | string | Optional |
| `wait_reason` | string | Optional |
| `started_at` | date-time | Optional |
| `deadline` | date-time | Optional |
| `remaining_seconds` | integer | Required |
| `active_calls` | integer | Required |
| `sessions_with_calls` | integer | Required |
| `unmapped_calls` | integer | Required |
| `pending_sessions` | integer | Required |
| `pending_outbound` | integer | Required |
| `pending_events` | integer | Required |
| `pending_handlers` | integer | Required |
| `pending_dispatch` | integer | Required |
| `quiesce_failures` | integer | Required |
| `last_error` | string | Optional |

## ScopedSettings

| Field | Type | Presence |
| --- | --- | --- |
| `contextid` | string | Required |
| `userid` | string | Required |
| `items` | Array of `Setting` or null | Required |

## Setting

| Field | Type | Presence |
| --- | --- | --- |
| `key` | string | Required |
| `value` | string | Required |
| `contextid` | string | Optional |
| `userid` | string | Optional |
| `created_at` | date-time | Required |
| `updated_at` | date-time | Required |

## api.RuntimeLimitsRequest

| Field | Type | Presence |
| --- | --- | --- |
| `overrides` | object | Unspecified |

## api.runtimeLimitsResponse

| Field | Type | Presence |
| --- | --- | --- |
| `result` | `runtimelimits.Response` | Unspecified |
| `success` | boolean | Unspecified |

## runtimelimits.Field

| Field | Type | Presence |
| --- | --- | --- |
| `activation` | string | Unspecified |
| `category` | string | Unspecified |
| `configured` | JSON value | Unspecified |
| `default` | JSON value | Unspecified |
| `effective` | JSON value | Unspecified |
| `environment` | string | Unspecified |
| `key` | string | Unspecified |
| `max` | integer | Unspecified |
| `min` | integer | Unspecified |
| `restart_required` | boolean | Unspecified |
| `source` | string | Unspecified |
| `type` | string | Unspecified |
| `unit` | string | Unspecified |

## runtimelimits.Response

| Field | Type | Presence |
| --- | --- | --- |
| `fields` | Array of `runtimelimits.Field` | Unspecified |
| `overrides` | object | Unspecified |
| `restart_required` | boolean | Unspecified |
| `revision` | integer | Unspecified |
