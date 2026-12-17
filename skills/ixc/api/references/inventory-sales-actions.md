# IXC inventory and sales actions

[Module index and precautions](inventory-sales.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Review stock movements and fiscal effects before submitting.

All take a small JSON body; none uses `ixcsoft: listar` unless stated. Opaque numeric suffixes (`_25738`, `_29158`)
are IXC form-button ids; they are stable names, not record ids.

## Patrimony and structures
### `baixar_produto_imobilizado` — return a structure's patrimony item to my warehouse
`POST /baixar_produto_imobilizado`, body `{"get_id": "<id>"}` (the collection labels it "ID do Comodato": the
movement/allocation id of the patrimony, from `su_oss_mov_produto_estrutura`). Effect: write — removes the asset
from the structure (or comodato) and puts it back in the calling user's warehouse ("Patrimônio > Baixar > Meu
almoxarifado"). Stock only; no billing.
### `baixar_produto_imobilizado_outro_almox` — return a patrimony item to another warehouse
`POST`, body `{"id": "<id da alocação/comodato>", "id_almox": "<receiving warehouse>"}`. Effect: write, stock only.
(n8n also lists an unmapped sibling `baixar_produto_outro_almox` without body.)

## Transfer with confirmation (`requisicao_devolucao_material`)
### `requisicao_devolucao_material_29200` — helper used at step 1 of the flow
`POST`. The collection names it "1. Retornar os almoxarifados do usuário" (return the user's warehouses) but its
example body is a copy of a `transf_almox_item` body (`id_patrimonio`, `id_produto`, `id_unidade`, `unidade_sigla`,
`qtde`, `fator_conversao`, `id_transf_almox`, `tipo_produto`). Treat its real contract as **uncertain**; to find a
user's warehouses use `almox_usuario` instead (see recipe). Do not call it as a write.
### `botaoAjax_29158` — send a transfer with confirmation for confirmation
`POST`, body `{"get_id": "<id requisicao_devolucao_material>"}`. Effect: write — status `1` Aberta → `2` Aguardando
Confirmação (inferred from the step name); the destination colaborador sees it to confirm.
### `botaoAjax_29160` — confirm a transfer with confirmation
`POST`, body `{"get_id": "<id>"}`. Effect: write — status → `3` Confirmada; stock moves to the destination
warehouse. **Must be executed as the destination colaborador** ("é necessário o colaborador de destino"): the API
user must be the IXC user linked to `id_funcionario_destino`, otherwise IXC refuses.
Also in n8n, unmapped: `requisicao_devolucao_material_29115`, `botaoAjax_27931` (resource
`transf_almox_patrimonio_wizard`, a patrimony transfer wizard). No bodies documented.

## Material requests
### `cancelar_requisicao_material` — cancel a material request
`PUT /cancelar_requisicao_material/<id_requisicao_material>`; the collection sends header `ixcsoft: listar` on it.
Body: `data_cancelamento` (`DD/MM/YYYY`), `id_mot_cancelamento` (→ `transf_mot_cancelamento`), `status` `C`,
`id_usuario_cancelamento` (→ `usuarios`), `tipo_cancelamento` `API` (default value). Effect: write, cancels.

## Purchasing buttons
| Endpoint | Method / body | Effect |
|---|---|---|
| `liberar_requisicao_compra` | `POST {"get_id": "<id requisicao_compra>"}` | write: approves a purchase requisition (`status_liberacao_compra` → `S`, inferred) |
| `requisicao_compra_cancelar` | `PUT /requisicao_compra_cancelar/<id>` `{"descricao_cancelamento": "<motivo>"}` | write: cancels a purchase requisition |
| `liberar_pedido` | `POST {"get_id": "<id pedido_compra>"}` | write: approves a purchase order (`status_liberado` → `S`, inferred) |
| `pedido_compra_cancelar` | `POST {"id": "<id>", "cancelamento_descricao": "<motivo>"}` | write: cancels a purchase order |
| `enviar_pedido_fornecedor` | `POST` (also documented as `GET`) `{"id": "<id pedido_compra>"}` | **external message**: e-mails the purchase order to the supplier. Confirm first. |
| `imprimir_pedido_compra` | `GET {"id": "<id>"}` | read: returns the printable purchase order (file/base64) |

## Sales buttons
### `validar_finalizar_saida` — validate and finalize a sale
`GET` (with body) `{"id_saida": "<id vd_saida>", "carteira_cobranca": "<id fn_carteira_cobranca>", "nfe": "S|N"}`.
Effect: **write with billing and fiscal impact** — closes the sale (`status` `F`), moves stock if `gera_estoque=S`,
generates receivables (`fn_areceber`, boletos/PIX in the given billing wallet) and, with `nfe=S`, issues the fiscal
document to SEFAZ/city hall (effects inferred from the button name and the `vd_saida` fields; the collection gives
only the body). Hard to undo (requires cancelling the invoice and receivables). Always confirm items,
values, wallet and `nfe` with the user first.
### `vd_saida_alterar` — reopen a sale
`PUT /vd_saida_alterar/<id_saida>`, body `{"status": "A", "aprova_desconto": "S|N", "previsao": "S|N|"}`
(`A`=Aberto, `F`=Fechado). Effect: write — reopens a finalized sale for editing; does not by itself cancel issued
invoices or receivables (inferred). Confirm first.
### `faturar_pedido_os` — invoice a sales order created from a service order
`GET` (with body) `{"get_id": "<id pedido_os>"}`. Effect: **write, billing** — turns the O.S. order into a sale
(`vd_saida`) / charge (inferred). Confirm first.
### Printing
| Endpoint | Body | Returns |
|---|---|---|
| `imprimir_venda` | `POST {"id": "<id vd_saida>"}` | sale receipt/document (file) |
| `imprimir_nota` | `POST {"id": "<id vd_saida>", "base64": "S"}` | the fiscal invoice (DANFE/NFS-e/NF 21-22) as base64 PDF |
| `vd_saida_25738` | `POST {"id": "<id vd_saida>", "base64": "S"}` | the sale printed with the installation's custom template (Imprimir modelo personalizado), base64 |
Read-only, but responses can be large; decode base64 to a file instead of printing it. Sending a document to the
end customer is a separate step and needs confirmation. Unmapped n8n `vd_saida` actions without documented body:
`vd_saida_24205`, `vd_saida_agrupamento`, `vd_saida_comodatos`; NF 21/22 print buttons `botao_rel_25740` /
`botao_rel_19314` (resource `rfn_md21`).

## Stock reports (`rcp_produtos_imprimir_*`)
`GET` with `ixcsoft: listar` and a filter body; **response is base64 (PDF)**, potentially heavy — always filter by
product, warehouse or branch. Details and body fields are in [administration → Reports](administration.md#reports).

---

[Stock and transfers](inventory-sales-stock.md) · [Products and purchasing](inventory-sales-products.md) · [Sales and fleet](inventory-sales-outbound.md) · [Inventory workflows](inventory-sales-recipes.md)
