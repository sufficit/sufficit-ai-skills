# Session, attachments, actions, cards, chats and contacts

[Messages and WhatsApp Status](messages.md) · [Operations](messages.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`models.QpMessagePin`](#modelsqpmessagepin) · [`models.QpMetadata`](#modelsqpmetadata) · [`models.QpResponse`](#modelsqpresponse)
- [`models.QpSession`](#modelsqpsession) · [`whatsapp.CallPolicy`](#whatsappcallpolicy) · [`whatsapp.NullableCallPolicy`](#whatsappnullablecallpolicy)
- [`whatsapp.VoIPMode`](#whatsappvoipmode) · [`whatsapp.WhatsappAction`](#whatsappwhatsappaction) · [`whatsapp.WhatsappActionMessage`](#whatsappwhatsappactionmessage)
- [`whatsapp.WhatsappActionType`](#whatsappwhatsappactiontype) · [`whatsapp.WhatsappAttachment`](#whatsappwhatsappattachment) · [`whatsapp.WhatsappBoolean`](#whatsappwhatsappboolean)
- [`whatsapp.WhatsappCarouselCard`](#whatsappwhatsappcarouselcard) · [`whatsapp.WhatsappChat`](#whatsappwhatsappchat) · [`whatsapp.WhatsappChatList`](#whatsappwhatsappchatlist)
- [`whatsapp.WhatsappContact`](#whatsappwhatsappcontact) · [`whatsapp.WhatsappContactName`](#whatsappwhatsappcontactname)

## models.QpMessagePin

| Field | Type | Presence |
| --- | --- | --- |
| `chatid` | string | Unspecified |
| `eventat` | string | Unspecified |
| `expiresat` | string | Unspecified |
| `messageid` | string | Unspecified |
| `pinned` | boolean | Unspecified |
| `pinnedby` | string | Unspecified |

## models.QpMetadata

Map of JSON value

## models.QpResponse

| Field | Type | Presence |
| --- | --- | --- |
| `debug` | Array of string | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## models.QpSession

| Field | Type | Presence |
| --- | --- | --- |
| `broadcasts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `call_policy` | `whatsapp.NullableCallPolicy` | Unspecified |
| `contextid` | string | Unspecified |
| `deliveryreceipts` | `whatsapp.WhatsappBoolean` | Unspecified |
| `devel` | boolean | Unspecified |
| `direct` | `whatsapp.WhatsappBoolean` | Unspecified |
| `dispatchTypes` | string | Unspecified |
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
| `sip_register_enabled` | `whatsapp.WhatsappBoolean` | Unspecified |
| `storeRetentionDays` | integer | Unspecified |
| `timestamp` | string | Unspecified |
| `token` | string | Unspecified |
| `user` | string | Unspecified |
| `user_id` | string | Unspecified |
| `verified` | boolean | Unspecified |
| `voipmode` | `whatsapp.VoIPMode` | Unspecified |
| `wid` | string | Unspecified |

## whatsapp.CallPolicy

integer

## whatsapp.NullableCallPolicy

| Field | Type | Presence |
| --- | --- | --- |
| `policy` | `whatsapp.CallPolicy` | Unspecified |
| `valid` | boolean | Unspecified |

## whatsapp.VoIPMode

string

## whatsapp.WhatsappAction

| Field | Type | Presence |
| --- | --- | --- |
| `code` | string | Unspecified |
| `id` | string | Unspecified |
| `phone` | string | Unspecified |
| `text` | string | Unspecified |
| `type` | `whatsapp.WhatsappActionType` | Unspecified |
| `url` | string | Unspecified |
| `webview` | boolean | Unspecified |

## whatsapp.WhatsappActionMessage

| Field | Type | Presence |
| --- | --- | --- |
| `actions` | Array of `whatsapp.WhatsappAction` | Unspecified |
| `footer` | string | Unspecified |
| `text` | string | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappActionType

string

## whatsapp.WhatsappAttachment

| Field | Type | Presence |
| --- | --- | --- |
| `accuracy` | number | Unspecified |
| `checksum` | string | Unspecified |
| `expires_duration` | integer | Unspecified |
| `filelength` | integer | Unspecified |
| `filename` | string | Unspecified |
| `heading` | number | Unspecified |
| `latitude` | number | Unspecified |
| `longitude` | number | Unspecified |
| `mime` | string | Unspecified |
| `seconds` | integer | Unspecified |
| `sequence` | integer | Unspecified |
| `speed` | number | Unspecified |
| `thumbnail` | `whatsapp.WhatsappMessageThumbnail` | Unspecified |
| `timeoffset` | integer | Unspecified |
| `url` | string | Unspecified |
| `waveform` | Array of integer | Unspecified |

## whatsapp.WhatsappBoolean

integer

## whatsapp.WhatsappCarouselCard

| Field | Type | Presence |
| --- | --- | --- |
| `actions` | Array of `whatsapp.WhatsappAction` | Unspecified |
| `image_url` | string | Unspecified |
| `text` | string | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappChat

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Unspecified |
| `lid` | string | Unspecified |
| `lists` | Array of `whatsapp.WhatsappChatList` | Unspecified |
| `name` | `whatsapp.WhatsappContactName` | Unspecified |
| `phone` | string | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappChatList

| Field | Type | Presence |
| --- | --- | --- |
| `active` | boolean | Unspecified |
| `id` | string | Unspecified |
| `name` | string | Unspecified |

## whatsapp.WhatsappContact

| Field | Type | Presence |
| --- | --- | --- |
| `name` | string | Unspecified |
| `phone` | string | Unspecified |
| `vcard` | string | Unspecified |

## whatsapp.WhatsappContactName

| Field | Type | Presence |
| --- | --- | --- |
| `businessName` | string | Unspecified |
| `display` | string | Unspecified |
| `firstName` | string | Unspecified |
| `fullName` | string | Unspecified |
| `pushName` | string | Unspecified |
| `source` | string | Unspecified |
| `username` | string | Unspecified |
