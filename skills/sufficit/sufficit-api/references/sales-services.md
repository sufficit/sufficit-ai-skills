# Serviços, vencimentos e primeira cobrança

[Índice de vendas](sales.md) · [Sufficit API](../SKILL.md)

## Services of a customer: grouping and financial evidence (server rules)

The services screen only displays what these routes answer (owner 21/11/2026); use them instead of reproducing rules:

- `GET /Sales/Contract/HistoryOwners?contextId=` → `{ contractId: ownerId }` for every contract presented inside another
  service's history (for example one-off tariffed credit purchases of the same caller id). Contracts absent from the answer
  are the customer's services. Without `contextId`: every customer. Repeated monthly services were merged into one
  contract on 21/11, and a product replaced by another is a canceled contract with `service.replaced-by.v1` (a renewal,
  not a loss).
- `GET /Sales/Contract/FinancialNotices?contextId=` → per service: `notice` (label, detail, danger: "Financeiro não
  localizado", "Financeiro incoerente", "Aguardando saldo"), `rechargeNotice` (tariffed credit purchases) and
  `extraCreditLine`. A debit carried by a payer's statement (same `SERVICO:<id>` document) counts as found. Evidence
  only: never a payment status or a debt statement.
- `GET /Sales/Contract/Reconciliation?contractId=&full=false|true&page=` → the service's history rows already evaluated:
  `coverage` (Projected/Open/Closed), `financial` (Matched, Missing, Divergent, InactiveOnly, Future, Free,
  Unavailable, AwaitingFunding; `Gap` for an interval without coverage), linked `records` with the balance before/after,
  recharge period for tariffed services. `full=false`: the 5 rows around today; `true`: pages of 20, newest first.
- `GET /Sales/Contract/ValidityStarts?contextId=` (or `contractId=`) → `{ contractId: start }`: the date each service
  has been valid since, counting its audited/inherited history (may predate the contract's own start; `null` when
  unknown). Without filters: every service.
- `GET /Sales/Contract/ServiceLabels?contextId=` (required) → `{ id: label }` where `id` is a contract, period or audited
  purchase id: names the `SERVICO:<id>` debits of the customer's statement with the current service label.

## Customer preferred due day

For "dia preferencial" or a customer-wide payment-day change, follow [the customer due-day flow](customer-due-day.md) before editing contract dates. It identifies the dedicated customer preference writer, concurrency expectation, independent verification and the separate contract alignment guard.

## Recarga do tronco tarifado mensal

Use sempre o contrato mensal existente, mesmo que esteja `Expired`. Antes
da compra, consulte `GET /Sales/Contract/Search?contextId=<GUID>` sem filtro
de ativos. Confira o ID, a vigência, as competências, a conciliação e os
dois saldos. Se houver também um avulso ativo, interrompa a compra e
concilie os vínculos. Não crie outro serviço.

Se o mensal venceu, siga a [revisão da vigência](telephony-credit.md#antes-de-recarregar-um-mensal-vencido).
Só prossiga depois de verificar que o mesmo contrato está ativo, que a
renovação não gerou a compra pedida e que `GET /Sales/QuickRecharge` devolve
`available=true` e o mesmo `contractId`. Use [uma única operação de recarga](telephony-credit.md#extra-recharge-on-a-monthly-tariffed-trunk).
A validade do crédito de chamadas é independente do fim do contrato.

## Initial zero-price period requested by a manager

For a new service, interpret “leave the value at 0 initially” as free initial
coverage only until the customer's next preferred due date, followed by the
agreed normal price from that date onward. The free coverage ends the day before
the boundary. This is the default unless the manager explicitly specifies a
different arrangement; do not ask them to reconfirm this meaning. It does not
mean a permanently zero-priced service or a full free month from activation.

Read the saved preference and agreed recurring price. Ask only for a material
missing value, not for confirmation of the default. For example, activation on
9 November with preferred day 21 and a monthly price of R$ 30,00 means free
coverage from 9 to 20 November and R$ 30,00 from 21 November. For preferred
days 29–31 absent in a month, use the last
valid day while preserving the original preferred day for later months.

Apply [Waive](sales-corrections.md) to the first service period
and keep the following periods at the agreed price.
Verify both periods and the next renewal. Do not create a separate financial
bonus, permanently set the recurring price to 0, or post a future debit now. If
no deployed operation supports a period-scoped waiver, report that specific
limitation rather than inventing a route or broadening the discount.
