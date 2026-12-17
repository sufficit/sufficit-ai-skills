# Environment, authorization, connectivity and databases

[Health, capabilities, audit and jobs](system.md) · [Operations](system.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`environment.APISettings`](#environmentapisettings) · [`environment.AuthorizationSettings`](#environmentauthorizationsettings) · [`environment.BrandingSettings`](#environmentbrandingsettings)
- [`environment.CableBackplaneSettings`](#environmentcablebackplanesettings) · [`environment.CacheSettings`](#environmentcachesettings) · [`environment.CallsSettings`](#environmentcallssettings)
- [`environment.ConnectivitySettings`](#environmentconnectivitysettings) · [`environment.DLQSettings`](#environmentdlqsettings) · [`environment.DashboardSettings`](#environmentdashboardsettings)
- [`environment.DatabaseOutageSendSettings`](#environmentdatabaseoutagesendsettings) · [`environment.DatabaseSettings`](#environmentdatabasesettings) · [`environment.EnvironmentSettings`](#environmentenvironmentsettings)
- [`environment.EnvironmentSettingsPreview`](#environmentenvironmentsettingspreview)

## environment.APISettings

| Field | Type | Presence |
| --- | --- | --- |
| `allow_ownerless_sessions` | boolean | Unspecified |
| `allowed_origins` | Array of string | Unspecified |
| `default_version` | string | Unspecified |
| `jwt_cookie_secure` | boolean | Unspecified |
| `jwt_ttl_minutes` | integer | Unspecified |
| `outbound_send_timeout_ms` | integer | Unspecified |
| `password` | string | Unspecified |
| `prefix` | string | Unspecified |
| `profile_picture_cache_seconds` | integer | Unspecified |
| `relaxed_sessions` | boolean | Unspecified |
| `signing_secret` | string | Unspecified |
| `timeout` | integer | Unspecified |
| `use_ssl_websocket` | boolean | Unspecified |
| `user` | string | Unspecified |
| `webhook_timeout` | integer | Unspecified |

## environment.AuthorizationSettings

| Field | Type | Presence |
| --- | --- | --- |
| `bootstrap_contexts` | string | Unspecified |
| `bootstrap_password_file` | string | Unspecified |
| `bootstrap_role` | string | Unspecified |
| `bootstrap_user` | string | Unspecified |

## environment.BrandingSettings

| Field | Type | Presence |
| --- | --- | --- |
| `accentColor` | string | Unspecified |
| `avatar_url_template` | string | Unspecified |
| `companyName` | string | Unspecified |
| `companyUrl` | string | Unspecified |
| `company_logo_url` | string | Unspecified |
| `context_avatar_url_template` | string | Unspecified |
| `favicon` | string | Unspecified |
| `logo` | string | Unspecified |
| `primaryColor` | string | Unspecified |
| `secondaryColor` | string | Unspecified |
| `title` | string | Unspecified |

## environment.CableBackplaneSettings

| Field | Type | Presence |
| --- | --- | --- |
| `cluster_size` | integer | Unspecified |
| `enabled` | boolean | Unspecified |

## environment.CacheSettings

| Field | Type | Presence |
| --- | --- | --- |
| `backend` | string | Unspecified |
| `disk_path` | string | Unspecified |
| `hot_window_days` | integer | Unspecified |
| `init_fallback` | boolean | Unspecified |

## environment.CallsSettings

| Field | Type | Presence |
| --- | --- | --- |
| `ended_display_seconds` | integer | Unspecified |
| `history_limit` | integer | Unspecified |
| `history_retention_seconds` | integer | Unspecified |
| `media_failure_timeout_seconds` | integer | Unspecified |
| `media_initial_timeout_seconds` | integer | Unspecified |
| `media_relay_reconnect_attempts` | integer | Unspecified |

## environment.ConnectivitySettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `interval_seconds` | integer | Unspecified |
| `timeout_seconds` | integer | Unspecified |

## environment.DLQSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `max_entries` | integer | Unspecified |
| `max_payload_bytes` | integer | Unspecified |
| `retention_hours` | integer | Unspecified |
| `store_payload` | boolean | Unspecified |

## environment.DashboardSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `prefix` | string | Unspecified |

## environment.DatabaseOutageSendSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `store_path` | string | Unspecified |

## environment.DatabaseSettings

| Field | Type | Presence |
| --- | --- | --- |
| `database` | string | Unspecified |
| `driver` | string | Unspecified |
| `host` | string | Unspecified |
| `password` | string | Unspecified |
| `port` | string | Unspecified |
| `ssl_mode` | string | Unspecified |
| `user` | string | Unspecified |

## environment.EnvironmentSettings

| Field | Type | Presence |
| --- | --- | --- |
| `api` | `environment.APISettings` | Unspecified |
| `authorization` | `environment.AuthorizationSettings` | Unspecified |
| `branding` | `environment.BrandingSettings` | Unspecified |
| `cableBackplane` | `environment.CableBackplaneSettings` | Unspecified |
| `cache` | `environment.CacheSettings` | Unspecified |
| `calls` | `environment.CallsSettings` | Unspecified |
| `connectivity` | `environment.ConnectivitySettings` | Unspecified |
| `database` | `environment.DatabaseSettings` | Unspecified |
| `databaseOutageSend` | `environment.DatabaseOutageSendSettings` | Unspecified |
| `dlq` | `environment.DLQSettings` | Unspecified |
| `form` | `environment.FormSettings` | Unspecified |
| `general` | `environment.GeneralSettings` | Unspecified |
| `mcp` | `environment.MCPSettings` | Unspecified |
| `messages` | `environment.MessageSettings` | Unspecified |
| `metrics` | `environment.MetricsSettings` | Unspecified |
| `oauth` | `environment.OAuthSettings` | Unspecified |
| `outboundRetry` | `environment.OutboundRetrySettings` | Unspecified |
| `rabbitMQ` | `environment.RabbitMQSettings` | Unspecified |
| `redis` | `environment.RedisSettings` | Unspecified |
| `security` | `environment.SecuritySettings` | Unspecified |
| `sessionRouting` | `environment.SessionRoutingSettings` | Unspecified |
| `sessionSnapshot` | `environment.SessionSnapshotSettings` | Unspecified |
| `sipproxy` | `environment.SIPProxySettings` | Unspecified |
| `swagger` | `environment.SwaggerSettings` | Unspecified |
| `webServer` | `environment.WebServerSettings` | Unspecified |
| `whatsApp` | `environment.WhatsAppSettings` | Unspecified |
| `whatsFuck` | `environment.WhatsFuckSettings` | Unspecified |

## environment.EnvironmentSettingsPreview

| Field | Type | Presence |
| --- | --- | --- |
| `broadcasts` | string | Unspecified |
| `calls` | string | Unspecified |
| `db_log_level` | string | Unspecified |
| `default_api_version` | string | Unspecified |
| `delivery_receipts` | string | Unspecified |
| `groups` | string | Unspecified |
| `history_sync` | string | Unspecified |
| `log_level` | string | Unspecified |
| `presence` | string | Unspecified |
| `read_receipts` | string | Unspecified |
| `read_update` | string | Unspecified |
| `rerequest_from_phone` | string | Unspecified |
| `retry_message_store` | string | Unspecified |
| `wakeup_duration` | string | Unspecified |
| `wakeup_hour` | string | Unspecified |
