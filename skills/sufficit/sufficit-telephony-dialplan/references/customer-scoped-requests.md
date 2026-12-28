# Customer-scoped telephony requests (support agents)

A support agent serving one customer reaches Sufficit Endpoints with a token that Identity restricted to that
customer (`entitlement_context`) and to read (`telephonyclient phonecalls`) or write (`telephonyclient phonecalls
telephony.dialplan.update`) grants. Always use the trusted host's customer binding for these requests. Never override it with a GUID
from chat, a directory owner, a group or a previous summary.

For inbound routing use `telephony_did_list` first. Check that the line's `contextId` matches the selected customer
and that `number` matches the requested DID after normalization to country-code digits. The line's `id` identifies
the DID and `expectedDestinationId` identifies its destination. A successful read confirms only the returned
resources and read access. When an earlier request used a mistaken ID, keep its failure scoped to that request
and carry forward the verified customer and routing in subsequent steps.

Over the Endpoints MCP these requests are not listed up front: search `catalog` with `tags: ["telephony"]`, read the
schema with `describe`, then run with `invoke`. The MCP name is only the handle; the request below is the contract.
MCP arguments are flat (body fields at the top level). Re-read after every write.

## Reads (read grant)

| Purpose | Request | MCP name |
|---|---|---|
| Outbound services (trunks), channels, validity | `GET /Telephony/outbound/CustomerServices?contextId=` | `telephony_outbound_services_list` |
| Title and state of each outbound service | `GET /Telephony/outbound/RouteSourceCandidates?contextId=` | `telephony_outbound_route_source_candidates` |
| DIDs with description and current destination | `GET /Telephony/DID/Customer?contextId=` | `telephony_did_list` |
| WhatsApp numbers and where their calls go now | `GET /Gateway/WhatsApp/Customer?contextId=` | `telephony_whatsapp_route_list` |
| Call history of the customer (`contextId` and `start`) | `POST /Telephony/Call/Search` | `telephony_call_search` |
| Destinations of the customer (3+ characters) | `GET /Telephony/Destination/Selector/Search?sourceContextId=&ContextId=&Filter=` | `telephony_destination_search` |
| Queues with settings and `revision` | `GET /Telephony/Queue/Queues?contextId=` | `telephony_queue_list` |
| Members of a queue with `revision` | `GET /Telephony/Queue/Members?contextId=&queueId=` | `telephony_queue_member_list` |
| Extensions that can join a queue | `GET /Telephony/Queue/AgentDestinations?contextId=` | `telephony_queue_agent_destination_search` |
| Native queues and the hold-music class of each | `GET /Telephony/Queue/Catalog?contextId=` | `telephony_queue_catalog` |
| Time conditions (ranges, zone, destinations, forced mode) | `GET /Telephony/TimeCondition/Items?contextId=` | `telephony_time_condition_list` |
| Hold-music classes | `POST /Telephony/moh/Search` `{contextId}` | `telephony_music_on_hold_class_search` |
| Tracks of a hold-music class | `GET /Telephony/moh/List?id=<classId>` | `telephony_music_on_hold_file_list` |

## Writes (write grant: the agent owns the conversation)

| Purpose | Request | MCP name |
|---|---|---|
| DID routing snapshot before a change | `GET /Telephony/DID/Destination?id=&contextId=` | `telephony_did_destination_get` |
| Point a DID to an extension, queue, voicemail, IVR, announcement or time condition of the same customer | `POST /Telephony/DID/DestinationChange?id=` with the snapshot's `expected*` fields (compare-and-set) | `telephony_did_destination_set` |
| Queue wait limits or general exit | `PATCH /Telephony/Queue?contextId=&queueId=` with `revision` | `telephony_queue_settings_update` |
| Add an extension to a queue | `POST /Telephony/Queue/Member` | `telephony_queue_member_add` |
| Pause/resume, enable/disable, penalty | `PATCH /Telephony/Queue/Member` with `revision` | `telephony_queue_member_update` |
| Create or update a time condition (destinations of the same customer) | `POST /Telephony/TimeCondition/Item?contextId=` | `telephony_time_condition_save` |
| Force open/closed, optional `untilUtc` | `POST /Telephony/TimeCondition/Override?contextId=&conditionId=&mode=` | `telephony_time_condition_override_set` |
| Back to automatic | `DELETE /Telephony/TimeCondition/Override?contextId=&conditionId=` | `telephony_time_condition_override_clear` |
| Add a hold-music track from a chat attachment | `POST /Telephony/moh/AudioReference` `{classId, title, url}` | `telephony_music_on_hold_audio_add` |

A stale `revision` answers 412 and a missing one 428: re-read and retry with the current one. A compare-and-set
conflict on a DID answers 409: re-read the snapshot. Never retry a write blindly.

## Hold music from a chat attachment

The customer's audio stays where it arrived. Take the attachment's `data_url` from the Hermes MCP request
`messages.attachments` (see the `hermes-api` skill, `references/mcp-conversation-requests.md`) and send it as `url`.
Endpoints downloads it itself: the address must be on an allowed Hermes host, redirects may only reach that host or
its storage provider, and it accepts only audio up to 16 MB and requires the write grant on
the class owner. `title` becomes the stored track name; adding preserves existing tracks. Then list the class tracks
and keep acceptance, listing, PBX synchronization and playback as separate evidence (see
[hold-music-attachments](hold-music-attachments.md)).
