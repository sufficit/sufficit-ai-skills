# IXC customer and contract actions

[Module index and precautions](customers.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check access changes, charges and messages to the customer.

All of these are `POST` to `/<action>` with a JSON body and no `ixcsoft` header unless stated. The response is
`{"type":"success|error","message":…}`. Check `type`, and relay `message` when it is an error. The numeric suffixes
(`_15300`, `_23529`, …) are internal IXC button ids. They are opaque, stable names; the table below explains each
one.

## Contract status buttons

| Endpoint | UI label | Body | Effect |
|---|---|---|---|
| `cliente_contrato_ativar_cliente` | Status do contrato → **Ativar** | `{"id_contrato":"<id>"}` | Activates a pre-contract: `status` → `A` and `data_ativacao` is set. Access comes up. May generate the activation fee and the first invoices from the activation fields (inferred). Write. **[ACCESS] [MONEY]** |
| `desativar_cancelar_financeiro_nao_vencido` | Status → **Cancelar contrato e financeiro não vencido** | `{"id_contrato":"<id>","data_cancelamento":"DD/MM/YYYY","motivo_cancelamento":"<id fn_areceber_mot_cancelamento>","obs_cancelamento":"<text>"}` | Cancels the contract (`status` → `I`) and cancels its **not-yet-due** invoices. Overdue invoices stay open. Access is deactivated. **Destructive. [CANCELS] [MONEY] [ACCESS]** Only on the user's explicit request, with the reason confirmed. |
| `negativar_bloquear` | Status → **Negativar contrato e bloquear acesso** | `{"id":"<id_contrato>","id_cliente":"<id_cliente>"}` | Marks the contract negativated (`status` → `N`, reported to credit bureaus) **and blocks access**. **Destructive. [ACCESS] [CANCELS]** Legal and financial consequences for the customer. |
| `desistir_contrato` | Status → **Desistiu** | `{"id_contrato":"<id>","motivo_desistencia":"<id cliente_contrato_motivo_desistencia>","obs_desistencia":"<text>"}` | Records that the customer gave up (`status` → `D`). Fills `data_desistencia` and `obs_desistencia`. Used for contracts that were never activated (inferred). Write. **[CANCELS]** |

There is no documented "reactivate" or "change plan" button in the webservice. Reactivation and plan changes are
UI wizards. Plan changes leave a log in `cliente_contrato_alt_plano` (list only). New contracts created for these
reasons carry `motivo_inclusao` `R` (reactivation) or `U`/`D` (upgrade/downgrade). Doing either through the API means
inserting a new `cliente_contrato` and cancelling the old one. That has billing consequences, so do not attempt it
without the user and the ISP's procedure (inferred).

## Contract access buttons (status_internet and speed)

| Endpoint | UI label | Body | Effect |
|---|---|---|---|
| `cliente_contrato_15464` | Status acesso → **Liberar manualmente** (A) | `{"id_contrato":"<id>"}` | Sets `status_internet` → `A`. Manual unblock: access is restored regardless of overdue invoices. The automatic routine can block again on its next run unless the debt is settled or `nao_bloquear_ate` is set (inferred). **[ACCESS]** |
| `cliente_contrato_15300` | Status acesso → **Bloquear** (CM, Bloqueio manual) | `{"id_contrato":"<id>"}` | Sets `status_internet` → `CM`. The subscriber loses access, and active sessions are usually dropped (inferred). **[ACCESS]** |
| `cliente_contrato_15463` | Status acesso → **Avisar atraso** (FA, Financeiro em atraso) | `{"id_contrato":"<id>"}` | Sets `status_internet` → `FA`. This is the overdue-warning state, normally reached automatically after `avisar_dias`. The subscriber may be redirected to a warning page (inferred). **[ACCESS] [MESSAGES CUSTOMER]** (inferred) |
| `cliente_contrato_23529` | Status acesso → **Aguardando assinatura** (AA) | `{"id_contrato":"<id>"}` | Sets `status_internet` → `AA`. Access waits for the contract signature. **[ACCESS]** |
| `desbloqueio_confianca` | **Desbloqueio confiança** (trust unblock) | `{"id":"<id_contrato>"}` | A temporary trust unblock of an overdue-blocked contract. Fully documented in [network](network.md). **[ACCESS]** |
| `liberar_temporario_24722` | Ações → **Liberar temporariamente** | `{"get_id":"<id_contrato>"}` | Temporarily releases a blocked contract. Like the trust unblock, but started by an operator. The n8n node also exposes it as `cliente_contrato_btn_lib_temp_24722`. **[ACCESS]** |
| `suspender_temporario_29546` | Ações → **Suspender temporariamente** | The **full `cliente_contrato` record** (as read), including `id`; the Postman example has every field of the contract | Temporary suspension: `contrato_suspenso` → `S` for the period `data_inicial_suspensao`–`data_final_suspensao` (inferred from the fields). Access is cut and billing is affected for the period (inferred). Read the contract first and send it back with the suspension dates. **[ACCESS] [MONEY]** |
| `liberacao_reducao_contrato_29157` | Ações → **Liberação de redução de velocidade** | `{"get_id":"<id_contrato>"}` | Removes the speed reduction (`status_velocidade` `R` → `N`). **[ACCESS]** |

## Contract financial, print, comodato and signature buttons

| Endpoint | Body | Effect |
|---|---|---|
| `gerar_financeiro_contrato_15314` (Financeiro → **Gerar financeiro**) | `{"id_contrato":"<id>","tipo":"<billing type id>","id_cliente":"<id>","id_tipo_documento":"<id>"}` | Generates the contract's receivables (`fn_areceber` invoices). **[MONEY]** It can create duplicate charges. Check existing invoices first ([financial](financial.md)). |
| `cliente_contrato_imprimir_contrato_17678` (Imprimir → Contrato) | `{"id":"<id_contrato>"}` | Renders the printed contract from `cliente_contrato_modelo`. Read. |
| `botao_rel_28088` (Termos → Imprimir) | `{"id":"<id of cliente_contrato_assinatura_termo>"}` | Renders a term. Read. |
| `baixar_comodato_23069` (Comodato → Baixar → Outros almoxarifados) | `{"id":"<comodato row id>","id_almox":"<warehouse id>","id_almox_label":"<warehouse name>","id_filial_baixa":"<branch id>","id_filial_baixa_label":"<branch name>"}` | Returns lent equipment to a warehouse and closes the comodato. It works the same for products and assets. Write; moves stock. |
| `baixar_produto_imobilizado` | `{"get_id":"<comodato id>"}` | Patrimônio → Devolver → **Meu almoxarifado**: returns an asset to the user's own warehouse. Write. See [inventory and sales](inventory-sales.md). |
| `baixar_produto_imobilizado_outro_almox` | `{"id":"<comodato id>","id_almox":"<warehouse id>"}` | Returns an asset to another warehouse. Write. |
| `gerar_acrescimo_25243` (Reajuste de valor → **Gerar acréscimos**) | `{"id":"<id of cliente_contrato_produtos_reajuste_valor>"}` | Applies a price-adjustment rule. Every contract that matches the rule's filters gets the surcharge. **[MONEY]** A mass price change; confirm the scope with the user. |
| `gerar_documento_assinatura_digital` (Assinatura digital → Gerar novo documento) | `{"id_contrato":"<id>"}` | Creates a new IXC Assina signature document for the contract. Requires the **paid IXC Assina module**. Normally sends the signing link to the customer's e-mail or contact (inferred). Write. **[MESSAGES CUSTOMER]** (inferred) |
| `reenviar_link_assnatura_digital` (typo "assnatura" is the real name) | `{"id_contrato":"<id>"}` | Resends the signing link to the customer. Requires IXC Assina. **[MESSAGES CUSTOMER]** |

Contract-product helper actions seen only in the IXC n8n node (read):
- `cliente_contrato_retornar_produtos_contrato_28145`: `{"get_id":"<id_contrato>"}`, "Produtos por Contrato 1".
- `api_get_produtos_contrato`: `{"id_contrato":"<id>"}`, "Produtos por Contrato 2".

The listings `vd_contratos_produtos` and `view_vd_contratos_produtos_gen` usually serve the same purpose.

The financial buttons listed in the Contratos folder are documented in [financial](financial.md): `get_boleto` (PDF,
e-mail or SMS), `get_pix`, `fn_areceber_recebimentos_baixas_novo`, `fn_areceber_altera` and `relacionar_contrato`.

## Customer buttons

| Endpoint | Body | Effect |
|---|---|---|
| `botaoAjax_22282`, SMS mode (Cliente → Contato → **Enviar SMS**) | `{"tipo_envio_mensagem":"sms","celular":"(DD) 9XXXX-XXXX","id_gateway":"<SMS gateway id>","id_gateway_label":"<gateway name>","mensagem":"<text>","remetente":"<sender name, optional>","id_cliente":"<id>"}` | Sends an SMS **to the end customer** through a configured SMS gateway. It may cost money per message at the gateway. **[MESSAGES CUSTOMER]** Confirm the text and the number with the user. |
| `botaoAjax_22282`, omnichannel mode (**Enviar Omnichannel**) | `{"tipo_envio_mensagem":"omnichannel","celular":"<phone>","id_cliente":"<id>","msg_omnichannel":"<template id>","msg_omnichannel_label":"<template name>"}` | Sends a pre-registered omnichannel template (for example WhatsApp) to the customer. **[MESSAGES CUSTOMER]** |
| `botao_rel_26658` (**Enviar notificação push**) | `{"titulo":"<title>","mensagem":"<text>","id_cliente":"<id>"}` | Sends a push notification to the customer's app (the subscriber app). **[MESSAGES CUSTOMER]** |
| `cliente_arquivo` (Arquivos → **Visualizar**) | `{"id":"<cliente_arquivos.id>"}` | Returns the file content as base64. Read. |
| `consulta_spc_serasa` (Análise de crédito → Consulta de crédito; listing, `GET`/`POST`) | `ixcsoft: listar` + `{"qtype":"consulta_spc_serasa.id_cliente","query":"<id>","oper":"=", …}` | Lists the customer's credit checks. Read. |
| `imprimir_relatorio_inadimplencia` (`GET` in Postman) | `ixcsoft: listar` + `{"id":"<negativation id>"}` | Prints the credit-check (negativation) report. The Postman example sends an `IXC_Session` cookie, so it may need a UI session rather than the API token (inferred). Read. |
| `bloquear_desbloquear_sip` (Linha SIP → Bloquear/Desbloquear) | `{"get_id":"<SIP line id>"}` | Toggles the block on a customer's SIP phone line. **[ACCESS]** See [network](network.md). |

Label warning: the IXC docs swap the UI labels. The n8n node calls `botaoAjax_22282` "Enviar notificação push" and
`botao_rel_26658` "Enviar SMS", and the Postman folder screenshots are swapped too. Go by the body: `22282` takes
`celular` and `mensagem` (SMS or omnichannel); `26658` takes `titulo` and `mensagem` (push).

## CRM buttons

| Endpoint | Body | Effect |
|---|---|---|
| `PUT crm_negociacoes_simplificado/<id negociação>` (**Vencemos simplificado**) | `{"data_vencemos":"DD/MM/YYYY","id_responsavel":"<funcionarios id>","id_cliente":"<id>","id":"<id negociação>"}` | Marks the deal won. With the plan's `inserir_*` flags this can create the contract, login, ticket and task (inferred from the `crm_negociacoes` fields). Write. **[MONEY] [ACCESS]** (inferred) |
| `PUT crm_negociacoes_perdemos_data/<id>` (**Perdemos**) | `{"data_perdemos":"DD/MM/YYYY","id_responsavel":"<id>","id_cliente":"<id>","id":"<id negociação>"}` | Marks the deal lost. Write. |

## TV buttons

| Endpoint | Body | Effect |
|---|---|---|
| `ativar_usuario_playhub` | `{"get_id":"<tv_usuarios.id>"}` | Activates the PlayHub account at the provider. Write. Third-party billing (inferred). |
| `desativar_usuario_playhub` | `{"get_id":"<tv_usuarios.id>"}` | Deactivates the PlayHub account. Write. The customer loses the service. |

## Actions seen only in the IXC n8n node (undocumented)
The n8n node lists these without parameters or a mapping. Do not call them unless the user confirms how they work on
their IXC version:
- `assinar_contrato`, `assinar_termo`, `converter_cliente`, `contract_plans`
- `analise_credito`, `cliente_endereco_19479`, `diagnostico_cliente`, `listar_roteadores_do_cliente`
- `botao_Ajax_15343`, `botao_rel_20939`, `cliente_contrato_21517`, `liberacao_reducao_contrato_29154`
- `crm_negociacoes_29028`, `crm_negociacoes_29334`, `crm_canditados_23184`, `crm_canditados_27847`
- `botaoAjax_22264` and `imprimir_proposta` (proposals), `caixa_proxima_disponivel` (lead)

`viabilidade_tecnica` (viability check by address: `endereco`, `numero`, `bairro`, `cidade`, `estado`, `cep`) is
covered in [network](network.md) (inferred location).

---

[Customer details and identification](customers-record.md) · [Service contracts](customers-contracts.md) · [Plans and contract products](customers-plans.md) · [CRM, locations and integrations](customers-crm.md) · [Customer workflows](customers-recipes.md)
