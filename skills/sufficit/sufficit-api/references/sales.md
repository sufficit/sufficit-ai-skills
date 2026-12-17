# Sales representatives

For service-history restoration, reconciliation, pauses or inconsistent ledger
dates, read [service reconciliation](service-reconciliation.md) before writing.

For ordinary work performed once, read [one-off validity and billing](one-off-services.md)
before setting dates, recurrence or charge grouping. Validity exists with equal
start/end instants; standalone billing is a separate choice from non-recurrence.

For “lançar saldo”, tariffed credit purchases, monthly commitments and their service
history, read [the telephony credit workflow](telephony-credit.md). A credit purchase,
a commitment and an automatic purchase schedule are distinct operations.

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

## Customer preferred due day

For "dia preferencial" or a customer-wide payment-day change, follow [the customer due-day flow](customer-due-day.md) before editing contract dates. It identifies the dedicated customer preference writer, concurrency expectation, independent verification and the separate contract alignment guard.

## Cortesia e correção de lançamentos

Confira as rotas no OpenAPI publicado. Antes de escrever, confirme que o
contrato e os lançamentos pertencem ao cliente. Leia as competências,
a conciliação, o extrato e o saldo. No pré-pago, a emissão ocorre no início
da cobertura. Se estiver próxima, avise o gestor sobre a data e o valor.
Se ocorrer durante a análise, releia o débito.

As três rotas exigem usuário identificado com papel `manager` ou
`administrator`. Credenciais de permissão interna são recusadas. Envie
`contextId`, `operationId` único e `reason` obrigatório de até 500 caracteres.
Nas rotas de serviço, inclua também `contractId`. Em caso de resposta
incerta, confira o resultado antes de repetir com o mesmo autor, corpo e
`operationId`.

### Cortesia ou bônus comercial por competência

Use `POST /Sales/Contract/Period/Waive` para manter a cobertura sem cobrar,
inclusive em pedidos como “cobrar só a partir do vencimento X”. Escolha
**uma** forma de seleção para o mesmo contrato.

- Use `periodIds` para indicar as competências exatas.
- Use `untilUtc` para isentar da competência atual até o início do primeiro
  ciclo pago. Essa data é exclusiva, à meia-noite UTC, e deve coincidir com
  uma fronteira do calendário sem lacunas.

A rota grava um ajuste `ManualCredit` por competência, soma o valor ao
`creditedAmount`, zera `billableAmount` e os dias faturáveis e registra
`{"billing_waived":true}` em `summary`. O cliente pode ver a competência
com custo zero no histórico do serviço. O motivo interno fica no recibo
de auditoria. Preserve preço, dia de vencimento, vigência e recorrência.
Não substitua a isenção por bônus avulso, `TrialPlan` ou preço mensal zero.

### Anulação de lançamento indevido

**Só use `Void` com pedido explícito do usuário para anular o lançamento
identificado.** Investigar uma divergência ou conceder cortesia não autoriza
chamar `Void`. Nunca anule duas vezes o mesmo fato.

| Origem do erro | Rota e efeito |
| --- | --- |
| Ajuste financeiro manual avulso, ativo e sem documento | `POST /Finance/Entries/{id}/Void` recebe o UUID do lançamento. Retira o ajuste do extrato e recompõe o saldo. |
| Competência de serviço | `POST /Sales/Contract/Period/{id}/Void` recebe o UUID da competência. Marca `billing_void`, oculta a competência da listagem e anula o débito vinculado na mesma transação. |

Tanto `Void` de competência como `Waive` exigem serviço `Native` ativo e
competência `Open` ou `Projected` ainda vigente ou futura, com valor a
cobrar. Se houver cobrança vinculada incompatível, pagamento, transferência,
comissão, cota, consumo ou crédito de chamadas, pare e concilie na origem.
Não use a rota financeira para um débito de serviço. Após a anulação,
confirme a ausência da linha no extrato, a recomposição do saldo e, para
serviços, a ausência da competência em `GET /Sales/Contract/Periods`.

### Prazo, extrato e auditoria

