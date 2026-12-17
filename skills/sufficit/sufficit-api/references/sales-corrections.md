# Cortesia e correção de lançamentos

[Índice de vendas](sales.md) · [Sufficit API](../SKILL.md)

- [Cortesia por competência com Waive](#cortesia-ou-bônus-comercial-por-competência)
- [Anulação com Void](#anulação-de-lançamento-indevido)
- [Prazo e extrato](#prazo-e-extrato)
- [Após 72 horas](#após-72-horas)
- [Auditoria interna](#auditoria-interna)
- [Conferência do WhatsApp pré-pago](#conferência-e-exemplo-do-whatsapp-pré-pago)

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

## Cortesia ou bônus comercial por competência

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

## Anulação de lançamento indevido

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

## Prazo e extrato

As **72 horas corridas** incluem o instante exato do limite. Para um débito
ou ajuste, conte da criação original comprovada pelo UUIDv7 financeiro.
Para `Void` de competência sem débito, conte de `createdAtUtc` do período.
A data contábil, o início da cobertura e a descoberta do erro não reiniciam
a janela.

| Situação | Procedimento |
| --- | --- |
| Lançamento com até 72 horas | `Void` retira o lançamento elegível do extrato sem criar estorno visível. `Waive` faz o mesmo com o débito da competência e mantém a cobertura gratuita. |
| Sem débito emitido | `Waive` apenas isenta as competências elegíveis, sem movimentação financeira. |

## Após 72 horas

`Void` retorna HTTP 409. Não altere datas nem tente contornar o prazo.

- Para ajuste avulso ou período sem direito à isenção, encaminhe ao gestor
  para conciliação e estorno ou correção auditada na origem.
- Para isentar uma competência com débito de mais de 72 horas, explique
  que o débito ficará no extrato com um estorno visível. Somente após
  confirmação explícita do gestor envie `confirmVisibleReversal: true` em
  `Waive`. Sem confirmação, a API recusa com HTTP 409. Confira o
  `reversalId` e o valor oposto no extrato.

## Auditoria interna

Mesmo sem estorno visível, há recibo interno com operação, autor, data e
hora, motivo, registros originais e, quando aplicável, valores e saldos
antes e depois. Só `administrator` consulta o recibo pelo `operationId`.

- Para ajuste avulso, use `GET /Finance/Entries/Corrections/{operationId}/Audit`.
- Para `Waive` ou `Void` de competência, use `GET /Sales/Contract/Period/Corrections/{operationId}/Audit`.

## Conferência e exemplo do WhatsApp pré-pago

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
