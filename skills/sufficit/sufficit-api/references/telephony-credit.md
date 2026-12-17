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
| “Lançar saldo” on a monthly tariffed trunk | Recharge the requested amount on the same contract. Preserve the schedule, periods and commitment. |
| “Firmar comprometimento de R$ X por mês” | Agreement only: amount, cycle and anniversary. No purchase, debit, call credit or automatic renewal is implied. |
| “Comprar R$ X automaticamente todo mês” | Explicit recurring purchase with agreed amount and calendar; retain past purchases and receipts. |
| Correct a previous purchase | Audited correction of the identified original operation; no compensating duplicate service. |

A credit's validity is separate from its purchase frequency. The current ordinary
one-off purchase flow grants six months of validity; that does not establish a
six-month purchase cycle or authorize monthly purchases. A tariff such as BRL/min
prices consumption; it is not the purchase amount or monthly commitment.

## Classify the tariffed trunk before buying (mandatory)

Use `GET /Sales/Contract/Search?contextId=<GUID>` for the verified customer.
Omit status, active and automation filters to include expired contracts. Check
status, effective dates, funding model and recurrence of each `TRONCO TARIFADO`.
Confirm the recurrence from the contract, including `billing.recurrence.v1`
when present. Six months of credit validity alone cannot establish the model.

