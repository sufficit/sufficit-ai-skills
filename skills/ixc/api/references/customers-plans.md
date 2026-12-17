# IXC plans and contract products

[Module index and precautions](customers.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check access changes, charges and messages to the customer.

## `vd_contratos` (Planos de venda, the sale plans)
Operations: list, insert, update, delete. This is the plan catalog that `cliente_contrato.id_vd_contrato` points to.
Use it to show plan names, prices and loyalty terms.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | plan id | |
| `tipo` | service type | `I`, `T`, `S`, `SVA`. **Required.** |
| `nome` | plan name | **Required.** |
| `valor_contrato` | plan value | Money as a string. The billed amount comes from the products (`vd_contratos_produtos`). |
| `Ativo` / `ativo` | status | `S` active, `N` inactive. The Postman doc writes `Ativo`; the body uses `ativo`. |
| `id_tipo_documento`, `id_modelo`, `id_carteira_cobranca`, `id_vendedor`, `id_filial`, `comissao` | defaults copied to new contracts | |
| `id_cidade` | plan valid for this city | → `cidade` |
| `fidelidade` | default loyalty in months | |
| `id_tipo_doc_ativ`, `id_produto_ativ`, `id_cond_pag_ativ`, `id_vendedor_ativ` | activation-fee defaults | |
| `utilizar_desconto_ate_vencimento`, `utilizar_desconto_por_repeticao`, `utilizar_desconto_no_produto_plano` | discount modes | `S`/`N` |
| `base_geracao_por_tipo_doc` | document basis | `OPC`, `PROD`, `P` |
| `tel_franquia_segundos`, `tel_franquia_prefix` | phone allowance | for telephony plans |
| `limitar_n_logins`, `logins_simultaneos` | login limits | hidden fields |

## `vd_contratos_produtos` (Planos por contrato: products of a plan or a contract)
Operations: list, insert, update, delete. This one table holds the products of a **plan** template (filter
`id_vd_contrato`) and the products of a specific **contract** (filter `id_contrato`). Together they are what is
billed.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | row id | |
| `tipo` | product type | `I` internet, … **Required.** |
| `id_plano` | bandwidth or service plan | → `radgrupos` (inferred, see [network](network.md)). **Required.** |
| `id_produto` | product | → `produtos` |
| `descricao` | description | |
| `qtde`, `valor_unit` | quantity, unit price | Both **required**. **[MONEY]** if changed. |
| `id_vd_contrato` | plan template | set for plan rows |
| `id_contrato` | contract | Set for contract rows. **Required** on insert per Postman. |
| `valor_ate_vencimento` | price if paid by the due date | |
| `fixar_ip` | fixed IP | **Required.** `0` = no (inferred). |
| `tipo_desconto`, `desconto_percentual`, `valor_desconto_produto`, `repetir`, `qtde_repeticoes_desconto_produto` | product discount | |

Listings: `vd_contratos_produtos.id_vd_contrato = <plan id>` gives the plan products.
`vd_contratos_produtos.id_contrato = <contract id>` gives the contract products. The view
`view_vd_contratos_produtos_gen` (filter `view_vd_contratos_produtos_gen.cliente_contrato_id`) lists the generated
products per contract ("Produtos por Contrato 1").

## `cliente_contrato_tipo` (Tipo de cobrança, the billing type)
Operations: list, insert, update, delete. Sets pre/post-paid billing and the overdue thresholds that drive automatic
warnings and blocks.

| Field | Meaning | Values / notes |
|---|---|---|
| `tipo_contrato` | name | **Required.** |
| `tipo_pagamento` | prepaid or postpaid | `Pre` Pré-pago, `Pos` Pós-pago. **Required.** |
| `base_periodo_prestacao` | service-period basis | `V` due date, `C` contract date, `P` period. **Required.** |
| `id_condicoes_pagamento` | payment terms | → `condicoes_pagamento`. **Required.** |
| `avisar_dias` | days overdue before the warning (FA) | **Required.** |
| `bloquear_dias` | days overdue before the automatic block (CA) | **Required.** |
| `bloqueio_renegociado_n_dias` | days overdue before blocking renegotiated debt | default 3 |
| `periodo`, `qtd_periodos` | billing period | `D` day, `M` month, `A` year. Both **required**. |
| `parcela_cobrar_proporcional` | which installment carries the prorated amount | `0` none, `1` first, `2` second |
| `dias_proporcional_cob_mes`, `parcelas_cob_adicional`, `max_titulos_abertos_gerar_contrato`, `dias_carencia_pre` | proration and limits | |
| `ativo` | active | `S`/`N` |

## `cliente_contrato_modelo` (Modelos de contrato, the print models)
Operations: list, insert, update, delete. These are the HTML templates for the printed contract and its terms.
Fields: `status` (`A`/`I`), `nome` (**required**), `eh_modelo_termo` (`S` = this model is a term), `texto`,
`cabecalho`, `prazo`, `fidelidade`, `cliente_contrato_comodato`, `cliente_contrato_de_permanencia`,
`termo_personalizado` (all HTML), `imprimir_comodatos` (`C` comodatos, `L` checklist, `T` all), `imprimir_login_assinante`,
`imprimir_pppoe`, `imprimi_roteador` (`S`/`N`), `id_contrato_testes`.

## Contract sub-tables

| Table | Purpose | Operations and key fields |
|---|---|---|
| `cliente_contrato_descontos` | discounts on a contract product | List by `cliente_contrato_descontos.id_contrato`. Insert, update, delete. Fields: `id_contrato`, `id_vd_contrato_produtos` (the product row inside the contract), `descricao`, `valor`, `percentual`, `data_validade`. **[MONEY]** |
| `cliente_contrato_acrescimos` | surcharges on a contract product | Same fields as discounts. Postman's list example filters on `cliente_contrato_descontos.id_contrato`, which looks like a copy-paste slip; use `cliente_contrato_acrescimos.id_contrato` (inferred). **[MONEY]** |
| `cliente_contrato_servicos` (catalog form `cliente_contrato_desc_serv`) | additional services (`tipo_acres_desc = A`) and additional discounts (`D`) | List with `qtype` `cliente_contrato_servicos.tipo_acres_desc`, then filter `id_contrato` in `grid_param`. Required on insert: `id_produto`, `descricao`, `id_unidade`, `quantidade`, `valor_unitario`, `valor_total`, `repetir` (`V` a number of times, `S` always), `data`, `status` (`A`/`I`), `status_nf21` (`A`/`I`), `id_contrato`, `tipo_acres_desc`. Discounts also need `id_produto_contrato_vinc` (the product they discount). `tipo`: `I`, `T`, `S`, `M`, `SVA`, `TV`. **[MONEY]** recurring charges. |
| `cliente_contrato_historico` | contract and customer history log | List, insert, update, delete. Fields: `tipo` (free text, e.g. "Atualiza assinatura"), `data`, `historico`, `id_cliente` (all required), `id_contrato`. Good place for agents to leave an audit note (with confirmation). |
| `cliente_contrato_alt_plano` | log of plan changes made with the wizard | List only. Filter by `id_contrato`, or by a date range: `grid_param` `[{"TB":"cliente_contrato_alt_plano.data_hora_alteracao","OP":"BE","P":"2026-04-01 00:00:00","P2":"2026-04-30 23:59:59"}]` (`BE` = between, with `P2`). |
| `cliente_contrato_comodato` | equipment lent to the customer (comodato) | Products: list with `qtype` `movimento_produtos.id_produto`. Assets (patrimônio): `movimento_produtos.id_patrimonio`. Filter `grid_param` `movimento_produtos.status_comodato = E` (lent out) and add `id_contrato`. Insert needs `id_produto`, `data`, `id_unidade`, `id_almox`, `filial_id`, `qtde_saida`, `valor_unitario`, `valor_total`, `status_comodato` (`E`), `id_classificacao_tributaria`, `tipo` (`S` product / `E` asset), `estoque`, `unidade_sigla`, `fator_conversao`, `id_contrato`. Assets also need `id_patrimonio` and `numero_patrimonial`. This moves stock. See [inventory and sales](inventory-sales.md). |
| `cliente_contrato_assinatura_termo` | terms attached to a contract | List, insert, update, delete. Fields: `id_termo`, `assinado` (`S`/`N`), `id_cliente_contrato_modelo`, `id_contrato` (all required). `token_assinatura_digital` and `url_assinatura_digital` are required only with IXC Assina. |
| `cliente_contrato_produtos_reajuste_valor` | price-adjustment rule (reajuste) | List, insert, update, delete. Required: `descricao`, `percentual`, `status` (contract status filter `A`, `I`, `P`, `N`, `D`, `T` = all), `status_internet` (`A`, `D`, `CM`, `CA`, `FA`, `AA`, `T`), `tipo_servico` (`I`, `F` phone, `S`, `T`). Optional filters: date ranges, `mes_ativacao` (1–12), `id_filial`, `cliente`, `contrato`, `tipo_cobranca`, `carteira_cobranca`, `cidade`, `condominio`, `plano_venda`, `tipo_pessoa`. It only takes effect through `gerar_acrescimo_25243`. |
| `cliente_contrato_servicos_param` | default discount/surcharge parameters | catalog only: `tipo_da` (`D`/`A`), `tipo` (`V` value / `P` percent), `valor`, `percentual`, `repetir`, `acao_tipo` (`N` normal, `A` birthdays), `uf`, `cidade` |
| `voip_sippeers` | SIP extensions of a contract | Listed under Contratos (`voip_sippeers.id_contrato`). See [network](network.md). |
| `fn_areceber` (filter `id_contrato`) | the contract's invoices | Listed under Contratos with `grid_param` `liberado=S`, `status!=C`, `status!=R`. See [financial](financial.md). |

---

[Customer details and identification](customers-record.md) · [Service contracts](customers-contracts.md) · [CRM, locations and integrations](customers-crm.md) · [Customer and contract actions](customers-actions.md) · [Customer workflows](customers-recipes.md)
