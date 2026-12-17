# IXC products and purchasing

[Module index and precautions](inventory-sales.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Review stock movements and fiscal effects before submitting.

## Products

### `produtos` — product / service catalog (Produtos)
Operations: list / insert / update / delete. Covers physical goods, patrimony models **and billable services**
(plans' products), so be careful: changing a service product can change what contracts bill.
| Field | Meaning | Values / notes |
|---|---|---|
| `descricao` | name | REQ, max 200 |
| `ativo` | active | REQ `S`/`N` |
| `tipo` | product type | REQ: `C`=Comércio, `S`=Serviço, `F`=Fabricação, `M`=Matéria Prima, `P`=Patrimônio, `O`=Consumo |
| `controla_estoque` | controls stock | REQ `S`/`N` |
| `movimentacao` | used in | REQ: `C`=Compra, `V`=Venda, `A`=Ambos (default) |
| `id_sub_grupo` | subgroup | REQ → `sub_grupo_produdos` |
| `unidade` | base unit | REQ → `unidades` |
| `preco_base` | base price | REQ, money |
| `valor`, `valor_custo`, `custo_medio`, `custo_medio_total`, `saldo` | computed price/cost/balance | RO |
| `aceita_valor` | | REQ, must be `P` |
| `icms_issqn` | tax regime | `ICMS` (default), `ISSQN`, `NT`=Não tributado |
| `id_class_fiscal` / `id_class_fiscal_entrada` | tax classification (out / in) | → `cnf_classificacao_tributaria` (out REQ in Postman) |
| `ncm` | NCM code | REQ in Postman → `produtos_ncm` |
| `cod_classificacao_servico` | telecom service classification (NFCom/SPED) | e.g. `0100401` = Assinatura de serviços de comunicação multimídia |
| `iss_natureza_operacao` | ISS nature | `1`=Tributação no município … `6`=Exigibilidade suspensa por procedimento administrativo |
| `controle_impressao_etiqueta` | label printing key | `5`=Padrão, `4`=MAC, `3`=Núm. Série, `2`=Núm. Patrimônio IXC, `1`=Cód. Patrimônio IXC |
| `id_fr_faturamento_classificacoes` | franchise billing class | → `fr_faturamento_classificacoes` |
| `plataforma`, `tv_*`, `id_sva_*`, `produto_playhub` | TV/SVA integration of service products | e.g. `plataforma`: `watch`, `playhub`, `ministrav2`… |
| `mostra_valor_ecommerce`, `tipo_ecommerce`, `ecommerce_prioridade` | e-commerce | REQ in Postman: `P`, `P`, `1` |
| `id_conta_estoque/despesa/receita/comodato` | accounting accounts | → `planejamento_analitico` |
The full product body has ~150 fields (vehicle fields `chassi`, `renavan`… for dealers, `checkbox1..40`); for
updates read the record and send it back whole.

### Minor product tables
| Table | Purpose (UI label) | Ops | Key fields |
|---|---|---|---|
| `produtos_unidades` | units a product can be moved in (Unidades por produto) | L/I/U/D | all REQ: `id_produto`, `id_unidade` → `unidades`, `fator_conversao`, `sigla`, `ativo` `S`/`N` |
| `unidades` | measure units (Unidades) | L/I/U/D | `descricao`, `sigla` (max 10), `codigo` |
| `grupo_produtos` | product group (Grupo de produtos) | L/I/U/D | `grupo`, `codigo_alternativo` (both required per Postman) |
| `sub_grupo_produdos` [sic, "produdos"] | product subgroup (Subgrupos de produtos) | L/I/U/D | REQ `id_grupo` → `grupo_produtos`, `sub_grupo`, `id_conta_estoque`, `id_conta_despesa`, `id_conta_receita2` → `planejamento_analitico`; `tipo_produto`: `veiculo`, `motos`, `caminhao`, `estofados`; `ecommerce` `S`/`N` |
| `fr_faturamento_classificacoes` | franchise billing classification of products (Classificação produtos franquia) | L/I/U/D | `descricao` REQ, catalog values `Brisa Music`, `Watch TV`, `Link`, `Celeti hub`; `porcentagem`; `ativo` REQ `S`/`N` |

## Purchasing (Entradas)

### `requisicao_compra` / `requisicao_compra_itens` — purchase requisition (Requisição de compra)
Operations: L/I/U/D for both. Internal request to buy.
Header: `filial_id` REQ, `data` REQ, `descricao` REQ, `funcionario` REQ → `funcionarios`, `id_setor` → `empresa_setor`,
`necessito_ate` (needed by), `status` RO `A`=Aberta, `F`=Fechada, `C`=Cancelada; `status_liberacao_compra` RO
`S`=Liberada, `N`=Não liberada; `descricao_cancelamento`, `id_pedido_compra`.
Items: `id_requisicao` REQ, `id_produto` REQ, `id_unidade` REQ, `qtde` REQ, `descricao_produto`, `id_pedido`,
`id_requisicao_material_item` (link to a material request item).

### `pedido_compra` / `pedido_compra_itens` — purchase order to a supplier (Pedido de compra)
Operations: L/I/U/D for both.
| Field | Meaning | Values / notes |
|---|---|---|
| `data` | date | REQ |
| `id_fornecedor` | supplier | REQ → `fornecedor` ([customers](customers.md)) |
| `id_condicoes_pagamento` | payment terms | REQ → `condicoes_pagamento` |
| `filial_id` | branch | → `filial` |
| `status` | status | RO: `A`=Aberto, `F`=Fechado, `C`=Cancelado |
| `status_liberado` | approval | `S`=Liberado, `N`=Não liberado |
| `tipo_desconto` / `valor_desconto` | discount type / value | `P`=Porcentagem, `V`=Valor |
| `tipo_frete` / `valor_frete` | freight | `E`=Emitente, `D`=Destinatário, `S`=Sem frete |
| `previsao_entrega`, `previsao_faturamento`, `data_liberacao` | dates | |
| `valor_total_produtos`, `valor_final` | totals | RO |
| `id_colaborador` | buyer | → `funcionarios` |
Items: `id_pedido_compra` REQ, `id_produto` REQ, `id_unidade` REQ, `quantidade` REQ, `valor_unitario` REQ,
`valor_total` REQ, `status` REQ (`A`), `tipo` REQ (`E` = entrada), `descricao_alt`, `observacao`, `id_entrada`,
`unidade_sigla`.

### `entrada` — purchase / goods receipt (Compra)
Operations: L/I/U/D. The fiscal entry of a supplier invoice; with `gera_estoque=S` it adds stock.
| Field | Meaning | Values / notes |
|---|---|---|
| `tipo_documento` | document type | REQ → `tipo_documento` (example `201`) |
| `id_fornecedor` | supplier | → `fornecedor` |
| `condicoes_pagamento` | payment terms | → `condicoes_pagamento` |
| `filial_id` | branch | REQ |
| `data_emissao` / `data_entrada` | issue / entry dates | REQ in Postman |
| `status` | status | RO: `A`=Aberta, `F`=Finalizada, `C`=Cancelada, `E`=Emitida |
| `gera_estoque` | generates stock | REQ `S`/`N` |
| `nfe_emitida` | NF-e issued by us | REQ, default `N` |
| `tipo_frete` | freight | `P`=Emitente, `A`=Destinatário, `9`=Sem frete |
| `tipo_entrada_compra` | how it was entered | `XML`, `DFE`=DF-e, `MANUAL` |
| `tipo_calculo_tributacao` | tax calc | RO: `XML`, `XMLA`=XML com alterações, `SIST`=Automático, `MAN`=Manual |
| `numero_nf`, `serie`, `modelo_nf`, `nfe_chave`, `arquivo_xml` | invoice identification | `arquivo_xml` import auto-creates supplier/carrier |
| `valor_total`, `icms_*`, `ipi_valor`, `vpis`, `vcofins`, `cbs_*`, `ibs_*`, retained taxes | totals | RO, computed |
| `realizar_rateio_outras_despesas` | spread other expenses | `S`/`N` |

| Related table | Purpose | Notes |
|---|---|---|
| `entrada_pedido` | links a purchase (`id_entrada`) to a purchase order (`id_pedido`) (Pedido de compra interno) | L/I |
| `movimento_produtos` | stock movement lines; for purchases filter `movimento_produtos.id_entrada` | L/I/U/D. REQ on insert: `id_produto`, `id_unidade`, `id_almox`, `quantidade`, `valor_unitario`, `valor_total`, `estoque` (`S`), `id_entrada`, `tipo` (`E` = entrada, `S` = saída), `unidade_sigla`. Same table backs sales items and structure allocations. |
| `fn_movim_finan` | accounting entries (Lançamentos contábeis) of a purchase or sale; filter `fn_movim_finan.id_entrada` or `.id_saida` | L/I/U/D. REQ: `id_conta` → `planejamento_analitico`, `data`, `historico`, `filial_id`; `debito`/`credito` RO; `tipo_lanc` default `M`. Accounting write: confirm with the user. |

---

[Stock and transfers](inventory-sales-stock.md) · [Sales and fleet](inventory-sales-outbound.md) · [Inventory and sales actions](inventory-sales-actions.md) · [Inventory workflows](inventory-sales-recipes.md)