As **72 horas corridas** incluem o instante exato do limite. Para um débito
ou ajuste, conte da criação original comprovada pelo UUIDv7 financeiro.
Para `Void` de competência sem débito, conte de `createdAtUtc` do período.
A data contábil, o início da cobertura e a descoberta do erro não reiniciam
a janela.

| Situação | Procedimento |
| --- | --- |
| Lançamento com até 72 horas | `Void` retira o lançamento elegível do extrato sem criar estorno visível. `Waive` faz o mesmo com o débito da competência e mantém a cobertura gratuita. |
| Sem débito emitido | `Waive` apenas isenta as competências elegíveis, sem movimentação financeira. |
| Após 72 horas | `Void` retorna HTTP 409. Para ajuste avulso ou período sem direito à isenção, encaminhe ao gestor para conciliação e estorno ou correção auditada na origem. Não altere datas nem tente contornar o prazo. |
| Isenção com débito de mais de 72 horas | Explique que o débito ficará no extrato com um estorno visível. Somente após confirmação explícita do gestor envie `confirmVisibleReversal: true` em `Waive`. Sem confirmação, a API recusa com HTTP 409. Confira o `reversalId` e o valor oposto no extrato. |

Mesmo sem estorno visível, há recibo interno com operação, autor, data e
hora, motivo, registros originais e, quando aplicável, valores e saldos
antes e depois. Só `administrator` consulta o recibo pelo `operationId`.

- Para ajuste avulso, use `GET /Finance/Entries/Corrections/{operationId}/Audit`.
- Para `Waive` ou `Void` de competência, use `GET /Sales/Contract/Period/Corrections/{operationId}/Audit`.

### Conferência e exemplo do WhatsApp pré-pago

Em 17/12/2026, o pedido era cobrar o tronco de entrada WhatsApp de R$ 30,00
só a partir de 25/01/2027. Com vencimento dia 25 e sem data de fim, a
isenção com `untilUtc` igual a `2027-01-25T00:00:00Z` abrange 02/12–25/12
e 25/12–25/01. Confira cada período após a operação.

1. Em `GET /Sales/Contract/Periods?contractId=<ID>`, verifique
   `billableAmount = 0` e `billing_waived` nas duas competências.
2. Em `GET /Sales/Contract/Reconciliation?contractId=<ID>&full=true`,
   confira as linhas correspondentes. Neste caso, ambas ficaram com
   `financial = Free` e `records = []`. Se houve estorno visível, confira
   os lançamentos no extrato em vez de exigir uma lista vazia.
3. Confira saldo, extrato e próxima cobrança. No exemplo, o saldo ficou em
   R$ 0,00. Em 25/12, R$ 30,00 do fixo e R$ 69,00 do tarifado somam R$ 99,00.
   Em 25/01, o WhatsApp pré-pago para fevereiro eleva o total a R$ 129,00.

O erro na pró-rata de R$ 22,26 foi percebido 15 dias depois. A cobrança
deixou de aparecer sem estorno visível. Para explicar o resultado, confira
`createdUtc`, `executedAtUtc` e `reversalId` no recibo. A data de início do
serviço não comprova que o débito tinha 15 dias.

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

For a new service, interpret “leave the value at0 initially” as free initial
coverage only until the customer's next preferred due date, followed by the
agreed normal price from that date onward. The free coverage ends the day before
the boundary. This is the default unless the manager explicitly specifies a
different arrangement; do not ask them to reconfirm this meaning. It does not
mean a permanently zero-priced service or a full free month from activation.

Read the saved preference and agreed recurring price. Ask only for a material
missing value, not for confirmation of the default. For example, activation on
9November with preferred day21 and monthly price30 means0 for9–20November and30
for cycles starting21November. For days29–31 absent in a month, use the last
valid day while preserving the original preferred day for later months.

