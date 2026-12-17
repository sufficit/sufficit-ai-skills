# Asaas delivery through Run and Fleet

## Provider contract

Asaas delivers a JSON object with a top-level `id` and `event`, followed by a
resource object such as `payment` or `invoice`. Asaas reuses the event ID on
redelivery. A receiver verifies the `asaas-access-token` header against the
configured `authToken`. Acknowledge with HTTP 200 after durable admission and
handle it asynchronously. Keep the token and full provider payload inside the
authorized receiver. Where a downstream agent only needs to announce a state
change, forward an allowlisted projection such as event ID, event type and
resource ID scoped to the subscription's account and context.

For a paid charge, distinguish `PAYMENT_RECEIVED` from `PAYMENT_CONFIRMED`.
For an NFS-e, use `INVOICE_AUTHORIZED`, `INVOICE_ERROR`, `INVOICE_CANCELED` or
`INVOICE_CANCELLATION_DENIED` as appropriate. A scheduled invoice or a pending
cancellation is still processing. Check the current provider catalog before
using a new event name.

- [Webhook registration](https://docs.asaas.com/reference/criar-novo-webhook)
- [Callback authentication and acknowledgement](https://docs.asaas.com/docs/receba-eventos-do-asaas-no-seu-endpoint-de-webhook)
- [Event identifiers and redelivery](https://docs.asaas.com/docs/como-implementar-idempotencia-em-webhooks)
- [Webhook event catalog](https://docs.asaas.com/docs/eventos-de-webhooks)

## Personal Run executor

Run accepts an executor hook on behalf of the sleeping agent, stores admitted
events and wakes the executor. Use a trusted receiver for the Asaas side. The
generic Run hook is keyed by its URL and responds with HTTP 202. Its payload and
forwarded headers can appear in a hook conversation, so keep the provider token
and excess data out of the event sent to Run.

When a managed receiver is in place and preserves `id` and `event`, these are
the arguments for monitoring the outcome of one NFS-e through
`trigger_hook_create`:

```json
{
  "name": "Asaas NFS-e outcome",
  "filter": {
    "event": ["INVOICE_AUTHORIZED", "INVOICE_ERROR"],
    "invoice.id": ["inv_example"]
  },
  "idempotency_key": "{id}"
}
```

Use the actual resource ID and the projection fields exposed by the receiver.
Record the Run hook ID and provider subscription ID. Keep the one-time URL in
the integration so `trigger_hook_list` can later identify the hook without
revealing its key. To verify, use `trigger_hook_deliveries` and the corresponding
turn in `Gancho: <name>`.

[Genius cloud-agent trigger tools](https://github.com/sufficit/sufficit-ai-genius/blob/main/skills/agent-triggers/SKILL.md)

## Fleet-managed service executor

An authorized Fleet operator or backend creates an enabled Fleet webhook trigger
for the right company and mission template, and provisions the matching Run
service trigger named `fleet:<trigger GUID>`. The Run reconciler retains an
already provisioned webhook while its Fleet trigger is enabled. It does not
create the external sender subscription. The service API uses the configured
ServiceAccount; it is separate from personal executor hooks.

Run sends its signed envelope to `POST /api/fleet/hooks/run`. Preserve that
signature and the context binding. A relay using Fleet's current generic event
mapper supplies the verified Asaas event name in `X-Sufficit-Event`; the mapper
otherwise reads a GitHub event header and does not extract Asaas's JSON `event`
as the Fleet event name. Align the projection with the chosen Fleet trigger
filter and template. Check the trigger's delivery history and the mission ID
before confirming an observed event reached the agent.

The current Run service-signature schemes cover GitHub, Sufficit HMAC and
Telegram. The Asaas token and HTTP 200 contract belong at an approved provider
receiver. Keep this in the integration service, including provider credentials,
tenant validation and subscription lifecycle. Use the existing fiscal ingress
and a scoped relay for corporate invoice events where one is configured.

- [Run service triggers](https://github.com/sufficit/sufficit-services-run/blob/main/docs/SERVICE-TRIGGERS.md)
- [Fleet event intake and mapping](https://github.com/sufficit/sufficit-fleet/blob/main/runtime/RunTriggerEvents.cs)
