# IXC financial

[IXC API](../SKILL.md) · [Request mechanics](requests.md) · [Safety rules](../SKILL.md#safety-rules)

| Reference | What to look up |
| --- | --- |
| [Receivables and settlements](financial-receivables.md) | `fn_areceber`, title changes, receipts and cancellation reasons |
| [Accounts and payables](financial-accounts.md) | Billing wallets, payment terms, payables, accounting and fiscal classification |
| [Financial actions](financial-actions.md) | Boleto, PIX, settlements, reversals, renegotiation, payables and fiscal reports |
| [Billing workflows](financial-recipes.md) | Find invoices, check payments, send a copy, change a due date or renegotiate |

## Before using this module

Receivables (contas a receber, the ISP customer's invoices/boletos/PIX), receipts and cancellations, renegotiation,
payables (contas a pagar), accounting entries, chart of accounts, billing wallets, payment terms, holidays and fiscal
classification. Use this module for anything about a customer's invoices, second copies of boletos, PIX copy-paste
codes, payments and debts. Shared request shapes (auth, `ixcsoft: listar`, `grid_param`, errors as HTTP 200) are in
[request mechanics](requests.md); customers and contracts are in [customers](customers.md).

**Books warning.** Every write in this module changes the ISP's accounting: receiving (baixa), cancelling,
estornar (reversal), editing value/due date, renegotiating and deleting titles alter the customer's receivables,
cash accounts and reports, and may trigger bank remittances (remessa), customer notifications, contract
unblocking/blocking rules and churn/default statistics. Read-only calls are `fn_areceber` listing, `get_pix`,
`get_boleto` with `tipo_boleto` `arquivo`/`dados` (and `atualiza_boleto: "N"` to avoid recalculating). Confirm
every write with the user, state the exact title id(s), value and date, and never delete without an explicit
request.

Date format: the Postman examples send `DD/MM/YYYY` on inserts/actions; listings return `YYYY-MM-DD`. Some
installations only filter dates in `YYYY-MM-DD` (official comment: "if the default date format does not filter,
use the American format, e.g. 2024-11-30"). Money in action bodies is sometimes Brazilian `0,20` (the UI format);
follow the example of each endpoint.
