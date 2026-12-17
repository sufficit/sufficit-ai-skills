# Forms, lists, location, WhatsApp messages, pins and polls

[Messages and WhatsApp Status](messages.md) · [Operations](messages.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`whatsapp.WhatsappDisappearing`](#whatsappwhatsappdisappearing) · [`whatsapp.WhatsappFormOption`](#whatsappwhatsappformoption) · [`whatsapp.WhatsappFormStep`](#whatsappwhatsappformstep)
- [`whatsapp.WhatsappInteractiveForm`](#whatsappwhatsappinteractiveform) · [`whatsapp.WhatsappInteractiveMessage`](#whatsappwhatsappinteractivemessage) · [`whatsapp.WhatsappInteractiveReply`](#whatsappwhatsappinteractivereply)
- [`whatsapp.WhatsappListRow`](#whatsappwhatsapplistrow) · [`whatsapp.WhatsappListSection`](#whatsappwhatsapplistsection) · [`whatsapp.WhatsappLocation`](#whatsappwhatsapplocation)
- [`whatsapp.WhatsappMessage`](#whatsappwhatsappmessage) · [`whatsapp.WhatsappMessageAds`](#whatsappwhatsappmessageads) · [`whatsapp.WhatsappMessageDebug`](#whatsappwhatsappmessagedebug)
- [`whatsapp.WhatsappMessageStatus`](#whatsappwhatsappmessagestatus) · [`whatsapp.WhatsappMessageThumbnail`](#whatsappwhatsappmessagethumbnail) · [`whatsapp.WhatsappMessageType`](#whatsappwhatsappmessagetype)
- [`whatsapp.WhatsappMessageUrl`](#whatsappwhatsappmessageurl) · [`whatsapp.WhatsappPin`](#whatsappwhatsapppin) · [`whatsapp.WhatsappPoll`](#whatsappwhatsapppoll)

## whatsapp.WhatsappDisappearing

| Field | Type | Presence |
| --- | --- | --- |
| `edit_on_next` | boolean | Unspecified |
| `replace_on_next` | boolean | Unspecified |
| `timer` | string | Unspecified |

## whatsapp.WhatsappFormOption

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappFormStep

| Field | Type | Presence |
| --- | --- | --- |
| `allow_custom` | boolean | Unspecified |
| `id` | string | Unspecified |
| `label` | string | Unspecified |
| `multiple` | boolean | Unspecified |
| `options` | Array of `whatsapp.WhatsappFormOption` | Unspecified |

## whatsapp.WhatsappInteractiveForm

| Field | Type | Presence |
| --- | --- | --- |
| `steps` | Array of `whatsapp.WhatsappFormStep` | Unspecified |

## whatsapp.WhatsappInteractiveMessage

| Field | Type | Presence |
| --- | --- | --- |
| `actions` | Array of `whatsapp.WhatsappAction` | Unspecified |
| `button_text` | string | Unspecified |
| `cards` | Array of `whatsapp.WhatsappCarouselCard` | Unspecified |
| `footer` | string | Unspecified |
| `form` | `whatsapp.WhatsappInteractiveForm` | Unspecified |
| `sections` | Array of `whatsapp.WhatsappListSection` | Unspecified |
| `text` | string | Unspecified |
| `title` | string | Unspecified |
| `type` | string | Unspecified |

## whatsapp.WhatsappInteractiveReply

| Field | Type | Presence |
| --- | --- | --- |
| `id` | string | Unspecified |
| `name` | string | Unspecified |
| `params` | object | Unspecified |
| `title` | string | Unspecified |
| `type` | string | Unspecified |
| `version` | integer | Unspecified |

## whatsapp.WhatsappListRow

| Field | Type | Presence |
| --- | --- | --- |
| `description` | string | Unspecified |
| `id` | string | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappListSection

| Field | Type | Presence |
| --- | --- | --- |
| `rows` | Array of `whatsapp.WhatsappListRow` | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappLocation

| Field | Type | Presence |
| --- | --- | --- |
| `address` | string | Unspecified |
| `latitude` | number | Unspecified |
| `longitude` | number | Unspecified |
| `name` | string | Unspecified |
| `url` | string | Unspecified |

## whatsapp.WhatsappMessage

| Field | Type | Presence |
| --- | --- | --- |
| `action` | `whatsapp.WhatsappActionMessage` | Unspecified |
| `ads` | `whatsapp.WhatsappMessageAds` | Unspecified |
| `attachment` | `whatsapp.WhatsappAttachment` | Unspecified |
| `chat` | `whatsapp.WhatsappChat` | Unspecified |
| `contact` | `whatsapp.WhatsappContact` | Unspecified |
| `debug` | `whatsapp.WhatsappMessageDebug` | Unspecified |
| `disappearing` | `whatsapp.WhatsappDisappearing` | Unspecified |
| `edited` | boolean | Unspecified |
| `exceptions` | Array of string | Unspecified |
| `expiresat` | integer | Unspecified |
| `forwarded` | boolean | Unspecified |
| `forwardingscore` | integer | Unspecified |
| `fromhistory` | boolean | Unspecified |
| `frominternal` | boolean | Unspecified |
| `fromme` | boolean | Unspecified |
| `id` | string | Unspecified |
| `inaibotmessage` | boolean | Unspecified |
| `info` | JSON value | Unspecified |
| `inforwarded` | boolean | Unspecified |
| `inreaction` | boolean | Unspecified |
| `inreply` | string | Unspecified |
| `interactive` | `whatsapp.WhatsappInteractiveMessage` | Unspecified |
| `interactive_reply` | `whatsapp.WhatsappInteractiveReply` | Unspecified |
| `invideonote` | boolean | Unspecified |
| `location` | `whatsapp.WhatsappLocation` | Unspecified |
| `participant` | `whatsapp.WhatsappChat` | Unspecified |
| `pin` | `whatsapp.WhatsappPin` | Unspecified |
| `poll` | `whatsapp.WhatsappPoll` | Unspecified |
| `status` | `whatsapp.WhatsappMessageStatus` | Unspecified |
| `synopsis` | string | Unspecified |
| `text` | string | Unspecified |
| `timestamp` | string | Unspecified |
| `trackid` | string | Unspecified |
| `type` | `whatsapp.WhatsappMessageType` | Unspecified |
| `url` | `whatsapp.WhatsappMessageUrl` | Unspecified |
| `whatsmeowid` | string | Unspecified |
| `wid` | string | Unspecified |

## whatsapp.WhatsappMessageAds

| Field | Type | Presence |
| --- | --- | --- |
| `app` | string | Unspecified |
| `id` | string | Unspecified |
| `sourceid` | string | Unspecified |
| `sourceurl` | string | Unspecified |
| `thumbnail` | `whatsapp.WhatsappMessageThumbnail` | Unspecified |
| `title` | string | Unspecified |
| `type` | string | Unspecified |

## whatsapp.WhatsappMessageDebug

| Field | Type | Presence |
| --- | --- | --- |
| `event` | string | Unspecified |
| `info` | JSON value | Unspecified |
| `reason` | string | Unspecified |

## whatsapp.WhatsappMessageStatus

string

## whatsapp.WhatsappMessageThumbnail

| Field | Type | Presence |
| --- | --- | --- |
| `data` | string | Unspecified |
| `mime` | string | Unspecified |
| `urlprefix` | string | Unspecified |

## whatsapp.WhatsappMessageType

integer

## whatsapp.WhatsappMessageUrl

| Field | Type | Presence |
| --- | --- | --- |
| `description` | string | Unspecified |
| `reference` | string | Unspecified |
| `thumbnail` | `whatsapp.WhatsappMessageThumbnail` | Unspecified |
| `title` | string | Unspecified |

## whatsapp.WhatsappPin

| Field | Type | Presence |
| --- | --- | --- |
| `action` | string | Unspecified |
| `duration` | integer | Unspecified |
| `expiresat` | string | Unspecified |
| `messageid` | string | Unspecified |

## whatsapp.WhatsappPoll

| Field | Type | Presence |
| --- | --- | --- |
| `options` | Array of string | Unspecified |
| `question` | string | Unspecified |
| `selections` | integer | Unspecified |
