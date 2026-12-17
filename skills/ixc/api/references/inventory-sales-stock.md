# IXC stock and transfers

[Module index and precautions](inventory-sales.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Review stock movements and fiscal effects before submitting.

## Stock and warehouses

### `almox` — warehouse / stock location (Almoxarifado)
Operations: list / insert / update / delete. A warehouse can be a physical stock room or a technician's van/personal
stock (technicians are linked to warehouses through `almox_usuario`, see [administration](administration.md)).
| Field | Meaning | Values / notes |
|---|---|---|
| `id` | warehouse id | |
| `descricao` | name | REQ, max 150 |
| `id_filial` | branch | REQ → `filial` |
| `ativo` | active | REQ `S`/`N` |
| `requisitar_preferencialmente_de` | default warehouse to request material from | → `almox` (via `requisitar_preferencialmente_de_almox`) |
Insert example (all fields required): `{"descricao":"<nome>","id_filial":"1","ativo":"S","requisitar_preferencialmente_de":"1"}`.

### `estoque_produtos_almox_filial` — stock balance per product/warehouse/branch (Saldos por almoxarifado / Meu estoque)
Operations: list only (read view). This is the answer to "how many of X are in warehouse Y".
| Field | Meaning | Values / notes |
|---|---|---|
| `id_produto` / `produto_descricao` | product | → `produtos` |
| `id_almox` / `almox_descricao` / `almox_ativo` | warehouse, name, active `S`/`N` | → `almox` |
| `id_filial` | branch | → `filial` |
| `saldo` | balance in the product unit | decimal string |
| `produto_unidade` | unit | |
| `produto_controla_estoque` | product controls stock | `S`/`N` |
| `produto_tipo`, `produto_ativo`, `produto_preco_base`, `produto_pcomissao`, `produto_id_class_fiscal` | product attributes copied into the view | |
Example: `{"qtype":"estoque_produtos_almox_filial.id_almox","query":"<id_almox>","oper":"=","page":"1","rp":"100"}`.

### `estoque_min_max_almox` — min/max stock per product and warehouse (Estoque mínimo e máximo)
Operations: list / insert / update / delete. **Prefix:** `qtype` uses `estoque_min_max.<field>`.
Fields: `id_produto` → `produtos`; `id_almox` → `almox`; `qtd_min`, `qtd_max` (decimals); `requisitar_mutiplo_de`
[sic] = fixed reorder quantity ("Quantidade fixa"); `status` = hidden field (example `"0"`).

### `patrimonio` — serialized asset / patrimony item (Patrimônios)
Operations: list (the collection documents only listing). Each row is one physical unit (router, ONU, tool) with
its own patrimony number; used by `id_patrimonio` in transfers, comodato (loan to customer) and structures.
Filter by `patrimonio.id`. Field catalog not in the wiki extract; inspect a returned record before filtering on
other fields. The IXC n8n node also exposes an unmapped action `validate_mac` on this resource (no body documented).

### `estrutura` — structure / site (Estrutura)
Operations: list / insert / update / delete. A physical site (POP, tower, cabinet, office) that holds patrimony and
consumed products.
| Field | Meaning | Values / notes |
|---|---|---|
| `descricao` | name | REQ, max 200 |
| `id_filial` | branch | → `filial` (REQ in the Postman example) |
| `id_cidade` | city | REQ → `cidade` |
| `ativo` | active | REQ, default `S` |
| `cep`, `endereco`, `numero`, `complemento`, `bairro`, `referencia`, `observacao`, `latitude`, `longitude` | address/location | |
| `id_planejamento_analitico` | accounting account | read-only |

### `su_oss_mov_produto_estrutura` and `su_oss_mov_produto_estrutura_consumo` — products allocated to a structure
Both are views over `movimento_produtos` (stock movements); **prefix** `movimento_produtos.*` in `qtype`/`grid_param`.
- `su_oss_mov_produto_estrutura` — patrimony of the structure (Patrimônio). List with
  `qtype=movimento_produtos.id_estrutura` plus `grid_param` `imobilizado = S` and `patrimonio >= 1`.
- `su_oss_mov_produto_estrutura_consumo` — the same records seen as "Produto como patrimônio", and also "Outros
  produtos" (consumables) when filtered `imobilizado = N`.
Insert (write, **moves stock out of `id_almox` into the structure**). Required per the collection: `id_produto`,
`data` (`DD/MM/YYYY`), `id_unidade`, `id_almox`, `qtde_saida`, `valor_unitario`, `valor_total`,
`id_classificacao_tributaria`, `tipo` (`S` = outbound), `estoque` (`S`), `unidade_sigla`, `fator_conversao`,
`id_estrutura`, `imobilizado` (`S` = patrimony, `N` = other products); plus `patrimonio` (patrimony id) for the
patrimony variant. Optional links: `id_oss_chamado` (service order), `id_oss_mensagem`, `id_saida`, `descartado`.
The n8n node lists unmapped actions `baixar_produto_outro` and `descartar_produto` (discard) on the consumo resource;
no body is documented, do not call them without testing on a lab IXC.

## Transfers and material requests

### `transf_almox_top` — transfer between warehouses, header (Transferência entre almoxarifados)
Operations: insert (documented); list fields from catalog. Immediate transfer (no confirmation step).
| Field | Meaning | Values / notes |
|---|---|---|
| `id_almox_saida` / `id_filial` | source warehouse / source branch | REQ → `almox` / `filial` |
| `id_almox_entrada` / `id_filial_entrada` | destination warehouse / destination branch | REQ |
| `data` | opening date | REQ, `DD/MM/YYYY` |
| `operador` | technician/operator of the operation | → `usuarios` (RO in catalog; Postman sends empty) |
| `obs` | note | REQ in the catalog |
| `documento`, `nf`, `id_saida` | generated document references | RO |

### `transf_almox_item` — item of a warehouse transfer
Operations: insert. **Inserting the item executes the transfer immediately** ("Após cadastrar, já é feito a
transferência"). Fields: `id_transf_almox` (header id from `transf_almox_top`), `id_produto`, `id_unidade`,
`unidade_sigla`, `qtde`, `fator_conversao`, `tipo_produto` (`C` = commerce product, `P` = patrimony in the
examples), `id_patrimonio` (empty for plain products; the patrimony id for serialized items).

### `transf_automatica` / `transf_automatica_produtos` — transfer log (Registros de transferências)
Operations: list (read-only). Records transfers made automatically by the system (e.g. when a service order
consumes material, `id_oss_chamado` filled). **Prefix:** `transf_almox.*` for `transf_automatica`,
`transf_almox_item.*` for `transf_automatica_produtos`.
Header fields: `id`, `data`, `operador`, `id_almox_saida`, `id_filial`, `id_almox_entrada`, `id_filial_entrada`,
`documento`, `obs`, `id_oss_chamado`, `id_produto`, `origem`. Item fields: `id`, `id_produto`, `qtde`,
`id_patrimonio`, `fator_conversao`, `id_transf_almox`.

### `requisicao_devolucao_material` — transfer with confirmation (Transferência com confirmação)
Operations: insert (documented), list. A transfer between two people's warehouses that the **receiving
colaborador must confirm** (typical for handing equipment between technicians).
| Field | Meaning | Values / notes |
|---|---|---|
| `id_funcionario` | sender colaborador | REQ → `funcionarios` |
| `id_almox_origem` / `id_filial_origem` | source warehouse / branch | REQ |
| `id_funcionario_destino` | receiving colaborador | REQ → `funcionarios` |
| `id_almox_destino` / `id_filial_destino` | destination warehouse / branch | REQ (destination list comes from `requisicao_transferencia_materal_almox_dest`) |
| `data` | creation date | `DD/MM/YYYY` |
| `data_confirmacao` | confirmation date | do not fill; set by the confirm button |
| `observacao` | note | |
| `status` | transfer status | `1`=Aberta (default on insert), `2`=Aguardando Confirmação, `3`=Confirmada, `4`=Cancelada |

### `itens_requisicao_devolucao_material` — items of a transfer with confirmation
Operations: insert. Fields: `id_requisicao_devolucao_material` (transfer id), `id_produto`, `id_unidade`
(→ `produtos_unidades`), `qtd`, `fator_conversao`, `tipo_produto` (hidden; product type such as `P`), and
`id_patrimonio` when the item is a serialized asset.

### `requisicao_material` / `requisicao_material_item` — material request from a technician (Requisição de material)
Operations: list / insert / update / delete for both. A technician asks a warehouse for material.
| Field (`requisicao_material`) | Meaning | Values / notes |
|---|---|---|
| `id_filial` | branch | REQ |
| `id_tecnico` | requesting colaborador | REQ → `funcionarios` |
| `id_almox` | warehouse | REQ → `almox` |
| `data` | date | REQ `DD/MM/YYYY` |
| `status` | status | `A`=Aberto, `P`=Parcial, `F`=Fechado, `C`=Cancelado |
| `tipo` | origin | `A`=Automática, `M`=Manual (default) |
| `id_mot_cancelamento` | cancellation reason | → `transf_mot_cancelamento` |
| `id_usuario_confirma`, `id_usuario_cancelamento`, `data_confirmacao`, `data_cancelamento` | audit | RO |
Item fields: `id_requisicao` (REQ), `id_produto` (REQ), `qtde` (REQ), `descricao`, `status`,
`saldo_almox_solicitante`, `id_usuario`. (The collection's "editar item" example body is a copy of the header body;
for item updates send the item's own fields.) n8n also lists an unmapped `requisicao_material_item_27795`.

---

[Products and purchasing](inventory-sales-products.md) · [Sales and fleet](inventory-sales-outbound.md) · [Inventory and sales actions](inventory-sales-actions.md) · [Inventory workflows](inventory-sales-recipes.md)
