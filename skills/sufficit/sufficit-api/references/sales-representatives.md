# Sales representatives

[Índice de vendas](sales.md) · [Sufficit API](../SKILL.md)

Representatives are contacts identified by GUID. Discover the routes in the live OpenAPI by `representative customers`, `representative list` or `representatives` before calling.

## Customer portfolio

`GET /Sales/Representative/Customers?representativeId=...` returns the representative's own row first and then every customer with a service commissioned to it, with `title`, `balance`, `commitment`, `activeServices` and `entries` (inbound numbers). The portfolio also keeps former customers whose commissioned services ended; they come with `activeServices = 0`.

Always narrow the request instead of reading the whole list:

- `onlyActive=true`: only customers with at least one service active now;
- `filter`: customer title fragment or exact customer GUID;
- `skip` and `take`: pages ordered by title;
- `includeRepresentative=false`: omits the representative's own row.

The `X-Total-Count` response header carries the filtered total before paging. To count the active portfolio, call with `onlyActive=true&includeRepresentative=false&take=1` and read the header; to list it, page with `take` of up to 100 and keep going while rows remain. Never sum `activeServices` from a truncated answer.

The representative itself may read its own portfolio; managers and administrators may read any.

## Which count to use

- Active portfolio: `Representative/Customers` with `onlyActive=true` (header `X-Total-Count`). This is the official count of a representative's active customers.
- `GET /Sales/Representative/List` (management only) counts every customer ever commissioned, including former ones.
- `GET /Sales/Representatives/ById` shows `customers` and `commissionedCustomers` from the commission program registry. A representative whose portfolio was not yet registered there shows `0`; this is not the size of its customer base.

## Managing representatives (management only)

Registry, status and customer assignments live under `/Sales/Representatives`:

- `GET /Sales/Representatives` lists them (`includeInactive=true` adds inactive ones); `GET /Sales/Representatives/ById?id=` reads one.
- `PUT /Sales/Representatives` saves the registry entry, including `status` (`Active` = 1, `Inactive` = 2). Send the whole entry read from `ById` with only the status changed; an inactive representative cannot receive new assignments. Inactivate a representative only when it has no active assignment left.
- `GET /Sales/Representatives/Assignments?customerId=` or `?representativeId=` lists assignments (`includeEnded=true` adds ended ones). `roles`: `1` referral (commissioned, `share` up to 100%), `2` financial responsible (payer), `3` both.
- `POST /Sales/Representatives/Assignments` creates or replaces an assignment (`effectiveUtc` may be in the past, e.g. a historical payer).
- `DELETE /Sales/Representatives/Assignments?id=&reason=` ends it now. To record a relationship that already ended before it was registered (for example, a per-customer commission replaced by a fixed contract at the start of the year), add `endUtc=YYYY-MM-DDT00:00:00Z`: it must be after the start and not in the future, and `reason` is then required. History is kept; nothing is charged or refunded.

Show the user the customers and dates before ending assignments in bulk, then report each result.

## Customer contact data

For the display name of a known customer/context GUID, follow [the contact-title lookup](contacts.md#resolve-a-customers-name-from-a-known-context-guid). An empty commercial customer record does not prove the contact is absent or legacy.

The portfolio returns aggregates only, never the customers' e-mail or phone. A representative's permission does not extend to its customers' records. Do not try to obtain them by passing a customer GUID as `contextId` or `contactId` to `POST /Contact/Search`; the server refuses it (`403`) and it is outside the authorised scope. When a campaign needs contact data, report that it requires an export authorised by Sufficit management.
