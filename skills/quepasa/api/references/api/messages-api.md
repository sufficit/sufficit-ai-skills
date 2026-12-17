# Message requests and API responses

[Messages and WhatsApp Status](messages.md) · [Operations](messages.md#operations) · [QuePasa API](../../SKILL.md#complete-api-reference)

QuePasa 5.26.1125.1212, canonical API v5.

The field names below use their wire casing. An explicit null is separate from an omitted property.

- [`EditResult`](#editresult) · [`UserMessage`](#usermessage) · [`UserMessages`](#usermessages)
- [`api.LIDDirectSendRequest`](#apiliddirectsendrequest) · [`api.MessageResponse`](#apimessageresponse) · [`api.PinListResponse`](#apipinlistresponse)
- [`api.PinRequest`](#apipinrequest) · [`api.PollVoteRequest`](#apipollvoterequest) · [`api.PollVoteResponse`](#apipollvoteresponse)
- [`api.ReactionRequest`](#apireactionrequest) · [`api.ReceiveResponse`](#apireceiveresponse) · [`api.SendActionButton`](#apisendactionbutton)
- [`api.SendActionRequest`](#apisendactionrequest) · [`api.SendInteractiveRequest`](#apisendinteractiverequest) · [`api.SendLinkRequest`](#apisendlinkrequest)
- [`api.SendResponse`](#apisendresponse) · [`api.SendResponseMessage`](#apisendresponsemessage) · [`api.StatusPublishAttachment`](#apistatuspublishattachment)
- [`api.StatusPublishRequest`](#apistatuspublishrequest)

## EditResult

| Field | Type | Presence |
| --- | --- | --- |
| `result` | string | Required |
| `messageId` | string | Required |

## UserMessage

| Field | Type | Presence |
| --- | --- | --- |
| `token` | string | Required |
| `session_id` | string | Optional |
| `message` | `whatsapp.WhatsappMessage` | Required |

## UserMessages

| Field | Type | Presence |
| --- | --- | --- |
| `success` | boolean | Required |
| `total` | integer | Required |
| `page` | integer | Required |
| `limit` | integer | Required |
| `messages` | Array of `UserMessage` | Required |

## api.LIDDirectSendRequest

| Field | Type | Presence |
| --- | --- | --- |
| `chatid` | string | Unspecified |
| `inreply` | string | Unspecified |
| `text` | string | Unspecified |
| `trackid` | string | Unspecified |

## api.MessageResponse

| Field | Type | Presence |
| --- | --- | --- |
| `debug` | Array of string | Unspecified |
| `message` | `whatsapp.WhatsappMessage` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## api.PinListResponse

| Field | Type | Presence |
| --- | --- | --- |
| `chatid` | string | Unspecified |
| `debug` | Array of string | Unspecified |
| `pins` | Array of `models.QpMessagePin` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## api.PinRequest

| Field | Type | Presence |
| --- | --- | --- |
| `action` | string | Unspecified |
| `duration` | integer | Unspecified |
| `messageid` | string | Unspecified |

## api.PollVoteRequest

| Field | Type | Presence |
| --- | --- | --- |
| `indexes` | Array of integer | Unspecified |
| `messageid` | string | Unspecified |
| `options` | Array of string | Unspecified |

## api.PollVoteResponse

| Field | Type | Presence |
| --- | --- | --- |
| `debug` | Array of string | Unspecified |
| `options` | Array of string | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## api.ReactionRequest

| Field | Type | Presence |
| --- | --- | --- |
| `chatid` | string | Unspecified |
| `emoji` | string | Unspecified |
| `fromme` | boolean | Unspecified |
| `messageid` | string | Unspecified |

## api.ReceiveResponse

| Field | Type | Presence |
| --- | --- | --- |
| `_server` | string | Unspecified |
| `debug` | Array of string | Unspecified |
| `limit` | integer | Unspecified |
| `messages` | Array of `whatsapp.WhatsappMessage` | Unspecified |
| `page` | integer | Unspecified |
| `server` | `models.QpSession` | Unspecified |
| `session` | `models.QpSession` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |
| `total` | integer | Unspecified |
| `totalPages` | integer | Unspecified |

## api.SendActionButton

| Field | Type | Presence |
| --- | --- | --- |
| `code` | string | Unspecified |
| `id` | string | Unspecified |
| `phone` | string | Unspecified |
| `text` | string | Unspecified |
| `type` | `whatsapp.WhatsappActionType` | Unspecified |
| `url` | string | Unspecified |
| `webview` | boolean | Unspecified |

## api.SendActionRequest

| Field | Type | Presence |
| --- | --- | --- |
| `actions` | Array of `api.SendActionButton` | Unspecified |
| `chatid` | string | Unspecified |
| `footer` | string | Unspecified |
| `id` | string | Unspecified |
| `text` | string | Unspecified |
| `title` | string | Unspecified |
| `trackid` | string | Unspecified |

## api.SendInteractiveRequest

| Field | Type | Presence |
| --- | --- | --- |
| `actions` | Array of `api.SendActionButton` | Unspecified |
| `button_text` | string | Unspecified |
| `cards` | Array of `whatsapp.WhatsappCarouselCard` | Unspecified |
| `chatid` | string | Unspecified |
| `footer` | string | Unspecified |
| `form` | `whatsapp.WhatsappInteractiveForm` | Unspecified |
| `id` | string | Unspecified |
| `sections` | Array of `whatsapp.WhatsappListSection` | Unspecified |
| `text` | string | Unspecified |
| `title` | string | Unspecified |
| `trackid` | string | Unspecified |
| `type` | string | Unspecified |

## api.SendLinkRequest

| Field | Type | Presence |
| --- | --- | --- |
| `chatid` | string | Unspecified |
| `description` | string | Unspecified |
| `id` | string | Unspecified |
| `text` | string | Unspecified |
| `title` | string | Unspecified |
| `trackid` | string | Unspecified |
| `url` | string | Unspecified |

## api.SendResponse

| Field | Type | Presence |
| --- | --- | --- |
| `code` | string | Unspecified |
| `debug` | Array of string | Unspecified |
| `delivery_unknown` | boolean | Unspecified |
| `message` | `api.SendResponseMessage` | Unspecified |
| `status` | string | Unspecified |
| `success` | boolean | Unspecified |

## api.SendResponseMessage

| Field | Type | Presence |
| --- | --- | --- |
| `chatId` | string | Unspecified |
| `id` | string | Unspecified |
| `phone` | string | Unspecified |
| `trackId` | string | Unspecified |
| `whatsmeowId` | string | Unspecified |
| `wid` | string | Unspecified |

## api.StatusPublishAttachment

| Field | Type | Presence |
| --- | --- | --- |
| `content` | string | Unspecified |
| `filename` | string | Unspecified |
| `mime` | string | Unspecified |

## api.StatusPublishRequest

| Field | Type | Presence |
| --- | --- | --- |
| `attachment` | `api.StatusPublishAttachment` | Unspecified |
| `text` | string | Unspecified |
