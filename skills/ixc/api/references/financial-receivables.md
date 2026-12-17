# IXC receivables and settlements

[Module index and precautions](financial.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Confirm the title IDs, values and dates before changing the books.

## `fn_areceber` — receivable titles / invoices (Contas a receber)
Operations: list / insert / update / delete. The central table: one row per invoice/boleto/PIX charge of a
customer. Prefer `fn_areceber_altera` for edits (smaller body) and the action endpoints for receiving/cancelling;
plain `PUT /fn_areceber/<id>` needs the full record.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | title id ("id do boleto/fatura") | used by `get_boleto`, `get_pix`, all actions |
| `id_cliente` | customer | → `cliente.id`; REQ |
| `id_contrato` | contract that generated the title | → `cliente_contrato.id`; RO. `id_contrato_avulso` = one-off contract; `id_contrato_principal` |
| `filial_id` | branch | → `filial`; REQ |
| `id_conta` | revenue account (analytical chart) | → `planejamento_analitico.id`; REQ |
| `id_conta_class_finan_a` / `id_conta_class_finan` | financial class | → `planejamento_analitico_finan` |
| `id_carteira_cobranca` | billing wallet (bank/gateway config) | → `fn_carteira_cobranca.id` |
| `status` | title status | `A`=A receber (open), `R`=Recebido (paid), `P`=Parcial (partially paid), `C`=Cancelado |
| `liberado` | visible/released | default `S`. `N` hides the title (official note: must be `S` or the invoice stays hidden). Always filter `liberado = S` for customer-facing lists |
| `documento` | document number | free text |
| `data_emissao` / `data_vencimento` | issue / due date | REQ |
| `data_inicial` / `data_final` | service period covered by the invoice (inferred: billing period start/end) | RO in UI |
| `valor` | original amount | REQ |
| `valor_aberto` | amount still open | RO; use this, not `valor`, for "how much is owed" |
| `valor_recebido`, `pagamento_valor`, `pagamento_data` | received amount, last payment amount/date | RO |
| `valor_juros`, `valor_multas` | interest / fine charged | RO |
| `valor_cancelado`, `data_cancelamento`, `id_mot_cancelamento` | cancellation data | RO; → `fn_areceber_mot_cancelamento` |
| `previsao` | accounting regime | `N`=Competência (Previsão NÃO), `S`=Caixa (Previsão SIM), `M`=Manual; REQ |
| `tipo_recebimento` | payment method | `Boleto`, `Cheque`, `Cartão` (sent as `CartÃ£o` in some encodings), `Dinheiro`, `Depósito`, `Gateway`, `Débito` (débito em conta), `Fatura`, `ArrecadacaoRecebimento`, `Transferencia`, `Pix`; REQ |
| `nn_boleto` | nosso número of the boleto (official flow comment calls it "the boleto barcode") | RO |
| `linha_digitavel` | boleto typeable line (linha digitável) | RO, up to 200 chars; empty for non-boleto titles |
| `gateway_link` | payment-page link of the gateway (Efí, Juno, etc.) | RO; send this link to the end customer when present |
| `boleto` | boleto number | RO |
| `pix_txid` | PIX transaction id (official comment: "the PIX code of the boleto") | RO; the copy-paste string comes from `get_pix` |
| `tipo_cobranca_pix` | PIX charge type | `COM_VENCIMENTO`=Com vencimento, `IMEDIATA`=Imediata |
| `pix_txid_recorrente`, `pix_status_recorrente` | PIX Automático (recurring) | status `CRIADA`, `ATIVA`, `CONCLUIDA`, `EXPIRADA`, `REJEITADA`, `CANCELADA` |
| `recebido_via_pix` / `recebido_por_recorrencia` | paid by PIX / by card recurrence | `S`/`N` |
| `forma_recebimento` | how it was settled | `M`=manual, `R`=automatic (bank return/gateway) |
| `aguardando_confirmacao_pagamento` | awaiting payment confirmation | `S`/`N` |
| `conta_recebimento` | cash/bank account that received | → `contas` |
| `libera_periodo` | releases the period (unblock while open) (inferred) | `S`/`N` |
| `titulo_protestado`, `titulo_renegociado`, `titulo_importado`, `estornado`, `impresso`, `arquivo_remessa_baixado`, `parcelado_cartao` | flags | `S`/`N` |
| `id_renegociacao`, `id_renegociacao_novo`, `tipo_renegociacao` | renegotiation links (original → new) | |
| `tipo_cobranca` | delivery type | `P`=Padrão, `I`=Impresso, `E`=E-mail |
| `em_cobranca`, `etapa_envio_regua`, `status_cobranca_regua` | collection-rule (régua) state | etapa: `LP` Lembrete de pagamento, `CV` No vencimento, `AC` Aviso de cobrança, `IP` Informativo de pendência, `AP` Agendar pagamento, `CAP` Cobrança automática e presencial, `NC` Negativar clientes, `RCA` Recebimento, `CCA` Cancelamento, `RCB` Renegociação, `RN` Remover negativações; status `A` Aberta / `F` Finalizada |
| `status_billing_hub` | billing hub communication | `NC` Não comunicado, `EC` Em comunicação, `CS` Comunicado com sucesso, `CE` Comunicado com erro |
| `id_remessa`, `id_remessa_alteracao`, `motivo_alteracao` | bank remittance and change reason (CNAB code) | see `fn_areceber_altera` |
| `id_nf_gerada`, `id_nf_opcional2..4`, `id_nota_gerada*` | invoices (notas fiscais) generated | → `vd_saida` |
| `desconto_condicional_valor`, `validade_desconto_condicional` | conditional discount and its deadline | |
| `nparcela`, `numero_parcela_recorrente`, `parcela_proporcional` | installment info | |

Relations: `id_cliente` → `cliente`; `id_contrato` → `cliente_contrato`; `id_carteira_cobranca` →
`fn_carteira_cobranca`; `id_conta` → `planejamento_analitico`; `id_mot_cancelamento` → `fn_areceber_mot_cancelamento`;
`conta_recebimento` → `contas`; `id_saida` → `vd_saida`.

Insert REQ (Postman): `id_cliente`, `id_conta`, `filial_id`, `data_emissao`, `data_vencimento`, `valor`, `previsao`,
`tipo_recebimento`, `id_carteira_cobranca`, `liberado: "S"`. Inserting a title **creates a debt for the end customer**
and may register a boleto/PIX at the bank/gateway and notify the customer; only on explicit request.

Listing used in production (Sufficit): last 20 titles of a customer, newest first.
```json
{ "qtype": "fn_areceber.id_cliente", "query": "<id_cliente>", "oper": "=", "page": "1", "rp": "20",
  "sortname": "fn_areceber.id", "sortorder": "desc" }
```
Fields read: `id`, `nn_boleto`, `status`, `data_emissao`, `data_vencimento`, `data_inicial`, `data_final`, `valor`,
`linha_digitavel`, `gateway_link`, plus the response `total` (count of all titles for the filter).

Open titles only (official flow): `grid_param` with `fn_areceber.liberado = S` and status not received/cancelled.
The official example uses `{"TB":"fn_areceber.status","OP":"!=","P":"R","P2":"C"}` and a due-date range with
`"OP":"BE"` (between) and `P`/`P2`. The `P2` on `!=` is undocumented. Use two `!=` conditions
(`status != R` and `status != C`), checked on a production IXC on 2026-11-14. **Do not use `IN` on
`fn_areceber.status`**: that IXC answered `IN A,P` with HTTP 200 and a non-JSON "Ocorreu um erro ao processar".
```json
{ "qtype": "fn_areceber.id_cliente", "query": "<id_cliente>", "oper": "=", "page": "1", "rp": "50",
  "sortname": "fn_areceber.data_vencimento", "sortorder": "asc",
  "grid_param": "[{\"TB\":\"fn_areceber.liberado\",\"OP\":\"=\",\"P\":\"S\"},{\"TB\":\"fn_areceber.status\",\"OP\":\"!=\",\"P\":\"R\"},{\"TB\":\"fn_areceber.status\",\"OP\":\"!=\",\"P\":\"C\"}]" }
```
Overdue = `status` A/P and `data_vencimento` < today.

## `fn_areceber_altera` — edit a receivable (Alterar a receber)
Operations: list (`qtype` uses `fn_areceber.*`) / update `PUT /fn_areceber_altera/<id>` / delete. The UI "Alterar"
button; accepts only the editable subset. **Write** (changes due date, wallet, method; may generate a bank
remittance change).

| Field | Meaning | Values / notes |
|---|---|---|
| `documento`, `obs` | document, notes | |
| `data_emissao`, `data_vencimento` | dates | REQ |
| `id_carteira_cobranca` | wallet | REQ → `fn_carteira_cobranca` |
| `tipo_recebimento` | method | `Boleto`, `Cheque`, `Cartão`, `Dinheiro`, `Depósito`, `Gateway`, `Débito`, `Fatura`, `ArrecadacaoRecebimento`, `Pix` |
| `status` | `A` À receber, `R` Recebido, `P` Parcial, `C` Cancelado | do not change status here; use the actions |
| `aguardando_confirmacao_pagamento` | `S`/`N` | |
| `nn_boleto`, `pix_txid` | nosso número, PIX txid | |
| `libera_periodo` | `S`/`N`, REQ | |
| `liberado` | `S`/`N`; **must be `S`** or the invoice becomes hidden | |
| `titulo_protestado` | `S`/`N` | |
| `id_remessa_alteracao`, `motivo_alteracao` | remittance change and CNAB reason | e.g. `06` Alteração de Vencimento, `07` Concessão de desconto, `08` Cancelamento de desconto, `15` Dispensar cobrança de multa, `16` Alteração do valor de desconto, `17` Não conceder desconto (full list on `fn_areceber.motivo_alteracao`: also `03`,`04`,`05`,`09`–`14`,`18`–`24`,`30`,`31`,`33`–`35`,`40`–`46`,`49`) |

Send all fields (read the record first). Example body: `{"documento":"…","data_emissao":"19/06/2024",
"data_vencimento":"10/07/2024","id_carteira_cobranca":"1","obs":"…","tipo_recebimento":"Gateway","status":"A",
"aguardando_confirmacao_pagamento":"N","nn_boleto":"…","pix_txid":"","libera_periodo":"N","liberado":"S",
"titulo_protestado":"N","id_remessa_alteracao":"","motivo_alteracao":""}`. Delete here = deletes the title
(destructive).

## `fn_areceber_baixas` — receipts / payment settlements (Recebimentos)
Operations: list (`qtype` on `fn_movim_finan.*`, because each receipt is a financial movement) and delete
(`DELETE /fn_areceber_baixas/<id_recebimento>` = **estornar** the receipt, reopening the title).

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | receipt (movement) id | |
| `id_receber` | title | → `fn_areceber.id`; filter on it to see payments of one title |
| `data` | receipt date | |
| `credito` | amount credited | |
| `vdesconto` / `vacrescimo` / `descontos_adicionais` | discount / surcharge | |
| `valor_total_recebido`, `valor_liquido_recebido` | total / net received | |
| `historico`, `documento` | description, document | |
| `tipo_recebimento` | `D` Dinheiro, `H` Cheque, `C` Cartão de crédito, `CD` Cartão de Débito, `DP` Depósito, `P` Pix (EM DSV), `T` Transferência, `B` Boleto, `DC` Débito em conta | |
| `conta_` | cash/bank account | → `contas` |
| `id_lote_retorno` | bank return batch that settled it | |

## `fn_areceber_recebimentos` — cancel receivables (Cancelar recebíveis)
Operation used: `PUT /fn_areceber_recebimentos/<id_receber>` = UI "Cancelar Boletos" (see [financial actions](financial-actions.md)). n8n also lists
list/insert/delete for this resource; only the cancel form is documented.

## `fn_areceber_mot_cancelamento` — cancellation reasons (Motivos de cancelamento)
Operations: list / insert / update / delete. Needed to cancel a title (`id_mot_cancelamento`). Also used by
contract cancellation.

| Field | Meaning | Values |
|---|---|---|
| `motivo` | reason text | REQ |
| `id_conta` | account for cancelled value | → `planejamento_analitico`; REQ |
| `ativo` | `S`/`N` | |
| `libera_periodo` | `S`/`N`, REQ | |
| `inadimplencia` | counts as default (inadimplência) | `S`/`N` |
| `nao_vencidos_inadimplencia` | not-yet-due titles count as default | `S`/`N` |
| `finalidade` | applies to | `C` Contrato, `F` Financeiro, `A` Ambos |
| `considerar_churn` | counts in churn | `S`/`N` |

---

[Accounts and payables](financial-accounts.md) · [Financial actions](financial-actions.md) · [Billing workflows](financial-recipes.md)
