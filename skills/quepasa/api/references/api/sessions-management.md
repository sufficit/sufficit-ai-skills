# Creation, updates, search, export and transfer

[Sessions and pairing](sessions.md) · [Operations](sessions.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`SessionCreated`](#sessioncreated) · [`SessionDebug`](#sessiondebug) · [`SessionDetail`](#sessiondetail)
- [`SessionExport`](#sessionexport) · [`SessionImport`](#sessionimport) · [`SessionList`](#sessionlist)
- [`SessionName`](#sessionname) · [`SessionPatch`](#sessionpatch) · [`SessionSearch`](#sessionsearch)
- [`SessionSearchRequest`](#sessionsearchrequest) · [`SessionToggle`](#sessiontoggle) · [`SessionTokenRename`](#sessiontokenrename)
- [`SessionTransferSnapshot`](#sessiontransfersnapshot) · [`SessionTransferTable`](#sessiontransfertable) · [`TransferBundle`](#transferbundle)
- [`TransferCell`](#transfercell)

## SessionCreated

`SessionCompat`

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `status` | string | Required |
| `diagnostic` | `models.QpConnectionDiagnostic` or null | Required |

## SessionDebug

`SessionCompat`

| Field | Type | Presence |
| --- | --- | --- |
| `devel` | boolean | Required |

## SessionDetail

`SessionCompat`

| Field | Type | Presence |
| --- | --- | --- |
| `dataSource` | string | Required |
| `degraded` | boolean | Required |
| `snapshotCapturedAt` | date-time | Optional |
| `snapshotExpiresAt` | date-time | Optional |

## SessionExport

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `result` | string | Required |
| `exportedAt` | date-time | Required |
| `wid` | string | Required |
| `token` | string | Required |
| `counts` | Map of integer | Required |
| `bundle` | `TransferBundle` | Required |

## SessionImport

`SessionCompat`

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `result` | string | Required |
| `imported` | Map of integer | Required |
| `started` | boolean | Required |

## SessionList

| Field | Type | Presence |
| --- | --- | --- |
| `servers` | Array of `Session` or null | Required |
| `total` | integer | Required |
| `version` | string | Required |
| `username` | string | Required |
| `databaseDriver` | string | Required |
| `cableBackplaneWarning` | boolean | Required |
| `serversViewMode` | string | Optional |
| `serversPageSize` | integer | Optional |
| `nextCursor` | string | Optional |
| `dataSource` | string | Required |
| `degraded` | boolean | Required |
| `snapshotCapturedAt` | date-time | Optional |
| `snapshotExpiresAt` | date-time | Optional |

## SessionName

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |
| `name` | string | Required |

## SessionPatch

| Field | Type | Presence |
| --- | --- | --- |
| `groups` | boolean or integer | Optional |
| `broadcasts` | boolean or integer | Optional |
| `readreceipts` | boolean or integer | Optional |
| `deliveryreceipts` | boolean or integer | Optional |
| `messages` | boolean or integer | Optional |
| `readupdate` | boolean or integer | Optional |
| `direct` | boolean or integer | Optional |
| `sip_register_enabled` | boolean or integer | Optional |
| `calls` | boolean or integer or string or null | Optional |
| `username` | string | Optional |
| `devel` | boolean | Optional |
| `store_retention_days` | integer | Optional |
| `dispatch_types` | string | Optional |
| `historysyncdays` | integer | Optional |
| `contextid` | string | Optional |
| `host` | string | Optional |
| `sip_register_password` | string | Optional |
| `voip_mode` | string | Optional |
| `presence` | string | Optional |

## SessionSearch

| Field | Type | Presence |
| --- | --- | --- |
| `items` | Array of `Session` or null | Required |
| `total` | integer | Required |
| `page` | integer | Required |
| `limit` | integer | Required |
| `dataSource` | string | Required |
| `degraded` | boolean | Required |
| `snapshotCapturedAt` | date-time | Optional |
| `snapshotExpiresAt` | date-time | Optional |

## SessionSearchRequest

| Field | Type | Presence |
| --- | --- | --- |
| `query` | string | Optional |
| `token` | string | Optional |
| `phone` | string | Optional |
| `state` | string | Optional |
| `page` | integer | Optional |
| `limit` | integer | Optional |

## SessionToggle

`SessionCompat`

| Field | Type | Presence |
| --- | --- | --- |
| `option` | string | Required |
| `value` | boolean | Required |

## SessionTokenRename

`SessionCompat`

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `status` | string | Required |

## SessionTransferSnapshot

| Field | Type | Presence |
| --- | --- | --- |
| `token` | string | Optional |
| `wid` | string | Required |
| `verified` | boolean | Required |
| `devel` | boolean | Optional |
| `groups` | boolean or null | Optional |
| `broadcasts` | boolean or null | Optional |
| `readreceipts` | boolean or null | Optional |
| `deliveryreceipts` | boolean or null | Optional |
| `messages` | boolean or null | Optional |
| `readupdate` | boolean or null | Optional |
| `direct` | boolean or null | Optional |
| `sip_register_enabled` | boolean or null | Optional |
| `call_policy` | integer or null | Optional |
| `historysyncdays` | integer | Optional |
| `store_retention_days` | integer | Optional |
| `dispatch_types` | string | Optional |
| `contextid` | string | Optional |
| `sip_register_password` | string | Optional |
| `voipmode` | string | Optional |
| `presence` | string | Optional |

## SessionTransferTable

| Field | Type | Presence |
| --- | --- | --- |
| `name` | string | Required |
| `columns` | Array of string | Required |
| `rows` | Array of Array of `TransferCell` | Required |

## TransferBundle

| Field | Type | Presence |
| --- | --- | --- |
| `format` | string | Required |
| `version` | integer | Required |
| `created_at` | date-time | Required |
| `driver` | string | Optional |
| `session` | `SessionTransferSnapshot` | Required |
| `tables` | Array of `SessionTransferTable` | Required |
| `counts` | Map of integer | Required |

## TransferCell

| Field | Type | Presence |
| --- | --- | --- |
| `z` | boolean | Optional |
| `n` | number | Optional |
| `s` | string | Optional |
| `b` | string | Optional |
