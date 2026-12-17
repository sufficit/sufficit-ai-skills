# IXC sales and fleet

[Module index and precautions](inventory-sales.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Review stock movements and fiscal effects before submitting.

## Sales and outbound (Saídas)

### `vd_saida` — sale / outbound fiscal document (Venda)
Operations: L/I/U/D. Every sale, comodato outbound, activation fee and the base of NF-e/NFS-e/NFCom documents.
| Field | Meaning | Values / notes |
|---|---|---|
| `id_cliente` | customer | REQ → `cliente` |
| `id_contrato` / `id_contrato_avulso` | linked contract | → `cliente_contrato` |
| `id_tipo_documento` | document type | REQ → `tipo_documento` (example `501`) |
| `id_condicao_pagamento` | payment terms | REQ → `condicoes_pagamento` |
| `filial_id` | branch | REQ |
| `id_comissionado` | seller receiving commission | REQ → `vendedor` |
| `data_emissao` / `data_saida` | dates | REQ `DD/MM/YYYY` |
| `status` | status | RO: `A`=Aberto, `F`=Finalizado, `C`=Cancelado, `D`=Denegada, `AP`=Aguardando processamento, `PE`=Processado com erro |
| `gera_estoque` | moves stock | REQ `S`/`N` |
| `previsao` | accounting regime | `N`=Competência (Previsão Não, default), `S`=Caixa (Previsão Sim) |
| `modalidade_frete` | freight | REQ: `0`=emitente, `1`=destinatário, `2`=terceiros, `9`=Sem frete |
| `cnpj_venda`, `razao_venda` | use customer CNPJ / name on the document | REQ `S`/`N` (default `S`) |
| `informar_local_entrega` | separate delivery address | REQ `S`/`N`; `*_entrega` fields when `S` |
| `indFinal` | final consumer | `1`=Sim, `0`=Não |
| `indPres` | buyer presence | `1`=Presencial, `2`=Internet, `3`=Teleatendimento, `4`=NFC-e entrega, `5`=presencial fora do estabelecimento, `9`=Outros, `0`=Não se aplica |
| `impresso` | printed | `N`/`S` |
| `criada_contrato_taxa_ativacao` | created by contract activation fee | `N`/`S` |
| `numero_nf`, `serie`, `modelo_nf`, `nfse_status` (default `NE`), `nfse_lote`, `nfse_prot` | fiscal number/status | RO/system |
| `valor_total` | total | RO |
| `ids_areceber`, `data_vencimento_areceber` | receivables generated on finalize | RO → `fn_areceber` |
| `id_transf_almox_top`, `id_filial_destino` | inter-branch transfer sale | |
| `avalista_1`, `avalista_2` | guarantors | → `cliente` |

### `vd_saida_produtos` — items of a sale
Operations: L/I/U/D. **Prefix:** `movimento_produtos.*` (e.g. `movimento_produtos.id_saida`). REQ on insert:
`id_saida`, `id_produto`, `id_unidade`, `id_almox`, `quantidade`, `qtde_saida`, `valor_unitario`, `valor_total`,
`estoque` (`S`), `tipo` (`S`), `fator_conversao`, `unidade_sigla`, `movimento_cancelamento_venda` (must be `N`).

### `vd_pedido_venda` — sales order (Pedido de venda)
Operations: L/I/U/D. **Prefix:** `pedido.*`.
Fields: `cliente` REQ → `cliente`; `forma_pagamento` REQ → `condicoes_pagamento`; `vendedor` REQ → `vendedor`;
`data`, `data_entrega` REQ; `status` REQ `6`=Novo (default), `2`=Em processo, `4`=Faturado; `modalidade_frete`
`9`/`2`/`1`/`0` (as in `vd_saida`); `id_vd_saida` RO (sale generated); `filial_id` REQ; `percentual_desconto`;
export fields (`incoterm`, `porto_*`, `companhia_maritima`…).

### Service-order sales (catalog only)
| Table | Purpose | Key fields |
|---|---|---|
| `pedido_os` | sales order created from a service order (Pedido de venda via O.S.) | `id_oss_chamado`, `id_saida` RO, `id_cliente` REQ, `id_contrato`, `id_condicao_pagamento` REQ; `status_pedido_os` `A`=Aberto, `F`=Concluído, `C`=Cancelado; `status_fat_os` `N`=Novo, `F`=Faturado, `C`=Cancelado, `A`=Aguardando faturamento; `tipo_produtos` `PRO`, `SER`, `COM`=Comodato, `PAT`=Patrimônio |
| `vd_saida_fat_os` | O.S. orders pending invoicing (Pedidos O.S.) | `status` `A`/`F`/`C`; `status_fat_os` `1`=Faturado, `2`=Cancelado, `3`=Aguardando faturamento |

## Contract products

| Table | Purpose | Notes |
|---|---|---|
| `vd_contratos_produtos` | products of a sales plan (`id_vd_contrato`) or of a specific contract (`id_contrato`) | List by `vd_contratos_produtos.id_vd_contrato` = the plan id taken from the contract (`cliente_contrato.id_vd_contrato`), or by `vd_contratos_produtos.id_contrato` for products added to that contract only. Full CRUD is in [customers](customers.md). |
| `view_vd_contratos_produtos_gen` | read view: all products effectively billed on a contract (plan + contract-specific) | List by `view_vd_contratos_produtos_gen.cliente_contrato_id`. n8n also exposes button `api_get_produtos_contrato` with `{"id_contrato": "<id>"}` (Produtos por Contrato 2). |

## Fleet (Frota)

| Table | Purpose (UI label) | Ops | Key fields |
|---|---|---|---|
| `veiculos` | company vehicles (Veículos) | L/I/U/D | REQ `placa`, `descricao`, `oleo` (oil-change km), `tipo_rodado` (`01` Truck, `02` Toco, `03` Cavalo Mecânico, `04` VAN, `05` Utilitário, `06` Outros), `tipo_carroceria` (`00` n/a, `01` Aberta, `02` Fechada/Baú, `03` Granelera, `04` Porta Container, `05` Sider), `uf_veiculo` → `uf`; `renavam` REQ in catalog; `status` `A`=Sim (active), `I`=Não; `status_veiculos` `on`/`off` (tracker connected); `reastreador` [sic] = tracker id; `condutor_principal` → `funcionarios`; `categoria_veiculo` `MOTO`/`CARRO`/`CAMINHAO`; `combustivel_tipo` `GAS`, `ALCOOL`, `GASOLINA`, `DIESEL`, `ELETRICO`, `HIBRIDO` |
| `veiculos_despesas` | vehicle expenses (Despesas com veículos) | L/I/U/D | REQ `id_veiculo`, `tipo` (example `T`), `data`, `descricao` (catalog), `quantidade_litros`, `valor_litro`, `valor`, `kilometragem`; `id_condutor` → `funcionarios`; `gerar_contas_apagar` `S`/`N` (**default S: creates an accounts-payable entry**, `id_apagar`); `status_contas_apagar` `A`=A pagar, `F`=Pago, `P`=Parcial, `C`=Cancelado; `classificacao_infracao` `L`, `M`, `G`, `GR` (traffic fine severity) |
| `veiculos_tracker` | GPS tracker positions (Rastreadores de veículos / Logs de rastreamento) | L/I/U/D | REQ `rastreador` (tracker id, matches `veiculos.reastreador` / `funcionarios.rastreador`), `lastupdate` (`DD/MM/YYYY HH:MM:SS`); `latitude`, `longitude`, `speed`, `gps_time`. Insert is how a tracker integration pushes positions. |

---

[Stock and transfers](inventory-sales-stock.md) · [Products and purchasing](inventory-sales-products.md) · [Inventory and sales actions](inventory-sales-actions.md) · [Inventory workflows](inventory-sales-recipes.md)
