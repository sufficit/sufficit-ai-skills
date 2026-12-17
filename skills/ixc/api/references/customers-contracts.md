# IXC service contracts

[Module index and precautions](customers.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check access changes, charges and messages to the customer.

## `cliente_contrato` (Contrato do cliente, the service contract)
Operations: list, insert, update (`PUT /cliente_contrato/<id>`, full record), delete. A contract is one subscription
(internet, phone, services or SVA). Its two status fields decide billing and access. **Change status with the
[contract buttons](customers-actions.md), not with a `PUT`.** The buttons also run IXC's side effects: RADIUS
disconnect, history entries and receivables.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | contract id | Use it as `id_contrato` everywhere. |
| `tipo` | service type | `I` Internet, `T` Telefonia, `S` Serviços, `SVA`. **Required.** |
| `id_cliente` | customer | → `cliente`. **Required.** |
| `id_vd_contrato` | sale plan | → `vd_contratos`. **Required.** This is "the plan". |
| `contrato` | contract description | Usually the plan name, e.g. `PLANO TESTE 10 MB`. **Required.** |
| `descricao_aux_plano_venda` | extra plan description | |
| `status` | contract status | `P` Pré-contrato (default), `A` Ativo, `I` Inativo (cancelled/deactivated), `N` Negativado (reported to credit bureaus), `D` Desistiu (gave up before activation) |
| `status_internet` | access status | `A` Ativo, `D` Desativado (default), `CM` Bloqueio Manual, `CA` Bloqueio Automático, `FA` Financeiro em atraso (overdue, warning stage), `AA` Aguardando Assinatura (waiting for signature) |
| `status_velocidade` | speed status | `N` Normal, `R` Reduzida (speed reduced for overdue payment) |
| `situacao_financeira_contrato` | financial situation | read-only, e.g. `R` |
| `data` | financial base date | **Required.** Billing is anchored on this date. |
| `data_ativacao` | activation date | Set by activation. |
| `data_assinatura` | signature date | read-only |
| `data_renovacao`, `data_expiracao`, `renovacao_automatica` | renewal, expiry, auto-renew | `renovacao_automatica` is `S`/`N` and **required**. |
| `fidelidade`, `desconto_fidelidade` | loyalty period in months, and the loyalty discount | |
| `pago_ate_data` | paid-up-to date | read-only |
| `motivo_inclusao` | why the contract was created | `I` Instalação, `U` Upgrade, `D` Downgrade, `M` Mudança de endereço (address change), `T` Mudança de tecnologia (technology change), `L` Mudança de titularidade (ownership transfer), `N` Negociação, `R` Reativação (reactivation) |
| `id_tipo_contrato` | billing type | → `cliente_contrato_tipo`. **Required.** |
| `id_modelo` | print model | → `cliente_contrato_modelo`. **Required.** |
| `id_filial` | branch | **Required.** |
| `id_tipo_documento` | invoice document type | → `tipo_documento`. **Required.** |
| `id_carteira_cobranca` | billing wallet | → `fn_carteira_cobranca`. **Required.** |
| `id_vendedor` | salesperson | → `vendedor`. **Required.** |
| `cc_previsao` | accounting regime | `P` default (parâmetros), `N` competência, `S` caixa, `M` manual. **Required.** |
| `tipo_cobranca` | how billing is sent | `P` default, `I` printed, `E` e-mail. **Required.** |
| `base_geracao_tipo_doc` | document basis | `P` default, `OPC` optional contract document, `PROD` product document. **Required.** |
| `bloqueio_automatico` | auto-block on overdue | `S`/`N`. **Required.** |
| `nao_bloquear_ate` | do not block until (date) | |
| `aviso_atraso` | overdue warning | `S`/`N`. **Required.** |
| `nao_avisar_ate` | do not warn until (date) | |
| `desbloqueio_confianca` | trust unblock allowed | `S` enabled, `N` disabled, `P` default |
| `desbloqueio_confianca_ativo` | trust unblock in use now | `S`/`N` |
| `restricao_auto_desbloqueio`, `motivo_restricao_auto_desbloq` | self-unblock restriction, and its reason | |
| `liberacao_bloqueio_manual` | "Forçar status acesso" | `S`, `N`, `P` |
| `liberacao_suspensao_parcial`, `nao_susp_parc_ate` | partial-suspension release | `H` enabled, `D` disabled, `P` default |
| `contrato_suspenso`, `data_inicial_suspensao`, `data_final_suspensao` | temporary suspension | `S`/`N` |
| `data_cancelamento`, `motivo_cancelamento`, `motivo_adicional`, `obs_cancelamento`, `origem_cancelamento` | cancellation | `motivo_cancelamento` → `fn_areceber_mot_cancelamento`. `motivo_adicional` → `fn_areceber_mot_cancelamento_adicional`. `origem_cancelamento` is `M` manual or `A` automático. |
| `data_negativacao`, `id_motivo_negativacao`, `protocolo_negativacao`, `obs_negativacao` | negativation | `id_motivo_negativacao` → `contrato_motivo_negativacao` |
| `data_desistencia`, `motivo_desistencia`, `obs_desistencia` | gave up | `motivo_desistencia` → `cliente_contrato_motivo_desistencia`. Production flows read `obs_desistencia`. |
| `data_acesso_desativado` | access deactivation date | read-only |
| `dt_ult_bloq_auto`, `dt_ult_bloq_manual`, `dt_ult_desbloq_auto`, `dt_ult_desbloq_manual`, `dt_ult_finan_atraso`, `dt_ult_des_bloq_conf`, `dt_ult_ativacao`, `dt_utl_negativacao`, `dt_ult_desiste` | last-event dates | All read-only. Useful for "when was it blocked?". |
| `taxa_instalacao`, `id_produto_ativ`, `id_tipo_doc_ativ`, `id_cond_pag_ativ`, `ativacao_numero_parcelas`, `ativacao_valor_parcela`, `ativacao_vencimentos` | activation (installation) fee and its installments | **[MONEY]** when activation generates them. |
| `id_contrato_principal` | parent contract | → `cliente_contrato` |
| `contrato_recorrencia`, `status_recorrencia` | recurring charge | `PIX` (Pix automático), `CREDIT` (credit card), `N` (none). Status: `AGUARDANDO_APROVACAO`, `APROVADA`, `REJEITADA`, `EXPIRADA`, `CANCELADA`. |
| `assinatura_digital`, `integracao_assinatura_digital`, `url_assinatura_digital`, `token_assinatura_digital`, `email_assinatura_digital`, `contato_assinatura_digital`, `testemunha_assinatura_digital` | digital signature | `S`, `N`, `P`. The URL and token are set by IXC Assina. |
| `endereco_padrao_cliente` | use the customer's address | Default `S`. Otherwise the contract has its own address fields (`endereco`, `cidade`, …, plus `*_novo` used for address changes). |
| `id_instalador` | installer | → `fornecedor` |
| `avalista_1`, `avalista_2` | guarantors | → `cliente` |
| `obs`, `obs_contrato`, `alerta_contrato` | notes | `obs` is HTML |

Required on insert (Postman): `tipo`, `id_cliente`, `id_vd_contrato`, `contrato`, `id_tipo_contrato`, `id_modelo`,
`id_filial`, `data`, `id_tipo_documento`, `id_carteira_cobranca`, `id_vendedor`, `cc_previsao`, `tipo_cobranca`,
`renovacao_automatica`, `base_geracao_tipo_doc`, `bloqueio_automatico`, `aviso_atraso`. A new contract starts as
`status=P` with `status_internet=D`. It does nothing until it is activated.

```json
{"qtype":"cliente_contrato.id_cliente","query":"<id_cliente>","oper":"=","page":"1","rp":"20",
 "sortname":"cliente_contrato.id","sortorder":"desc"}
```
Read `id`, `contrato`, `status`, `status_internet`, `status_velocidade`, `id_vd_contrato`, `data_ativacao`, and
`obs_desistencia` or `motivo_cancelamento` when the contract is not active. To list only active contracts, add
`grid_param` `[{"TB":"cliente_contrato.status","OP":"=","P":"A"}]`.

Reading the status pair:

| `status` | `status_internet` | Meaning |
|---|---|---|
| `A` | `A` | active, with access |
| `A` | `FA` | active, overdue warning (the subscriber may get a notice page) (inferred) |
| `A` | `CA` | active, blocked automatically for non-payment |
| `A` | `CM` | active, blocked manually by an operator |
| `A` | `AA` | active, waiting for the contract signature |
| `P` | `D` | pre-contract, not yet activated |
| `I` | `D` | inactive or cancelled |
| `N` | `CM` or `CA` | negativated and blocked (inferred) |
| `D` | `D` | customer gave up before activation (inferred) |

---

[Customer details and identification](customers-record.md) · [Plans and contract products](customers-plans.md) · [CRM, locations and integrations](customers-crm.md) · [Customer and contract actions](customers-actions.md) · [Customer workflows](customers-recipes.md)
