# Correcting the amount of a delivered call-credit purchase

Use this workflow only when evidence shows that an identified purchase was
delivered with the wrong amount. A difference from the monthly commitment alone
is insufficient. Several eligible purchases can meet the minimum together.
For a new purchase, follow [telephony credit](telephony-credit.md).

## Availability and scope

`POST /Sales/Contract/CallCreditAmountCorrection` is an **administrator-only**
operation. The contract below describes the proposed API. Confirm the route,
body, preview behavior and authorization in the deployed OpenAPI using
`sufficit_api_search`. If the route or preview is unavailable, escalate with
the purchase evidence. Never compensate with SQL, a new purchase, bonus,
receipt, refund or second service.

The correction updates the original debit, purchase and call balance in one
transaction, along with any linked renewal, activation credit and contract
snapshots. An increase of R$ 0,01 reduces the financial balance by R$ 0,01
and increases the call balance by R$ 0,01. The audit records the actor,
reason and changes. Dates, contract periods and the commitment remain unchanged.

## Preview and apply

1. Verify the [customer context](customer-write-context.md) and the contract's
   owner. Read `GET /Sales/Contract/Reconciliation` for that `contractId` and
   the recharge history. Match the original purchase GUID in
   `SERVICO:{purchaseId}` to the debit and delivered credit. Record both
   balances. Inspect `GET /Telephony/Billing/Commitment/Assessment` for the
   customer's `contextId` and relevant cycle if applicable.
2. Confirm the intended purchase and amount with the manager. Stop if the records
   disagree or more than one purchase could match. Use distinct positive amounts
   with at most two decimal places and a specific reason of 10 to 500 characters.
3. **Preview** without `confirm`. The following example assumes the original
   order explicitly requested R$ 39,00 and only R$ 38,99 was recorded.

   ```http
   POST /Sales/Contract/CallCreditAmountCorrection
   Content-Type: application/json

   {
     "operationId": "<new GUID, reuse on retry>",
     "contextId": "<customer GUID>",
     "purchaseId": "<purchase GUID>",
     "expectedAmount": 38.99,
     "newAmount": 39.00,
     "reason": "Pedido original de R$ 39,00 registrado como R$ 38,99"
   }
   ```

4. Check that the result is a preview. Show the administrator the before and
   after amounts, difference, financial record code, balances and affected
   records. Stop on any unexpected change. A preview alone does not authorize
   application.
5. **Apply** only with explicit authorization for that preview. Send the same
   body with `?confirm=true`. Preserve the original `operationId` and body on
   retry. After an uncertain result, reconcile that operation before retrying.
6. Independently verify the purchase, debit, call balance, financial balance,
   audit and linked records. Recheck the cycle assessment when applicable.
   Report the actual outcome, including any remaining shortfall.

## Refusals

- `400` indicates invalid identifiers, amounts or reason. Check the contract.
- `403` indicates insufficient authority. Report it and stop.
- `409` can indicate a missing or duplicate debit, mismatched amounts, concurrent
  change, reused operation ID with different data or insufficient remaining
  call credit for a reduction. Re-read the state and escalate unresolved
  differences. Do not manufacture a balancing entry.
