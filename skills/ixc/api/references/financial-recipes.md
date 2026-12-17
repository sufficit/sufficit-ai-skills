# IXC billing workflows

[Module index and precautions](financial.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Confirm the title IDs, values and dates before changing the books.

## Open invoices by CPF/CNPJ → PIX copy-paste or linha digitável
1. Mask the document (`000.000.000-00` / `00.000.000/0000-00`), list `cliente` with
   `qtype: cliente.cnpj_cpf`, `oper: =`, `rp: 1`; take `id` (several matches → ask which). See [customers](customers.md).
2. List `fn_areceber` by `id_cliente` with `grid_param` `liberado = S`, `status != R` and `status != C`, sorted by
   `fn_areceber.data_vencimento asc`. Check `type` for errors; `total: 0` → "no open invoices".
3. Present each title: `id`, `data_vencimento` (overdue?), `valor_aberto` (fallback `valor`), `data_inicial`–`data_final`.
4. For the chosen title:
   - PIX: `POST /get_pix {"id_areceber":"<id>"}` → copy-paste string. Empty/error → wallet has no PIX.
   - Boleto: use `linha_digitavel` from the listing; `gateway_link` if present is the payment page.
   - PDF: `get_boleto` `tipo_boleto: arquivo`, `base64: S`, save to file and send as attachment.
   For overdue titles the stored line/PIX may reflect the original due date; `atualiza_boleto: "S"` with
   `juro`/`multa` `S` gives an updated boleto (confirm with the ISP's policy).
5. Do not mark anything as paid; payment confirmation comes from the bank/gateway return.

## Last invoices of a customer (production pattern)
`fn_areceber` by `id_cliente`, `rp: 20`, `sortname: fn_areceber.id`, `sortorder: desc`; read `nn_boleto`, `status`,
`data_emissao`, `data_vencimento`, `data_inicial`, `data_final`, `valor`, `linha_digitavel`, `gateway_link` and
`total`. Then `get_boleto {"boletos":"<id>","juro":"N","multa":"N","atualiza_boleto":"N","tipo_boleto":"arquivo"}`
for the second copy.

## "I already paid" check
List `fn_areceber` by `id`; `status R` = paid (see `pagamento_data`, `valor_recebido`, `recebido_via_pix`).
`aguardando_confirmacao_pagamento: S` = waiting confirmation. Still `A`: list `fn_areceber_baixas` filtered by
`fn_areceber_baixas.id_receber` (empty = no receipt). Bank returns usually post D+1/D+2; do not do a manual baixa
without proof and explicit operator request.

## Send second copy by e-mail
Confirm the customer's e-mail in `cliente`, then `get_boleto` `{"boletos":"<id>","juro":"S","multa":"S","atualiza_boleto":"S","tipo_boleto":"mail"}`.
Messages the end customer; error = e-mail template not configured.

## Cancel a title (on explicit request)
List `fn_areceber_mot_cancelamento` (`ativo S`, `finalidade F`/`A`), confirm reason, title, value with the user,
then `cancelar_financeiro`. Undo: `estornar_cancelamento {"get_id":"<id>"}`.

## Change a due date
List `fn_areceber_altera` by `fn_areceber.id`, change `data_vencimento` on the returned object (keep `liberado: S`,
set `motivo_alteracao: "06"` when the wallet is registered and the ISP uses remittance changes), `PUT` the whole
object, then re-list to verify.

## Renegotiate overdue titles
Collect overdue ids (status A/P, past due) → steps 1–5 of the wizard; present `valor_total_pagar`, installments
(`condicoes_pagamento`) and first due date to the user before `finalizar: "S"`; afterwards list the customer's new
titles and send them (`get_boleto`).

---

[Receivables and settlements](financial-receivables.md) · [Accounts and payables](financial-accounts.md) · [Financial actions](financial-actions.md)
