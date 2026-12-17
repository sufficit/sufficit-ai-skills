# Contacts

## Identity and discovery

Contacts are identified exclusively by GUID. Search the live OpenAPI by `contact search`, `contact attribute`, `contact important` or `contact delete` before calling. Use the authenticated user's default directory unless the user has chosen another authorized directory. The search parameter `contextId` scopes that directory. On `403`, check the request and report the refused operation and scope. Never try unrelated directories or GUIDs.

The usual attribute keys are:

| Information | `key` | Use of `value` and `description` |
| --- | --- | --- |
| Name/title | `titulo` | name in `value` |
| Email | `email` | `value` address; optional `description` label |
| Telephone | `phone` | `value`; type as `cellular` or `business` in `description` |
| CPF/CNPJ | `cadastro` | `value` document |
| Social network | `social` | `value` = @handle or profile URL; network name (`instagram`, `facebook`, `linkedin`...) in `description`. Shown in the "Redes Sociais" field of the Blazor contact page; do not use the network name as `key` |
| Campaign note | `campanha_<campaign>` | outcome or summary in `value`; label such as `aceite`, `recusa`, `retorno` in `description` — the same `key` may repeat with different labels, one attribute per outcome. Custom keys like this do not appear in the standard Blazor contact fields; read them through the attribute API |
| Tag | `marcador` | category in `value`; tag label in `description` |
| Owner | `idproprietario` | link managed by server in creation |
| Group | `idgrupo` | directory group membership |

Do not invent keys for known data. Preserve the received spelling in existing custom attributes.

## Find a customer by name

Keep any trusted customer binding. For a name lookup use `contact_search` or
`POST /Contact/Search`. Filter by name with `value.keys` and project just the
title with the outer `keys` so unrelated directory identifiers stay out of the result.

```json
{"value":{"text":"ACME","keys":["titulo"]},"keys":["titulo"]}
```

For one unambiguous customer, use the top-level `id` as a candidate customer
`contextId`. Never substitute an attribute's `value` or `description`, including
`idproprietario` and `idgrupo`. If matches are ambiguous or conflict with the binding,
resolve the discrepancy before proceeding. Confirm the candidate in an authorized
read of the requested resource, checking both its identity and its customer.
Apply the [write checks](customer-write-context.md) separately.

## Resolve a customer's name from a known context GUID

For an authorized customer lookup, use the known customer/context GUID as `contactid` in `GET /Contact/Title?contactid=<GUID>`. Discover the operation in the live OpenAPI first. HTTP `200` returns an object with `title`; use that value as the customer display name. This lookup returns only the title, not a full commercial record or proof of active services.

`GET /Sales/Customer?id=<GUID>` reads a separate commercial customer record. Its `204` does not establish that the contact is absent, that the customer is legacy, or that the name cannot be obtained. Similarly, an empty `Sales/Clients` result is not proof that the contact has no title. Keep the same GUID and query `Contact/Title` before reporting that the name is unavailable. Do not label the customer as legacy without separate evidence.

If `Contact/Title` also returns `204`, report that this lookup returned no title; do not infer that the customer does not exist. Treat authentication and authorization errors as errors, not missing data. If the route is not available through the connected tools, report that limitation rather than bypassing authentication or switching to a database.

## Search and check

Prefer `POST /Contact/Search` as it accepts filters and attribute projection. A typical text search has this form, adapted to the context and request:

```json
{
  "contextId": "CONTEXT-GUID",
  "value": {
    "text": "search term",
    "exactmatch": false,
    "keys": ["titulo", "email", "phone", "cadastro"]
  },
  "keys": ["titulo", "email", "phone", "cadastro", "marcador"],
  "limit": 20
}
```

For a known GUID, use `contactId` and limit 1. Reading one contact by GUID (card, attribute, important flag) also requires access to it through its owner or group; changing it requires being its owner or a manager. Answer `204` means that nothing was found in the scope consulted. Do not conclude that contact does not exist in all contexts and does not extend the search without authorization.

Before changing, mark or delete, recover the contact and confirm GUID, title and relevant attribute. If name, phone number or email matches multiple people, present the options and do not choose by yourself.

## Create and update

`POST /Contact` creates when `id` is the empty GUID and updates when it receives an existing GUID. The body contains `attributes`, each with `key`, `value` and `description`. In creation, the server generates GUID and adds the session owner. Include at least `titulo` and only the requested data.

To edit an isolated attribute, prefer `POST /Contact/Attribute?contactid=...` with body as:

```json
{
  "key": "email",
  "value": "person@example.com",
  "description": "work"
}
```

This operation identifies an attribute by combining `key` and `description`. Read the existing value before: changing the description can create another attribute instead of renaming the previous one. To remove a specific attribute, discover and use `DELETE /Contact/Attribute` with exact `contactid`, `key` and `description`. Do not use empty value as shortcut for deletion.

When full update by `POST /Contact` is required, preserve existing attributes that are not part of the request. The endpoint adds or changes the attributes sent, but the agent should not treat a short answer as proof that the entire record remains correct; rereads the contact after writing.

## Record a social network handle

Use `POST /Contact/Attribute?contactid=<GUID>` through `fetch`, one attribute per network:

```json
{
  "key": "social",
  "value": "@handle",
  "description": "instagram"
}
```

Read the contact's `social` attributes first and update only with the same `description`. The description names the network and is part of the attribute's identity, so never place evidence, sources or notes there: each different text creates another attribute. Keep match evidence outside the contact. For a batch, write one contact, confirm it with `GET /Contact/Attribute/Value?contactid=<GUID>&key=social&description=instagram`, and only then continue.

## When a contact write is refused

Writing does not depend on an OAuth scope of its own, so a successful read says nothing about a refused write. The server allows a change to the contact's owner (`idproprietario`), and to managers and administrators. `GET /Contact/CanUpdate?contactid=<GUID>` answers `true` or `false` without changing anything: use it before a batch and when a refusal needs explaining.

Read the status together with the body:

- `POST /Contact` answers `403` and `POST /Contact/Attribute` answers `401`, both with `you cannot update this contact`, when the user lacks permission on that contact. Report the refusal; reconnecting the account does not change it.
- `authentication_required` from an `mcp__sufficit_api__*` tool, or a `401` without that message, does not prove a permission problem. The MCP session lives in one API node and is lost when the node restarts or traffic fails over, which also happens during deploys.

After an MCP failure, call `mcp_refresh` once `nextRetryAt` has passed. An earlier call returns the previous error without reaching the server. Then read the attribute to learn whether the write took effect, and repeat it only if it did not. The attribute routes are not published as MCP tools, so `fetch` still reaches them while MCP is disconnected.

Do not report that the session lacks write permission, or ask the user to reconnect, until a call made after that recovery was refused. The notice that a sign-in predates the API scopes is unreliable on opaque tokens: treat it as a hint until a call confirms it.

## Importance and deletion

`POST /Contact/Important` receives `contactid`, `status` and an optional description. Marking as important protects contact against ordinary deletion. When removing the important flag, use the same description when it exists and validate the state afterwards.

`DELETE /Contact?contactid=...` permanently removes all contact attributes. Run only when the user requests deletion after an immediate reading that confirms the exact target. Inform that it is permanent and obtain confirmation if the initial request does not demonstrate knowledge of it. Do not automatically remove the important mark to make the deletion pass. Administrators may ignore this protection on the server, so the prior verification remains mandatory.

After any writing, do a new search by GUID and report the observed state. Minimize CPF/CNPJ, phones, addresses and emails in the user response.
