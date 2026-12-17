# Audit records, jobs, capabilities, probes and health

[Health, capabilities, audit and jobs](system.md) · [Operations](system.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`AuditPage`](#auditpage) · [`AuditRecord`](#auditrecord) · [`Capabilities`](#capabilities)
- [`Job`](#job) · [`JobPage`](#jobpage) · [`Probe`](#probe)
- [`Version`](#version) · [`api.EnvironmentResponse`](#apienvironmentresponse) · [`api.HealthResponse`](#apihealthresponse)
- [`api.HealthResponseItem`](#apihealthresponseitem) · [`api.HealthStats`](#apihealthstats) · [`models.QpConnectionDiagnostic`](#modelsqpconnectiondiagnostic)
- [`whatsapp.ConnectionHealth`](#whatsappconnectionhealth) · [`whatsapp.WhatsappBooleanExtended`](#whatsappwhatsappbooleanextended) · [`whatsapp.WhatsappConnectionState`](#whatsappwhatsappconnectionstate)

## AuditPage

| Field | Type | Presence |
| --- | --- | --- |
| `items` | Array of `AuditRecord` or null | Required |
| `nextCursor` | string | Required |

## AuditRecord

| Field | Type | Presence |
| --- | --- | --- |
| `ID` | string | Required |
| `Actor` | string | Required |
| `Method` | string | Required |
| `Route` | string | Required |
| `Status` | string | Required |
| `Action` | string | Required |
| `Target` | string | Required |
| `timestamp` | date-time | Required |

## Capabilities

| Field | Type | Presence |
| --- | --- | --- |
| `apiVersion` | string | Required |
| `features` | Array of string | Required |
| `directives` | Array of string | Required |

## Job

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Required |
| `type` | string | Required |
| `status` | string | Required |
| `createdAt` | date-time | Required |
| `updatedAt` | date-time | Required |

## JobPage

| Field | Type | Presence |
| --- | --- | --- |
| `items` | Array of `Job` or null | Required |
| `nextCursor` | string | Required |

## Probe

| Field | Type | Presence |
| --- | --- | --- |
| `status` | string | Required |

## Version

| Field | Type | Presence |
| --- | --- | --- |
| `version` | string | Required |

## api.EnvironmentResponse

| Field | Type | Presence |
| --- | --- | --- |
| `debug` | Array of string | Unspecified |
| `preview` | `environment.EnvironmentSettingsPreview` | Unspecified |
| `settings` | `environment.EnvironmentSettings` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## api.HealthResponse

| Field | Type | Presence |
| --- | --- | --- |
| `assignedHost` | string | Unspecified |
| `commandAvailable` | boolean | Unspecified |
| `connection_health` | `whatsapp.ConnectionHealth` | Unspecified |
| `debug` | Array of string | Unspecified |
| `diagnostic` | `models.QpConnectionDiagnostic` | Unspecified |
| `items` | Array of `api.HealthResponseItem` | Unspecified |
| `managedHere` | boolean | Unspecified |
| `metaCoexistence` | boolean | Unspecified |
| `runtimeHost` | string | Unspecified |
| `runtimeLeaseExpiresAt` | string | Unspecified |
| `runtimeObservedAt` | string | Unspecified |
| `runtimeOwnership` | string | Unspecified |
| `runtimeRemote` | boolean | Unspecified |
| `runtimeStale` | boolean | Unspecified |
| `runtimeState` | string | Unspecified |
| `servingHost` | string | Unspecified |
| `state` | `whatsapp.WhatsappConnectionState` | Unspecified |
| `stats` | `api.HealthStats` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |
| `timestamp` | string | Unspecified |
| `uptime` | object | Unspecified |
| `version` | string | Unspecified |
| `wid` | string | Unspecified |

## api.HealthResponseItem

| Field | Type | Presence |
| --- | --- | --- |
| `assignedHost` | string | Unspecified |
| `commandAvailable` | boolean | Unspecified |
| `connection_health` | `whatsapp.ConnectionHealth` | Unspecified |
| `diagnostic` | `models.QpConnectionDiagnostic` | Unspecified |
| `managedHere` | boolean | Unspecified |
| `metaCoexistence` | boolean | Unspecified |
| `runtimeHost` | string | Unspecified |
| `runtimeLeaseExpiresAt` | string | Unspecified |
| `runtimeObservedAt` | string | Unspecified |
| `runtimeOwnership` | string | Unspecified |
| `runtimeRemote` | boolean | Unspecified |
| `runtimeStale` | boolean | Unspecified |
| `servingHost` | string | Unspecified |
| `state` | `whatsapp.WhatsappConnectionState` | Unspecified |
| `state_code` | integer | Unspecified |
| `token` | string | Unspecified |
| `wid` | string | Unspecified |

## api.HealthStats

| Field | Type | Presence |
| --- | --- | --- |
| `healthy` | integer | Unspecified |
| `percentage` | number | Unspecified |
| `total` | integer | Unspecified |
| `unhealthy` | integer | Unspecified |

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

## whatsapp.ConnectionHealth

| Field | Type | Presence |
| --- | --- | --- |
| `keepalive_failures` | integer | Unspecified |
| `observed_at` | string | Unspecified |
| `reason` | string | Unspecified |
| `send_failures` | integer | Unspecified |
| `status` | string | Unspecified |

## whatsapp.WhatsappBooleanExtended

integer

## whatsapp.WhatsappConnectionState

integer