Apply [Waive](#cortesia-e-correção-de-lançamentos) to the first service period
and keep the following periods at the agreed price.
Verify both periods and the next renewal. Do not create a separate financial
bonus, permanently set the recurring price to0, or post a future debit now. If
no deployed operation supports a period-scoped waiver, report that specific
limitation rather than inventing a route or broadening the discount.

## Monthly services: which system owns each service

First distinguish [contract validity from monthly period ends](recurring-contract-validity.md). For an indefinite native recurring agreement, `Contract.End` stays null; a finite period end or next due date must not become a contractual stop. An explicit fixed term is a separate agreement.

Customers are moving from the legacy service manager to native contracts. Before acting, read the customer's contracts (`GET /Sales/Contract/Search`): `source` tells which system owns each one.

- **Native** contracts with automation on renew by themselves: the recurring automation opens each monthly period and debits it to the customer's balance. Nobody renews them by hand; a negative balance is how a debtor shows up. Do not try the legacy renewal below on them.
- **Legacy** contracts (`source` LegacySales) are still renewed by hand, one service at a time, until migrated. A renewal value such as `NotConfigured` describes the native automation, not whether the legacy renewal is allowed.
- A customer may have both sources. Handle each requested service separately. Neither an expired date nor an Active status selects the renewal engine. Native contracts with automation off require investigation of their native setup; do not send them through the legacy writer.

A request to renew does not authorize migration, enabling automation, marking payment or renewing other services. If two inbound services match a request for all inbound services, handle those two and report each result; leave unrelated service types untouched.

## Migrating a legacy service to the new system

One contract at a time, never in bulk. Migration is irreversible, so only do it when the user asked to migrate that customer's service, and confirm the contract and service type before calling.

1. Read the contract: `GET /Sales/Contract?id=<contractId>`. It must be `source` LegacySales, status Active and `automationEnabled` false; keep its `updatedAtUtc`.
2. Choose the native service type: `GET /Sales/ServiceCatalog`, never a retired item. If the contract already has a `catalogItemId`, use that one. When the right type is unclear, ask.
3. Migrate: `POST /Sales/Contract/{contractId}/AdoptNative` with `{"operationId": "<new GUID>", "catalogItemId": "...", "expectedUpdatedAtUtc": "<updatedAtUtc>", "reason": "<why>"}`. Reuse the same `operationId` to retry after an ambiguous failure. `409` means the contract changed or is not eligible: read it again.
4. Turn automation on so the next periods open by themselves: read `GET /Sales/Contract/Automation?id=<contractId>`, then `POST /Sales/Contract/Automation` with `{"contractId": "...", "enabled": true, "expectedEnabled": false}`.
5. Confirm by reading the contract again (`source` Native, automation on).

The current period stays as already charged; the new system charges the following ones. Managers holding `serviceupdate` for the customer may migrate; the same action is the "Migrar para o sistema novo" panel on the service page (`/pages/sales/services/item`).

## The manager's monthly routine (new system)

- Collections to follow up: `GET /Sales/ServiceCollections` (reference month, optional customer or responsible). Read-only.
- Record that the customer was contacted about a month: `POST /Sales/ServiceCollections/PeriodContact`; earlier contacts: `GET .../PeriodHistory` (a contact log, not a list of charges; empty is normal).
- Notices to send: `GET /Sales/ServiceCollections/Notices`, then `POST .../Notices/Sent` once the notice really went out, or `POST .../Notices/Cancel` with the reason. Genius never marks a notice as sent without confirmation that it was delivered.
- Payment links: per contract `GET|POST /Sales/ContractCheckout/Link`; consolidated `GET /Sales/BillingCheckout/Overview` and `POST /Sales/BillingCheckout/Link`.
- Prepaid plan changes: `POST /Sales/ServiceCollections/PlanPreview` (quote), then `PlanCommand`, then poll `PlanOperation`. Prepaid services only.
- Customer commercial status: `GET /Sales/Customers/{contextId}/Status`, change with `POST .../Status/Change` when the user confirms.
- Representative commission: released automatically after payment; `POST /Sales/Representatives/Release?customerId=` only anticipates it. It never charges or renews.

The same tasks exist in the Sufficit panel for users who prefer the screen: Gestão de serviços (`/pages/sales/services`), Cobranças dos serviços (`/pages/sales/services/collections`), Avisos de cobrança (`/pages/sales/services/collections/notices`) and Situação comercial do cliente (`/pages/sales/customer-status`).

## Renewing a legacy monthly service

Renewing creates the next monthly period and its charge, so only do it when the user explicitly asked to renew that customer and month.

These endpoints do not renew anything — do not use them for this:

- `ServiceCollections`, `PlanPreview`, `PlanCommand`: prepaid plan changes only. On a legacy service `PlanPreview` answers `409 plan_selection_conflict` because the service has no prepaid binding.
- `ServiceCollections/PeriodHistory` and `PeriodContact`: contact log.
- `Representatives/Release`: commission for periods already paid.
- `Customers/{contextId}/Status/Change`: commercial classification only.
The `Contract/RenewMonthly` and `RenewBilled` routes are a separate writer handoff for eligible legacy contracts. Their availability applies only to that route. `canRenew=false`, even with “A renovação deste serviço ainda não está habilitada no sistema novo”, does not establish that the legacy service is blocked. Use the legacy editor flow below when the contract is still LegacySales; do not try both handoff routes repeatedly or ask to migrate just to renew.

Renewal flow:

1. List the customer's services: `GET /Sales/Record/Search?contextId=<customer>&renewed=false`. Each row's `id` is the service id; check `description`, `value` and `end` against the request.
2. Read the authority: `GET /Sales/LegacyService/Session` returns `epoch`, `snapshotId` and `cutoverId`.
3. Open the service: `GET /Sales/LegacyService?id=<service id>` (the service id, never the customer id), passing in the call's `headers` argument `X-Sufficit-Sales-Epoch: <epoch>` and `X-Sufficit-Sales-Snapshot: <snapshotId>`. It returns `contractId`, `revision` and `service`. No `contractId` means the service is historical and cannot be renewed.
4. Renew: `POST /Sales/LegacyService` with the same headers and body `{"operationId": "<new GUID>", "cutoverId": "<cutoverId>", "action": "renew", "serviceId": "<service id>", "contractId": "<contractId>", "expectedRevision": <revision>}` (no `desired`). Keep the same `operationId` if you must retry after an ambiguous failure; the server replays the receipt.
5. Confirm with an independent read (step 1 or 3) that a new period exists, and report the services, values and new end date.

`409 "Commercial authority changed; reload before submitting."` means the request did not match the server's current authority; it is not proof of missing renewal capability or permission. Read Session again and supply BOTH headers in the tool's `headers` object (not in the JSON body or query), then reopen the service. On a changed cutover, reconstruct the command from that fresh editor state rather than patching an old command blindly. After an ambiguous write, inspect the state and preserve its operation ID/payload when replaying a receipt; never create a fresh renewal to compensate for an unknown outcome.

`"Service revision changed; reload before submitting."` requires reopening the service and checking whether the requested period already exists before writing again. If a fresh Session and correctly supplied headers still fail, stop and report the exact call and response; do not loop or waive the authority checks.

`fetch` accepts `headers`; on this API only `Idempotency-Key` and the `X-Sufficit-Sales-*` family are sent. Inspect the available tool schema before claiming that it cannot send them. If an older installed client lacks this argument, report that specific limitation and point the operator to the Renovar button on the Sufficit service page; do not claim that the customer needs migration or that renewal itself is disabled.

### "customer_not_active" in ServiceCollections

`ServiceCollections` flags a legacy service `customer_not_active` when the customer's commercial status is not `Active`, including when it was never classified. The representative portfolio counts a customer as active by service dates instead, so both answers can disagree for the same customer. This flag does not block renewal; to fix it, read the status and, when the user confirms the customer is active, change it with `POST /Sales/Customers/{contextId}/Status/Change`.

### Representative's whole portfolio

There is no single call. List the active customers (`Representative/Customers` with `onlyActive=true&includeRepresentative=false`, paged), split native and legacy contracts, then renew only the legacy services per customer. Before renewing, show the user the list of customers, services and values to be renewed and get confirmation; then report each result, including failures.
