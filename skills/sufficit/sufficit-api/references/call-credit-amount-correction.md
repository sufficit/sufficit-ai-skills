# Correcting the amount of a delivered call-credit purchase

`POST /Sales/Contract/CallCreditAmountCorrection` — **administrators only**
(role `administrator`). Managers, sales managers, internal-permission users and
integrations receive `403`. Confirm the route in the live OpenAPI with
`sufficit_api_search` before calling it; until the endpoints release containing it
is deployed, the route does not exist and the correction must be escalated. The
body and responses below record the route as designed; once it is published, the
deployed OpenAPI is the authority for the exact contract.

## What it is for

A telephony credit purchase ("lançar saldo", tariffed trunk recharge, monthly
commitment purchase or extra recharge) was recorded with the **wrong amount**, and
the credit was already delivered. Examples: R$ 38,99 typed instead of R$ 39,00,
R$ 39,01 left by a rounding of the old system, a purchase that must match the
agreed monthly commitment.

One purchase is recorded in several places. Before this route, fixing the amount
meant editing each of them directly in the production database:

| Record | What changes |
|---|---|
| Financial debit (`SERVICO:{purchaseId}`) | `-old` → `-new`; the financial balance moves by the difference |
| Tariffed purchase (`telb_call_credit_purchases`, plus the legacy `bilhete_recargas` copy) | amount `old` → `new` |
| Call balance (`telb_balance`) | `+ (new − old)` |
| Legacy renewal of the purchase, when it exists | amount and its successor snapshot |
| Activation credit of the purchase, when it exists | credited amount |
| Contract parameter snapshots that repeat the purchase (extra recharges, legacy renewal snapshot, service lineage) | `Amount`/`Value` of that purchase only |
| Customer audit (`fina_customer_audits`) | new entry: who, when, why, before/after of every value |

By design, the route changes all of them in **one transaction**: if any record does
not hold the expected amount, nothing is changed.

## Problems it solves

- A recharge with the wrong amount leaves the monthly commitment `Unfulfilled`
  (for example 38,99 of 39,00, missing 0,01). The "Compromisso" chip stays pending
  and the cycle keeps "Aguardando saldo".
- Reconciliation shows "Compra de créditos não conciliada" or "Financeiro não
  localizado" because the debit, the purchase and the contract snapshot disagree.
- The financial balance and the call balance drift by cents with no explanation.
- Previously the only fix was manual SQL with backup and dry run. The route is designed
  to do the correction in one step, record who made it and refuse inconsistent states.

## What it does not do

- Does **not** create a purchase, bonus, receipt, refund or second service. For a
  new top-up use `CallCreditPurchase` / `CallCreditPurchase/Extra`.
- Does **not** change the monthly commitment value. Use
  `POST /Telephony/Billing/Commitment/Confirm` for that.
- Does **not** change the purchase date, expiry, contract periods or which
  competence a recharge pays.
- Refuses when the call balance cannot absorb a reduction, meaning the credit was
  already consumed. Escalate in that case; do not compensate with another entry.
- Refuses amounts with more than two decimals and equal old/new amounts.

## How to use it

1. Read the evidence first. Use `GET /Sales/Contract/Reconciliation` and
   `GET /Telephony/Billing/Commitment/Assessment` for the customer, and the
   recharge history, to identify the **purchase id** and its current amount. The
   purchase id is the GUID in the financial document `SERVICO:{id}`.
2. Confirm with the manager which purchase and which correct amount. A difference
   in favour of the customer, or several purchases, needs an explicit decision.
3. **Preview** (no `confirm`, writes nothing):

   ```http
   POST /Sales/Contract/CallCreditAmountCorrection
   {
     "operationId": "<new GUID, reuse on retry>",
     "contextId": "<customer GUID>",
     "purchaseId": "<purchase GUID>",
     "expectedAmount": 38.99,
     "newAmount": 39.00,
     "reason": "Recarga lançada com 38,99; o compromisso mensal é 39,00 (pedido do gestor)"
   }
   ```

   The response lists `amountBefore/After`, `difference`, `financialRecordCode`,
   financial and call balances before/after, and `changed` (rows per record kind).
   Show this to the administrator.
4. **Apply** the same body with `?confirm=true`. Retrying with the same
   `operationId` and body returns the first result and does not apply twice. The
   same `operationId` with a different body is refused.
5. Verify independently: reconciliation of the cycle (`Matched`), commitment
   assessment (`Fulfilled` when it now covers the commitment), financial and call
   balances, and the customer's services screen.

## Responses

- `200`: preview or applied result.
- `400`: invalid body (amounts, reason of 10..500 characters, missing ids).
- `403`: not an administrator. Report it; do not retry with another credential.
- `409`: state disagrees (debit not found or not unique, purchase/renewal/activation
  with another amount, balance changed concurrently, credit already consumed).
  Read the state again; do not retry blindly.

## Origin

Created after a customer case (Dec/2026). A R$ 38,99 recharge on a R$ 39,00
monthly tariffed commitment, and older purchases at R$ 39,01, had to be fixed by
direct database edits in seven places.