| Model | Evidence | Purchase flow |
|---|---|---|
| Monthly (mensal) | Active native prepaid contract, recurring monthly schedule and due day | [Extra recharge on the same contract](#extra-recharge-on-a-monthly-tariffed-trunk) |
| Monthly expired | `Expired` or past the agreed end, even with automation enabled | [Review the same monthly contract before buying](#antes-de-recarregar-um-mensal-vencido). |
| Native on demand (avulso) | Active native prepaid contract with recurrence off and no monthly trunk | Use the supported quick recharge on the same contract if eligible. |
| Legacy one-off (avulso) | Confirmed non-recurring `LegacySales` service and no monthly trunk | Only for a verified one-off purchase. Never use this flow to replace a monthly contract. |

**Nunca use `POST /Sales/CallCreditPurchase` em tronco tarifado mensal.**
O fluxo de compra avulsa já criou um serviço separado e pode encerrar o
mensal em versões antigas. Mesmo quando a API anuncia proteção para o
mensal nativo, recarregue apenas o [contrato existente](#extra-recharge-on-a-monthly-tariffed-trunk).
Se o modelo for incerto, houver mais de um tronco ativo ou a API recusar a
recarga, pare e avise o gestor.

Depois da compra, releia os contratos. **Se aparecer um segundo tronco ou
o mensal for encerrado, pare e avise o gestor imediatamente.** Informe os
IDs dos contratos e da operação. Preserve o histórico. Não exclua serviços
nem repita a compra. Nunca lance bônus ou recebimento para compensar.

## Antes de recarregar um mensal vencido

1. Guarde o ID do mensal, mesmo com status `Expired`. Leia
   `GET /Sales/Contract?id=<ID>`, `GET /Sales/Contract/Periods?contractId=<ID>`
   e `GET /Sales/Contract/Reconciliation?contractId=<ID>&full=true`.
   Confira extrato, compras, débitos, entregas pendentes e saldo de chamadas.
   Se já existir a compra ou houver outro tronco ativo, concilie antes de agir.
2. Confira a [vigência acordada](recurring-contract-validity.md). Um fim
   indevido em mensal `Native` por prazo indeterminado exige correção autorizada
   no mesmo ID. Use `POST /Sales/Contract` com o contrato completo recém-lido,
   a revisão atual, `end=null` e status `Active`. Preserve início, preço,
   vencimento, parâmetros e recorrência. Se houver prazo determinado, pausa,
   cancelamento, origem legada ou dúvida, peça revisão ao gestor. A recarga
   sozinha não autoriza reativar o serviço.
3. Releia contrato, períodos, conciliação e saldos. A reativação pode gerar
   uma renovação. Se ela já cobrir o pedido, não compre de novo. Exija um
   único mensal ativo e vigente. Em `GET /Sales/QuickRecharge?customerId=<GUID>`,
   confirme `available=true`, o mesmo `contractId`, pagador e saldo suficiente.
   Em caso de divergência ou HTTP 409, pare e informe o motivo ao gestor.
4. Para uma [recarga adicional](#extra-recharge-on-a-monthly-tariffed-trunk)
   aprovada, mantenha um único `operationId`. Se for exclusiva com saldo
   próprio, informe o ID conferido em `ownBalanceContractId` e exija
   `payerId` vazio. Nunca use a criação de serviço como alternativa.

## Conferência de cobranças e correções

Avise o gestor do valor e da data se uma competência `Projected` estiver
perto da emissão. Em pré-pago, confira o início da cobertura antes de comprar.
Uma recarga extra mantém o calendário da mensalidade e estende a validade
do crédito. Releia o contrato, a conciliação, o identificador da compra e os
dois saldos. Uma entrega pendente ou suspensa não autoriza nova recarga.
Se a compra já foi vinculada à competência, confirme o lançamento uma única
vez nessa linha do histórico. O retorno vazio de HistoryOwners é compatível
com um único contrato.

Para corrigir o valor de uma recarga já entregue, siga a
[correção específica da compra](call-credit-amount-correction.md).
Não aplique `Waive` ou `Void` à recarga. Para outros serviços e ajustes
financeiros independentes, consulte [cortesia e anulação](sales.md#cortesia-e-correção-de-lançamentos).

## Make one credit purchase

1. Resolve the customer by GUID and read existing services/purchases and the
   financial and call balances separately. Classify the tariffed trunk as above.
   Match the requested resource: ordinary outbound and toll-free/0800 credit
   must not be silently substituted. A billed 0800 number or a confirmed
   commitment is not evidence of a delivered top-up.
2. Discover the operation for that model in the deployed OpenAPI. Check its
   authority, request body and amount limits. The legacy one-off writer
   coordinates funding and service creation. Do not write to the balance, a
   generic credits wallet or another service separately. Stop if the selected
   operation cannot handle the requested resource.
3. Determine the amount from the request. Use the requested instant or the current
   instant for a purchase requested now, keeping UTC on the wire. Do not backdate
   to an old service's end or infer the amount from a commitment, tariff, balance
   or last purchase. Resolve only materially missing customer/amount/resource data.
4. Keep one `operationId` and the same payload for this purchase. Obtain any
   required `cutoverId` and authority headers through the
   [commercial session flow](sales.md#renewing-a-legacy-monthly-service).
   Use only fields and headers required by the selected operation. On an
   authority or revision conflict, read fresh state and reconcile before another
   write. Never change operation identity to escape a conflict.
5. There is no "trust recharge" (owner, 13/11/2026). A customer who must keep making
   calls, or receiving 0800 calls, without credit gets a negative call limit, set by a
   manager ("Limite de créditos"). Never issue a recharge without funds to cover that need.
   Follow the live writer's payer/funding policy. Do not set `allowWithoutBalance`
   merely because the caller is a manager; purchasing without balance requires
   an explicit authorized exception. Do not invent a payment or financial bonus.
   The legacy writer needs a previous tariffed service. If it reports that the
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
   the same value, buying whole recharges of that value. On a monthly trunk,
   use the remaining amount for an [extra recharge on the same contract](#extra-recharge-on-a-monthly-tariffed-trunk)
   within the operation's limits.
3. On a one-off trunk, if the recharge values differ, or the leftover is not a
   whole multiple of that value, do not choose an amount. Warn the manager with
   the balance, the past values and the services already renewed.

## Extra recharge on a monthly tariffed trunk

**O compromisso mensal é o mínimo do ciclo.** Some as recargas elegíveis
desse ciclo. Tudo o que exceder o mínimo é recarga extra, sem marcação,
especificação especial ou compra à parte. Com compromisso de R$ 60,00 e
uma única recarga de R$ 65,00 no ciclo, R$ 5,00 são extras. Para esse
pedido, use uma compra de R$ 65,00 via `QuickRecharge` se elegível.
Não separe o excedente nem aumente a mensalidade.

O cliente pode recarregar várias vezes no mês, inclusive depois de atingir o
mínimo, sempre no mesmo tronco e no mesmo histórico. Por exemplo, R$ 15,00
e R$ 24,00 no mesmo ciclo cumprem um compromisso de R$ 39,00. Confira o
ciclo em `GET /Telephony/Billing/Commitment/Assessment`. Uma diferença a
cumprir não autoriza comprar ou mudar o valor solicitado.

Choose one supported operation **before** submitting. Confirm its availability,
permissions, limits and contract in the deployed OpenAPI.

- **Quick recharge.** For a manager requesting a variable amount, check
  `GET /Sales/QuickRecharge?customerId=<GUID>`. Require `available` and match
  `contractId` to the customer's single eligible native prepaid trunk. Check the
  payer, funding and `maxAmount`. Obtain individual approval for the customer,
  trunk, payer and total before each purchase. The suggested amount is optional.
  `POST /Sales/QuickRecharge` takes `customerId`, `amount` (positive, up to two
  decimal places) and `operationId`. The server resolves the commercial authority.
  With a negative call balance, it may allocate part of the recharge to earlier
  cycles. Reconcile the sum of the parts against the requested amount.
- **Contract-specific extra.** The commercial excess never requires this
  endpoint. `POST /Sales/CallCreditPurchase/Extra` requires
  an eligible automated recurring contract. The implementation checks equality
  with the monthly value. Use only for an amount the deployed operation accepts,
  with the current contract revision, catalog, cutover and commercial epoch
  header. Never round or increase a request to satisfy this check.

If funding is insufficient, the operation is unavailable or the server rejects
the request, stop and tell the manager the reason, requested amount, monthly
value and balances. Do not switch writers after a refusal or uncertain response,
split a request to bypass a limit, or substitute a one-off purchase.

Verify the original contract and its `billing.extra-call-credits.v1` entries,
the actual debit and funding, delivered credits and resulting call balance.
Posting follows the Brasília civil day. If delivery is pending, check the same
operation after it becomes due. Report a mismatch or unresolved delivery
without issuing a second purchase.

## Preserve service history

Keep original purchase IDs, values, timestamps, delivered credits and financial
receipts. Credit exhaustion or expiry does not authorize rewriting a past purchase.
Do not alter old periods to represent a new purchase, split one purchase into
monthly services, migrate the customer or enable automation as a side effect.

A requested correction uses the supported audited writer and concurrency controls
for the identified operation. To fix the **amount** of a delivered purchase,
follow [call-credit amount correction](call-credit-amount-correction.md) and
check availability before taking any action. Verify commercial history, its
financial effect and call credit afterward. Do not delete history, write SQL
or create unrelated bonus, receipt or service entries to make balances agree.
