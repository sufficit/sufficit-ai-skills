# Telephony credit purchases and commitments

## Interpret the business request

Keep two concepts strictly apart. A **call-credit purchase** ("compra de créditos para
chamadas") buys credit for calls: a financial debit plus credit in the "saldo de créditos
para chamadas". A **payment** ("pagamento": boleto, card, PIX, TED) is money received; it
is a ledger credit with no telephony effect. The screens and new ledger descriptions
follow these terms since 13/11/2026: "Pagamento por boleto bancário" and "Limite de
créditos". Older rows and the kind codes `recb`/`recc`/`rect` still read "recarga" for
payments. Never treat a payment as delivered call credit, or a purchase as money
received.


At Sufficit, **“lançar saldo” means buying telephony credit**. The same applies to
“colocar saldo” or “adicionar crédito para ligações”. Do not ask whether this
means recording a financial receipt or granting a promotional benefit. An explicit
request for a different product or a bonus has its own workflow; do not override it.

Financial receipts are recorded exclusively by the integration systems. Agents do
not register receipts, mark payments received or manufacture financial credit to
fund a purchase. A financial debit produced by an authorized service purchase is
part of that purchase, not a manual receipt.

| Requested outcome | Effect |
|---|---|
| “Lançar R$ X de saldo” | One telephony credit purchase, with its commercial service, financial debit/funding and delivered call credit. |
| “Lançar saldo” on a monthly tariffed trunk | Extra recharge on the same contract for the requested amount; schedule, periods and commitment unchanged. |
| “Firmar comprometimento de R$ X por mês” | Agreement only: amount, cycle and anniversary. No purchase, debit, call credit or automatic renewal is implied. |
| “Comprar R$ X automaticamente todo mês” | Explicit recurring purchase with agreed amount and calendar; retain past purchases and receipts. |
| Correct a previous purchase | Audited correction of the identified original operation; no compensating duplicate service. |

A credit's validity is separate from its purchase frequency. The current ordinary
one-off purchase flow grants six months of validity; that does not establish a
six-month purchase cycle or authorize monthly purchases. A tariff such as BRL/min
prices consumption; it is not the purchase amount or monthly commitment.

## Classify the tariffed trunk before buying (mandatory)

Before any "lançar saldo", read the customer's current `TRONCO TARIFADO` contract(s)
(`GET /Sales/Contract/Search` with the customer `ContextId`) and classify it:

| Model | Evidence | Only allowed writer |
|---|---|---|
| **Monthly** (mensal) | `source: Native`, `end: null`, monthly due day / `nextDueDate`, usually `automationEnabled: true` | `POST /Sales/CallCreditPurchase/Extra` on that same contract |
| **One-off** (avulso, 6 months) | `source: LegacySales` or a finite `end` about six months after `start` | `POST /Sales/CallCreditPurchase` |

Rules:

1. **Monthly:** use only the extra recharge on the same contract, for the amount
   the manager asked for; follow
   [the extra recharge rules](#extra-recharge-on-a-monthly-tariffed-trunk). Never call
   `POST /Sales/CallCreditPurchase` for a monthly trunk: it closes the monthly
   contract (gives it an `end`, status Expired) and creates a second, LegacySales
   six-month tariffed trunk. If the financial balance does not cover it, or the
   route refuses the amount, **stop and tell the manager** with the
   amount, monthly value and balances. Do not change the amount on your own, and
   never replace the recharge with a one-off purchase or a second trunk.
2. **One-off:** use `CallCreditPurchase` and afterwards confirm that the screen
   still shows exactly one active tariffed trunk (the previous one-off is replaced).
3. If more than one active tariffed contract exists, or the model is ambiguous,
   stop and ask before buying.
4. After any purchase, re-read the contracts. If a monthly contract was closed or a
   second tariffed trunk appeared, **stop and report it to the manager**. Never try
   to fix it by creating bonuses, receipts, one-off services, deleting contracts or
   buying again; the correction is an engineering task.

## Make one credit purchase

1. Resolve the customer by GUID and read existing services/purchases and the
   financial and call balances separately. Classify the tariffed trunk as above.
   Match the requested resource: ordinary outbound and toll-free/0800 credit
   must not be silently substituted. A billed 0800 number or a confirmed
   commitment is not evidence of a delivered top-up.
2. Discover the live purchase operation and inspect its body and authority headers.
   The known ordinary one-off writer is `POST /Sales/CallCreditPurchase` (one-off
   trunks only); it coordinates funding and creation of the corresponding
   service. Do not replace it with independent writes to the balance, a generic
   credits wallet, or a second service-creation call. If the requested resource
   is unsupported by the discovered writer, report that concrete limitation
   rather than buying another kind of credit.
3. Determine the amount from the request. Use the requested instant or the current
   instant for a purchase requested now, keeping UTC on the wire. Do not backdate
   to an old service's end or infer the amount from a commitment, tariff, balance
   or last purchase. Resolve only materially missing customer/amount/resource data.
4. Keep one `operationId` and the same payload for this purchase. The current
   writer also requires `cutoverId` and the commercial authority headers. Obtain
   them through the [commercial session flow](sales.md#renewing-a-legacy-monthly-service),
   not from the user. Supply headers as headers. On authority/revision conflict,
   read fresh state and reconcile before another write; never change operation
   identity to escape a conflict.
5. There is no "trust recharge" (owner, 13/11/2026). A customer who must keep making
   calls, or receiving 0800 calls, without credit gets a negative call limit, set by a
   manager ("Limite de créditos"). Never issue a recharge without funds to cover that need.
   Follow the live writer's payer/funding policy. Do not set `allowWithoutBalance`
   merely because the caller is a manager; purchasing without balance requires
   an explicit authorized exception. Do not invent a payment or financial bonus.
   The ordinary writer needs a previous tariffed service. If it reports that the
   customer has none, inspect the supported initial-service creation flow; do not
   create a dummy predecessor or copy another customer's service.
6. After the write, independently verify the operation/service identity, amount,
   dates, financial debit/funding and delivery of the telephony credit, and that
   a single tariffed trunk remains with its model unchanged. An accepted
   command, positive financial balance or a commercial service alone does not
   prove call credit was delivered. Report a pending/failed leg accurately.

After a timeout or uncertain response, inspect the same operation and its receipts
before retrying. Do not issue another purchase, create a replacement service or
apply direct call-balance changes to compensate for an unverified result. A second
purchase is a separate business effect and needs a separate request.

## Record a commitment without buying credit

Discover `GET /Telephony/Billing/Commitment` and
`POST /Telephony/Billing/Commitment/Confirm` in the deployed OpenAPI. Read the
customer's agreement before writing; Confirm can edit an existing agreement, so
an existing different agreement must be reconciled with the requested change.
If the requested agreement already exists, verify it rather than confirming again.

Confirm accepts a manual agreement without a detected draft: `contextId`, positive
`minimumAmount`, `cycleMonths` from 1 to 12 (default 1), and explicit
`anniversaryUtc` for creation/reactivation without a draft. No draft or recharge
history needs to be manufactured. A discarded draft remains a conflict. A missing
anniversary preserves the current anchor only when editing an active agreement.

The commitment flow permits `manager`, `salesmanager` and `administrator`;
confirmation requires an identified approver and records an audit. A refusal does
not authorize granting roles or using another identity. Verify the saved amount,
cycle and anniversary by GET; use Confirmed/Assessment for independent agreement
and cycle evidence. Check the separate `Commitment/Preference` when 0800 credit
participation is relevant; do not change it implicitly.

A commitment alone never authorizes a purchase or recurring service. For explicit
automatic purchases, discover the deployed recurring-credit flow and check the
existing contract's source, recurrence, funding and next cycle. Do not turn a
one-off service into recurring merely to show the commitment in service history.
If the required recurring configuration is not exposed, report that limitation;
do not synthesize future purchases or backfill a series of services.

For historical settlement without new call credit, billing pauses or mismatched
financial dates, read [service reconciliation](service-reconciliation.md). A
matched debit alone does not prove that credit was delivered.

## Advance renewal for a paid customer without call balance

Owner rule (12/11/2026). When a customer has already paid, the call balance is at or
below zero and the financial balance is positive:

1. Renew the most recent fixed recurring services in advance, on the customer's
   preferred-day calendar. Use whole cycles with no proration, charge or bonus. Never
   debit an already paid competence again.
2. Put the remaining financial balance into call credit on the tariffed service.
   On a one-off trunk, do it only when the tariffed recharges have always had
   the same value, buying whole recharges of that value. On a monthly trunk (a
   commitment with automatic renewal) the leftover becomes an **extra recharge**
   on the same contract for the leftover amount itself, with no same-value or
   whole-multiple restriction; follow
   [the extra recharge rules](#extra-recharge-on-a-monthly-tariffed-trunk).
3. On a one-off trunk, if the recharge values differ, or the leftover is not a
   whole multiple of that value, do not choose an amount. Warn the manager with
   the balance, the past values and the services already renewed.

## Extra recharge on a monthly tariffed trunk

Owner rule (11/12/2026). On a monthly native trunk, “lançar saldo” is only an
extra recharge on the **same contract** through
`POST /Sales/CallCreditPurchase/Extra` (engineering command
`EFSalesProvider.PurchaseExtraRecurringCallCredit`), exposed for managers. The
monthly schedule, periods and commitment stay unchanged. Each extra recharge is
listed in the contract parameter `billing.extra-call-credits.v1` (id, amount,
start, expiration). The services table then shows a second value line: "Neste ciclo:
R$ X do compromisso + R$ Y a mais".

**Amount.** Any positive amount in cents (at least R$ 0,01, two decimals) that
the manager asks for is a valid extra recharge under this rule: smaller than,
equal to or greater than the monthly commitment, and also when the commitment
of the current cycle is already fulfilled; the purchase only adds call credit.
Examples for a R$ 39,00 monthly commitment: one extra recharge of R$ 39,00, or
R$ 15,00 now and R$ 24,00 later.

**What the commitment is.** The minimum accumulated across the eligible
purchases of that cycle, not a floor for each purchase. R$ 39,00 is met by one
R$ 39,00 purchase or by R$ 15,00 + R$ 24,00; no single purchase has to be at
least R$ 39,00. Do not refuse a smaller amount for not reaching the commitment
and do not inflate a requested amount to match it. Read
`GET /Telephony/Billing/Commitment/Assessment` for cycle evidence; an already
fulfilled cycle does not block an extra recharge.

**Before writing.** This document does not state that the route is deployed and
does not fix its payload. Confirm support in the deployed OpenAPI: that the
route exists, its request body, its authority headers and any amount rule it
declares. The route's own description may still repeat the older same-value
rule; the amount rule above supersedes that guidance, but a refusal from the
deployed route is a limitation to report, not to work around. Build the payload
only from what the live document declares, never from this page or from memory,
and take the exact names, types and required fields there. Keep one
`operationId` and the same body on retry and send the authority headers the
document declares (the commercial epoch header in the current flow). If the
route is not deployed, or refuses the requested amount, stop and report that
limitation to the manager instead of working around it.

**Insufficient financial balance.** Stop and tell the manager the amount, the
monthly value and the balances. Never improvise: no one-off
`CallCreditPurchase`, no second tariffed trunk, no bonus or manufactured
receipt, and no amount change on your own.

**After writing.** The extra purchase is funded from the shared balance and
posted on the Brasília civil day. It is delivered by the same funded outbox as
the monthly cycle. Delivery can be refused while the posting date is still in
the future; in that case, resume the same suspended event after it becomes due
and never issue a new purchase. Independently verify that the financial debit
and the delivered call credit equal the **requested** amount, not the monthly
value, that the call balance reflects it, and that the contract is still the
single monthly tariffed trunk. If the debit or the credit differs from the
request, stop and report it; do not issue another purchase to adjust the
difference.

## Preserve service history

Keep original purchase IDs, values, timestamps, delivered credits and financial
receipts. Credit exhaustion or expiry does not authorize rewriting a past purchase.
Do not alter old periods to represent a new purchase, split one purchase into
monthly services, migrate the customer or enable automation as a side effect.

A requested correction uses the supported audited writer and concurrency controls
for the identified operation. To fix only the **amount** of a delivered purchase
(debit, tariffed purchase, call balance and snapshots together), an administrator
uses `POST /Sales/Contract/CallCreditAmountCorrection`; read
[call-credit amount correction](call-credit-amount-correction.md) first. Verify commercial history, its financial effect and
call credit afterward. Do not delete history, write SQL or create unrelated bonus,
receipt or service entries to make the displayed balances agree.
