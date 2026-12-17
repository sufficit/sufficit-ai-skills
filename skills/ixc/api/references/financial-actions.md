# IXC financial actions

[Module index and precautions](financial.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Confirm the title IDs, values and dates before changing the books.

## `get_boleto` — boleto PDF, invoice data, or send by e-mail/SMS (Imprimir boleto / Segunda via)
`POST /get_boleto` (no header). The official CPF flow uses `GET` with `ixcsoft: listar`; both are documented.

| Field | Meaning |
|---|---|
| `boletos` | title id(s) from `fn_areceber.id`, comma-separated (`"2233,3344"`) |
| `juro` | `S`/`N` — add interest for late payment |
| `multa` | `S`/`N` — add late fine |
| `atualiza_boleto` | default `S`; with `S`, an overdue boleto is recalculated (new due date/value with juro/multa, inferred) — the official flow says "always S". Sufficit production sends `N` to get the boleto exactly as issued |
| `tipo_boleto` | `arquivo` (default, PDF file), `dados` (invoice data, no file), `mail` (send by e-mail), `sms` (send by SMS) |
| `base64` | `S` returns the PDF base64-encoded, `N` returns binary (convert to PDF either way); used with `arquivo`/`dados` |
| `layout_impressao` | optional custom print layout id |

Production (Sufficit) body: `{"boletos":"<id>","juro":"N","multa":"N","atualiza_boleto":"N","tipo_boleto":"<type>"}`.

Response notes:
- `arquivo` + `base64: S`: a very large base64 string (hundreds of KB per boleto). Never print it to the chat or
  logs; decode to a `.pdf` file or forward as an attachment. Check for `{"type":"error"}` JSON before decoding.
- `dados`: structured boleto data; official note: works only when the title's `tipo_recebimento` is `Boleto`.
- `mail` / `sms`: **messages the end customer.** `mail` requires the e-mail templates configured in Configurações >
  Parâmetros > Parâmetros financeiro > Geral ("Servidor de e-mail boletos e faturas" / "… para vários boletos e
  faturas"); `sms` requires an SMS gateway and "SMS para envio de boletos"; SMS carries the boleto data, not the
  file. Confirm before sending.
- Effect: read (`arquivo`/`dados` with `atualiza_boleto: N`); `atualiza_boleto: S` may update the title (inferred);
  `mail`/`sms` = outbound customer message.

## `get_pix` — PIX copy-paste code of a title (Copiar código PIX)
`POST /get_pix` (official flow: `GET` + `ixcsoft: listar`), body `{"id_areceber":"<fn_areceber.id>"}`. Returns the
PIX data of the title (copy-paste "EMV" string and QR, inferred; inspect the actual keys). Works only when the
title's wallet generates PIX (`fn_carteira_cobranca.gera_pix_gateway`/`pix_gateway`). Effect: read (may create the
PIX charge at the provider on first call, inferred). Related: `get_pix_parameter` (n8n, unmapped) reads PIX
parameters of the installation.

## `fn_areceber_altera` (PUT) — edit title ("Alterar Boleto")
See the [receivable edit fields](financial-receivables.md). **Write**: changing `data_vencimento`/values of a registered boleto generates a remittance change;
keep `liberado: "S"`.

## `cancelar_financeiro` — cancel a title (Cancelar boleto)
`POST /cancelar_financeiro`, body `{"id":"<fn_areceber.id>","id_mot_cancelamento":"<id>","data_cancelamento":"DD/MM/YYYY"}`.
**Destructive write**: sets the title to `C`, removes the debt from the customer, may request bank write-off
(pedido de baixa) and counts in default/churn per the reason. Reversible only with `estornar_cancelamento`.

## `fn_areceber_recebimentos` (PUT) — cancel title with value ("Cancelar Boletos")
`PUT /fn_areceber_recebimentos/<id_receber>`. Body (official comments): `valor_cancelado` REQ (amount to cancel),
`id_cliente` REQ, `id_mot_cancelamento` REQ → `fn_areceber_mot_cancelamento`, `data_cancelamento` REQ, `obs`
optional, `status` REQ (`A` Aberto, `R` Recebido, `P` Parcial, `C` Cancelado), hidden fields copied from the title:
`data_emissao`, `data_vencimento`, `valor` (REQ), `cancelar_fatura`, `id_conta`, `documento`, `tipo_recebimento`,
`id_carteira_cobranca`, `id_saida`, `valor_recebido`, `valor_aberto`, `liberado` (recommended `S`, else hidden),
`libera_periodo`, `cancelamento_id_operador` → `usuarios`. **Destructive write**, same effects as
`cancelar_financeiro`; allows partial cancellation.

## `estornar_cancelamento` — undo a cancellation (Estornar boleto cancelado)
`DELETE /estornar_cancelamento`, body `{"get_id":"<fn_areceber.id>"}`. **Write**: reopens a cancelled title (debt
returns to the customer).

## `fn_areceber_recebimentos_baixas_novo` — receive a title manually (Receber boleto / baixa manual)
`POST /fn_areceber_recebimentos_baixas_novo`. Fields (empty in the official example; meanings from the
`fn_areceber_baixas` form): `filial_id`, `id_receber` (title id), `conta_` (cash/bank account → `contas`), `id_conta`
(analytical account), `tipo_recebimento` (`D`,`H`,`C`,`CD`,`DP`,`P`,`T`,`B`,`DC`), `data`, `documento`, `pdesconto` /
`vdesconto` (discount % / value), `id_motivo_desconto`, `pacrescimo` / `vacrescimo` (surcharge % / value),
`valor_parcela` (title amount), `credito`, `debito`, `valor_total_recebido`, `historico`, `tipo_r`, `previsao`,
`tipo_lanc` (last three undocumented; mirror the UI defaults — the payables equivalent uses `tipo_p: "T"`,
`tipo_lanc: "P"`). **Write that moves money in the books**: marks the title `R`/`P`, credits the account, may
unblock the customer's contract and request bank write-off. Only when the user confirms the payment really
happened. Undo: `DELETE /fn_areceber_baixas/<id_recebimento>`.

## `DELETE /fn_areceber_baixas/<id_recebimento>` — reverse a receipt (Estornar recebimento)
`id_recebimento` = `fn_areceber_baixas.id` (a `fn_movim_finan` id). **Destructive write**: the title goes back to
open/partial and the customer owes again (may trigger blocking by the collection rules).

## `fn_areceber_agrupamento` — list titles for invoice grouping (Agrupamento de faturas)
`POST /fn_areceber_agrupamento`, body `{"idCliente":"<id>","idContrato":"","limiteDiasBusca":"100","rp":"1000","page":"1"}`
(`idContrato` optional; `limiteDiasBusca` = number of days considered). Read: lists titles eligible to be grouped
into one invoice. Note camelCase parameters.

## `fn_areceber_26382` — unmapped receivable button (n8n only, no parameters documented). Do not call.

## Renegotiation wizard (ordered flow)
Renegotiation replaces open titles with new ones (new installments, interest/fine/discounts). **Write that rewrites
the customer's debt**: originals become renegotiated (`titulo_renegociado`), new titles are created, often with new
boletos sent. Run only on explicit request, showing the user totals before step 5.

1. `POST /renegociar_selecionados` body `{"get_id":"<id1>,<id2>"}` (fn_areceber ids). Opens a renegotiation with
   the selected titles; the response carries the renegotiation id (`fn_renegociacao_wiz.id`; inspect the response).
2. `PUT /fn_renegociacao_wiz/<id_renegociacao>` fill the wizard (edit only; official warning: this endpoint opens a
   renegotiation with or without titles, use it only to edit). REQ: `id_filial`, `id_conta` (revenue account),
   `id_cliente`, `data_emissao`, `previsao` (`S`/`N`/`M`), `id_carteira_cobranca`, `id_condicao_pagamento` →
   `condicoes_pagamento`, `contrato_renegociacao` (contract id), `valor_parcelas`, `valor_total`,
   `valor_renegociado`, `valor_total_pagar`, `status: "A"`, `finalizar: "N"`. Optional: `vendedor_renegociacao`,
   `data_vencimento` (first due date), `valor_acrescimos`, `valor_descontos` (`"0,00"` format), `acre_juros_multa`,
   `data_finalizada` (empty).
3. Adjust titles: `POST /adicionar_titulo_renegociacao` `{"id_renegociacao_aux":"<id_renegociacao>","get_id":"<fn_areceber.id>"}`;
   `POST /remover_titulo_renegociacao` `{"id_renegociacao":"<id_renegociacao>","get_id":"<fn_areceber.id>"}`
   (note the different key names).
4. `POST /calcula_juros_multa` `{"id_carteira_cobranca":"<id>","id_condicao_pagamento":"<id>","id":"<id_renegociacao>"}`
   recalculates interest/fine and installments. Run again after any add/remove.
5. Finalize: `PUT /fn_renegociacao_wiz/<id_renegociacao>` with the same body, `status: "A"` (keep),
   `data_finalizada: "<today DD/MM/YYYY>"`, `finalizar: "S"`. This generates the new titles.

## Payables buttons
| Endpoint | What it does | Effect |
|---|---|---|
| `POST /fn_apagar_pagamentos_baixas` and `POST /botao_pagar_26409` | pay a payable manually (Pagar / baixa manual). Same body: `id_pagar` (+`_label`), `filial`, `conta_` (paying account → `contas`, +`conta__label`), `tipo_pagamento` (example `D` Dinheiro), `chave_pix`, `cheque_*`, `id_conta_class_finan_a`, `id_conta`, `data`, `documento`, `pdesconto`/`vdesconto`, `pacrescimo`/`vacrescimo`, `valor_parcela`, `debito`, `valor_total_pago` (`"0,20"` format), `historico`, `tipo_p: "T"`, `tipo_lanc: "P"`, `filial_id`, `id_operador`. `botao_pagar_26409` is the newer button id of the same form (n8n: unmapped) | write, money out in books |
| `POST /botao_estornar_cancelamento_26200` `{"get_id":"<fn_apagar.id>"}` | undo cancellation of a payable (Estornar pagamento cancelado) | write |
| `DELETE /fn_apagar_baixas/<id_movim_finan>` | reverse a payment of a payable (Estornar pagamento) | destructive write |
| `POST /fn_apagar_auditoria` | audit a payable: `status` `A` Aprovado / `R` Reprovado / `C` Corrigido, `id_fn_apagar` REQ, `tipo` `I` Interno / `E` Externo, `motivo`, `operador`, `data_hora` | write (audit trail) |
| `POST /fn_apagar_arquivos_download` `{"id":"<id_arquivo>"}` | download a payable attachment (one Postman copy passes the payable id; use the file id) | read, binary |

## Fiscal reports
| Endpoint | What it does |
|---|---|
| `GET /botao_rel_19314` (`ixcsoft: listar`) | print NF modelo 21/22 (telecom invoices) for a period |
| `GET /botao_rel_25740` (`ixcsoft: listar`) | same report with the custom print layout |

Body (both): `id_filial`, `mes`, `ano`, `data_emissao`, `tipo_contrato` (example `X`), `produto`, `cidade`,
`tipo_pessoa` (`T`, inferred Todos), `modelo` (`T`), `finalidade` (`N`), `id_vd_inicial`/`id_vd_final` (sale id
range), `num_nf_inicial`/`num_nf_final`, `serie_nota`, `identificacao_estrutura` (`N`), `base_geracao_tipo_doc`
(`P`), `lucro_presumido` (`S`), `gerar_convenio_segundo_plano` (`S`, generate in background), `id_cliente`,
`id_mensagem`. Code meanings beyond the examples are undocumented. Read-only but heavy; restrict by `id_filial`,
month and customer.

---

[Receivables and settlements](financial-receivables.md) · [Accounts and payables](financial-accounts.md) · [Billing workflows](financial-recipes.md)
