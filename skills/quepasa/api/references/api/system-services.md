# Web server, messaging, security, queues and session routing

[Health, capabilities, audit and jobs](system.md) · [Operations](system.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`environment.FormSettings`](#environmentformsettings) · [`environment.GeneralSettings`](#environmentgeneralsettings) · [`environment.MCPSettings`](#environmentmcpsettings)
- [`environment.MessageSettings`](#environmentmessagesettings) · [`environment.MetricsSettings`](#environmentmetricssettings) · [`environment.OAuthSettings`](#environmentoauthsettings)
- [`environment.OutboundRetrySettings`](#environmentoutboundretrysettings) · [`environment.RabbitMQSettings`](#environmentrabbitmqsettings) · [`environment.RedisSettings`](#environmentredissettings)
- [`environment.SIPProxySettings`](#environmentsipproxysettings) · [`environment.SecuritySettings`](#environmentsecuritysettings) · [`environment.SessionRoutingSettings`](#environmentsessionroutingsettings)
- [`environment.SessionSnapshotSettings`](#environmentsessionsnapshotsettings) · [`environment.SwaggerSettings`](#environmentswaggersettings) · [`environment.WebServerSettings`](#environmentwebserversettings)
- [`environment.WhatsAppSettings`](#environmentwhatsappsettings) · [`environment.WhatsFuckSettings`](#environmentwhatsfucksettings)

## environment.FormSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `prefix` | string | Unspecified |

## environment.GeneralSettings

| Field | Type | Presence |
| --- | --- | --- |
| `account_setup` | boolean | Unspecified |
| `app_title` | string | Unspecified |
| `attachment_protection_hours` | integer | Unspecified |
| `cache_days` | integer | Unspecified |
| `cache_length` | integer | Unspecified |
| `compatible_mime_as_audio` | boolean | Unspecified |
| `convert_png_to_jpg` | boolean | Unspecified |
| `convert_wave_to_ogg` | boolean | Unspecified |
| `force_audio_as_ptt` | boolean | Unspecified |
| `graceful_restart_timeout_seconds` | integer | Unspecified |
| `log_level` | string | Unspecified |
| `login_custom_css` | string | Unspecified |
| `login_font_awesome` | string | Unspecified |
| `login_footer` | string | Unspecified |
| `login_google_fonts` | string | Unspecified |
| `login_layout` | string | Unspecified |
| `login_logo` | string | Unspecified |
| `login_subtitle` | string | Unspecified |
| `login_warning` | string | Unspecified |
| `migrations` | string | Unspecified |
| `normalize_br_phone` | boolean | Unspecified |
| `server_host` | string | Unspecified |
| `synopsis_length` | integer | Unspecified |
| `testing` | boolean | Unspecified |

## environment.MCPSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `path` | string | Unspecified |

## environment.MessageSettings

| Field | Type | Presence |
| --- | --- | --- |
| `dispatch_types` | Map of boolean | Unspecified |
| `retention_days` | integer | Unspecified |
| `send_burst` | integer | Unspecified |
| `send_max_wait_milliseconds` | integer | Unspecified |
| `send_rate_limit_enabled` | boolean | Unspecified |
| `send_rate_limit_observe_only` | boolean | Unspecified |
| `send_rate_per_minute` | integer | Unspecified |
| `send_recipient_burst` | integer | Unspecified |
| `send_recipient_per_minute` | integer | Unspecified |

## environment.MetricsSettings

| Field | Type | Presence |
| --- | --- | --- |
| `dashboard` | `environment.DashboardSettings` | Unspecified |
| `enabled` | boolean | Unspecified |
| `prefix` | string | Unspecified |

## environment.OAuthSettings

| Field | Type | Presence |
| --- | --- | --- |
| `auto_provision` | boolean | Unspecified |
| `claim_role_mappings` | Map of string | Unspecified |
| `client_id` | string | Unspecified |
| `client_secret` | string | Unspecified |
| `context_claim_entry_pattern` | string | Unspecified |
| `context_claim_mapping_enabled` | boolean | Unspecified |
| `context_claim_names` | Array of string | Unspecified |
| `enabled` | boolean | Unspecified |
| `provider_url` | string | Unspecified |
| `redirect_uri` | string | Unspecified |
| `resource_url` | string | Unspecified |
| `scopes` | Array of string | Unspecified |

## environment.OutboundRetrySettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |

## environment.RabbitMQSettings

| Field | Type | Presence |
| --- | --- | --- |
| `cache_backend` | string | Unspecified |
| `cache_disk_path` | string | Unspecified |
| `cache_length` | integer | Unspecified |
| `cache_queue_key` | string | Unspecified |

## environment.RedisSettings

| Field | Type | Presence |
| --- | --- | --- |
| `database` | integer | Unspecified |
| `dial_timeout_seconds` | integer | Unspecified |
| `host` | string | Unspecified |
| `key_prefix` | string | Unspecified |
| `max_retries` | integer | Unspecified |
| `password` | string | Unspecified |
| `pool_size` | integer | Unspecified |
| `port` | integer | Unspecified |
| `read_timeout_seconds` | integer | Unspecified |
| `sentinel_addresses` | Array of string | Unspecified |
| `sentinel_master` | string | Unspecified |
| `sentinel_password` | string | Unspecified |
| `username` | string | Unspecified |
| `write_timeout_seconds` | integer | Unspecified |

## environment.SIPProxySettings

| Field | Type | Presence |
| --- | --- | --- |
| `codecs` | string | Unspecified |
| `enable_transcoding` | boolean | Unspecified |
| `enabled` | boolean | Unspecified |
| `host` | string | Unspecified |
| `invite_allowed_ips` | string | Unspecified |
| `invite_rate_limit_rpm` | integer | Unspecified |
| `invite_timeout_seconds` | integer | Unspecified |
| `legacy_voip` | boolean | Unspecified |
| `local_port` | integer | Unspecified |
| `log_level` | string | Unspecified |
| `media_ports` | string | Unspecified |
| `port` | integer | Unspecified |
| `protocol` | string | Unspecified |
| `public_host` | string | Unspecified |
| `public_ip` | string | Unspecified |
| `register_default_expiry` | integer | Unspecified |
| `register_enabled` | boolean | Unspecified |
| `register_max_contacts` | integer | Unspecified |
| `register_max_expiry` | integer | Unspecified |
| `register_min_expiry` | integer | Unspecified |
| `register_rate_limit_rpm` | integer | Unspecified |
| `register_realm` | string | Unspecified |
| `register_require_password` | boolean | Unspecified |
| `register_wss_enabled` | boolean | Unspecified |
| `retries` | integer | Unspecified |
| `sdp_session_name` | string | Unspecified |
| `stun_server` | string | Unspecified |
| `timeout` | integer | Unspecified |
| `use_upnp` | boolean | Unspecified |
| `user_agent` | string | Unspecified |

## environment.SecuritySettings

| Field | Type | Presence |
| --- | --- | --- |
| `dispatch_max_concurrent_callbacks` | integer | Unspecified |
| `dispatch_max_pending_callbacks` | integer | Unspecified |
| `max_json_body_bytes` | integer | Unspecified |
| `max_multipart_body_bytes` | integer | Unspecified |
| `outbound_allowed_private_hosts` | Array of string | Unspecified |
| `outbound_dial_timeout_seconds` | integer | Unspecified |
| `outbound_keepalive_seconds` | integer | Unspecified |
| `outbound_max_redirects` | integer | Unspecified |
| `outbound_response_max_bytes` | integer | Unspecified |
| `outbound_timeout_seconds` | integer | Unspecified |
| `rate_limit_admin_rpm` | integer | Unspecified |
| `rate_limit_login_rpm` | integer | Unspecified |
| `rate_limit_mutation_rpm` | integer | Unspecified |
| `rate_limit_rpm` | integer | Unspecified |
| `webhook_require_safe_egress` | boolean | Unspecified |

## environment.SessionRoutingSettings

| Field | Type | Presence |
| --- | --- | --- |
| `cache_ttl_ms` | integer | Unspecified |
| `dial_timeout_ms` | integer | Unspecified |
| `enabled` | boolean | Unspecified |
| `json_probe_bytes` | integer | Unspecified |
| `max_replay_bytes` | integer | Unspecified |
| `request_timeout_ms` | integer | Unspecified |
| `resolve_timeout_ms` | integer | Unspecified |
| `response_header_timeout_ms` | integer | Unspecified |
| `url_template` | string | Unspecified |

## environment.SessionSnapshotSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `max_age_seconds` | integer | Unspecified |

## environment.SwaggerSettings

| Field | Type | Presence |
| --- | --- | --- |
| `enabled` | boolean | Unspecified |
| `prefix` | string | Unspecified |

## environment.WebServerSettings

| Field | Type | Presence |
| --- | --- | --- |
| `base_url` | string | Unspecified |
| `default_app` | string | Unspecified |
| `dev_frontend` | boolean | Unspecified |
| `frontend_dev_port` | string | Unspecified |
| `frontend_host` | string | Unspecified |
| `host` | string | Unspecified |
| `idle_timeout_seconds` | integer | Unspecified |
| `logs` | boolean | Unspecified |
| `max_header_bytes` | integer | Unspecified |
| `port` | integer | Unspecified |
| `read_header_timeout_seconds` | integer | Unspecified |
| `read_timeout_seconds` | integer | Unspecified |
| `shutdown_timeout_seconds` | integer | Unspecified |
| `write_timeout_seconds` | integer | Unspecified |

## environment.WhatsAppSettings

| Field | Type | Presence |
| --- | --- | --- |
| `broadcasts` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `calls` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `delivery_receipts` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `groups` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `history_sync_days` | integer | Unspecified |
| `messages` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `presence` | string | Unspecified |
| `read_receipts` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `read_update` | `whatsapp.WhatsappBooleanExtended` | Unspecified |
| `wakeup_duration` | integer | Unspecified |
| `wakeup_hour` | string | Unspecified |

## environment.WhatsFuckSettings

| Field | Type | Presence |
| --- | --- | --- |
| `dispatch_unhandled` | boolean | Unspecified |
| `whatsfuck_db_log_level` | string | Unspecified |
| `whatsfuck_log_level` | string | Unspecified |
| `whatsfuck_profile_picture_timeout_seconds` | integer | Unspecified |
| `whatsfuck_rerequest_from_phone` | boolean | Unspecified |
| `whatsfuck_use_retry_message_store` | boolean | Unspecified |
