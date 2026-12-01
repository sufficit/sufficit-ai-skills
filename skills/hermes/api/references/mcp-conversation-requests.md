# Hermes MCP: conversation requests for a contact-scoped session

A support agent serving one conversation reaches the Hermes MCP with a token that Hermes restricted to that
conversation's contact (`contact_id`) and to reads (`mcp.read`). The token sees only that contact, its conversations
and their messages; account-wide requests (contact search, users, inboxes) are refused. Replies to the customer go
through the mission result, never through the MCP.

These requests are not listed up front: search `catalog` (for example `{"action":"search","query":"history"}`), read
the schema with `describe`, then run with `invoke` (`{"name": "...", "arguments": {...}}`).

| Purpose | Request | Arguments |
|---|---|---|
| Read the conversation page by page, private notes included | `messages.history` | `conversation_id`, optional `before` (message id), `limit` ≤ 100; repeat with `next_before` until it is empty |
| Earlier conversations of the contact, with short public excerpts | `conversations.contact_history` | optional `exclude_conversation_id`, `page`, `limit` ≤ 20 |
| Attachments of one message (metadata, no bytes) | `messages.attachments` | `message_id`, optional `conversation_id` |
| Find text across the contact's conversations | `message_search.contact` | `query`, optional `from`/`to` (ISO 8601, inclusive), `page`, `limit` |
| Find text inside one conversation | `message_search.conversation` | `conversation_id`, `query` |

## Attachments

`messages.attachments` returns `file_type`, `content_type`, `file_size`, `data_url`, `proxy_url` and `external_url`.
Give other services `proxy_url`: Hermes serves the signed file itself on its own host. `data_url` may redirect to the
storage provider on another host, which services that allow-list Hermes refuse. A transcription is not the file.

## Evidence

History is context, not proof of the current intent. Quote what the customer actually wrote; keep what was reported,
verified and changed separate.
