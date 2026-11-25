# WhatsApp groups through the Hermes QuePasa API

Use the Hermes host and bearer token from the connected account. Discover the
native group operation first. If the host catalog lacks it, follow the
[connected API path](connected-execution.md) and use the contract below. Check
routes against the installed Hermes release if its public OpenAPI omits plugin
endpoints. Older builds may support creation and participant management before
the v2 listing, invite retrieval and account-token grants described here.

## Resolve the inbox and access

Use the account's inbox list or existing conversation context to find the
direct QuePasa WhatsApp inbox. Use its Hermes `uuid` in `target.inbox_uuid`.
For existing groups, use the external WhatsApp JID ending in `@g.us` as
`target.group_id`. Resolve it from the group list or verified conversation
context. A contact UUID, a conversation UUID and a WhatsApp JID identify
different resources.

An account administrator can give a scoped account token `quepasa.group.read`
or `quepasa.group.write`. Write includes read. The grant applies to the
selected QuePasa inboxes in the owning account. An empty inbox selection for a
new account token includes current and future inboxes in that account.
`inbox.read` is separate and is needed if the token must discover inboxes
through the account inbox API. For a personal credential, inbox access permits
group reads. Listing participants via `/participants`, reading join requests
and managing existing groups require an account administrator. Group creation
and candidate search also support an assigned agent when the inbox administrator
has enabled group creation for all assigned agents. The connected WhatsApp
number needs the corresponding group rights at the provider.

## Routes and payloads

All routes below are relative to `/api/v2/quepasa_channel/groups`. Send
`Authorization: Bearer <token>`. GET requests use URL-encoded query keys
`target[inbox_uuid]` and, for a specific group, `target[group_id]`. JSON
writes use `{"target":{"inbox_uuid":"…","group_id":"…"},"data":{…}}`.
Use the inbox alone for group listing, candidate search and creation.

| Operation | Method and suffix | Inputs or response fields |
| --- | --- | --- |
| List joined groups | `GET` | `data.groups[]` contains `group_id` and `title`. |
| Find existing contacts for a group | `POST /candidates` | Use `search: {query, page}` beside `target`. Pass the returned `data.contacts[].member_id` to the provider operation and check `data.has_more`. |
| Create a group | `POST` | `data.title` is 1–25 characters. Send at least one `data.participants` entry as a phone with country code or a full `@lid`. The response supplies `group_jid`, `contact_uuid`, `conversation_uuid` and `warnings` when available. |
| Read group details | `GET /manage` | `data.group`, `data.participants`, `data.self_identifiers` and `data.can_manage`. |
| Read the invite link | `GET /invite` | `data.invite_url`. Share it with the intended recipient when authorized. |
| Read pending join requests | `GET /requests` | `data.requests`. |
| Read participants | `GET /participants` | `data.group` and `data.participants`. |
| Add or remove participants | `POST /participants` or `DELETE /participants` | Send `data.participants` in JSON for both verbs. Check each `data.results[]` entry and the optional `data.invite_url`. |
| Manage an existing group | `PATCH /manage` | Send `data.action` and the action fields below. |

Creation accepts an optional `description`, `disappearing_timer` and
object `permissions`. The permission fields are
`members_can_send_messages`, `members_can_edit_group_settings`,
`members_can_add_members` and `admin_approval_required`. Use booleans.
Disappearing message timers are `0`, `86400`, `604800` or `7776000` seconds.
For a JPEG photo use multipart with bracketed field names, including
`target[inbox_uuid]` and `data[photo]`.

For `PATCH /manage`, include the group JID and one action per request.

| `data.action` | Additional fields in `data` |
| --- | --- |
| `name`, `description` | `name` or `description`. The description limit is 2,048 characters. |
| `permissions` | The changed permission booleans and/or `disappearing_timer` directly under `data`. |
| `promote`, `demote`, `approve`, `reject` | `participants` array. |
| `photo` | JPEG in `data[photo]` with multipart `target[inbox_uuid]`, `target[group_id]` and `data[action]`. |
| `remove_photo`, `revoke_invite`, `leave` | No additional fields. Leaving ends the session's group membership and keeps the Hermes conversation. |

Use the dedicated participant routes for add/remove when per-number confirmation
matters. An add can return `added`, `already_member`, `privacy_restricted`,
`error` or `unconfirmed`. A removal can return `removed`, `not_a_member`,
`error` or `unconfirmed`. If privacy blocks a direct add, inspect the returned
invite URL and report the invitation as a separate step.

## Create a group and confirm it

Resolve the authorized inbox and participants first. The example uses a
configured Hermes URL and token, a verified inbox UUID and a resolved phone.

```bash
jq -n --arg inbox "$INBOX_UUID" --arg title "$GROUP_TITLE" --arg phone "$MEMBER_ID" \
  '{target:{inbox_uuid:$inbox},data:{title:$title,participants:[$phone]}}' |
  curl --fail-with-body -sS "$HERMES_URL/api/v2/quepasa_channel/groups" \
    -H "Authorization: Bearer $HERMES_TOKEN" \
    -H 'Content-Type: application/json' --data-binary @-
```

Check `ok`, `data.group_jid`, `data.warnings` and the returned
`conversation_uuid`. Verify the group and its participants with `GET /manage`.
If options or Hermes conversation creation produced warnings, report what
WhatsApp created and what is pending. After a timeout or missing JID, reconcile
with a group read before retrying creation. A repeated create can create a
second WhatsApp group.

Source contract in Hermes is under `plugins/channel-quepasa/routes.rb` and
`plugins/channel-quepasa/app/controllers/api/v2/quepasa_channel/`.
