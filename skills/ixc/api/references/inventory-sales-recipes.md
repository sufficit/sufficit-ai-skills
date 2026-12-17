# IXC inventory workflows

[Module index and precautions](inventory-sales.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Review stock movements and fiscal effects before submitting.

## Products held by a technician
1. `POST /usuarios` (listar) `qtype=usuarios.funcionario`, `query=<id funcionarios>`, `oper==` → keep `usuarios.id`.
   (If you only have the name, list `funcionarios` with `funcionarios.funcionario` `L` first.)
2. `POST /almox_usuario` (listar) `qtype=almox_usuario.id_usuario`, `query=<usuarios.id>` → collect `id_almox`
   (`padrao_usuario=S` marks the default one).
3. For each warehouse: `POST /estoque_produtos_almox_filial` (listar) `qtype=estoque_produtos_almox_filial.id_almox`,
   `query=<id_almox>`. Report `produto_descricao` + `saldo`; ignore `saldo` 0 unless asked.
4. Serialized units: `POST /patrimonio` (listar) filtered per the installation's warehouse field (inspect a record
   first) to list individual serials/MACs.

## Products of a contract
1. Read the contract (`cliente_contrato`, see [customers](customers.md)) → `id_vd_contrato` (sales plan).
2. Plan products: `vd_contratos_produtos` `qtype=vd_contratos_produtos.id_vd_contrato`, `query=<id_vd_contrato>`.
3. Contract-specific products: `vd_contratos_produtos` `qtype=vd_contratos_produtos.id_contrato`, `query=<id contrato>`.
4. Or in one call: `view_vd_contratos_produtos_gen` `qtype=view_vd_contratos_produtos_gen.cliente_contrato_id`.

## Immediate transfer between warehouses
1. Confirm source, destination, products, quantities (and serials) with the user.
2. `POST /transf_almox_top` (no listar header) `{id_almox_saida, id_filial, id_almox_entrada, id_filial_entrada, data, obs}` → `id`.
3. Per item: `POST /transf_almox_item` `{id_transf_almox: <id>, id_produto, id_unidade, unidade_sigla, qtde,
   fator_conversao, tipo_produto, id_patrimonio}`. Each insert moves the stock immediately; check `type` on each
   response and stop at the first error.

## Transfer with confirmation (technician → technician), in order
1. Find both sides: `usuarios`/`funcionarios` ids and their warehouses via `almox_usuario` (do not rely on
   `requisicao_devolucao_material_29200`).
2. `POST /requisicao_devolucao_material` `{id_funcionario, id_almox_origem, id_filial_origem, id_funcionario_destino,
   id_almox_destino, id_filial_destino, data: "DD/MM/YYYY", data_confirmacao: "", observacao, status: "1"}` → `id`.
3. Per item: `POST /itens_requisicao_devolucao_material` `{id_requisicao_devolucao_material: <id>, id_produto,
   id_unidade, qtd, fator_conversao, tipo_produto}`; add `id_patrimonio` for serialized items.
4. `POST /botaoAjax_29158 {"get_id": "<id>"}` → status `2` Aguardando Confirmação.
5. `POST /botaoAjax_29160 {"get_id": "<id>"}` **with the destination colaborador's API user** → status `3`
   Confirmada, stock moved. If the agent's credential is not the destination user, stop after step 4 and tell the
   user the receiver must confirm in IXC.
6. Verify: list `requisicao_devolucao_material` by id (status `3`) and the destination balance.

## Is product X in stock?
`produtos` `qtype=produtos.descricao`, `oper=L` → `id`; then `estoque_produtos_almox_filial`
`qtype=estoque_produtos_almox_filial.id_produto`, `query=<id>` → sum `saldo` per warehouse (only `almox_ativo=S`).
Check `estoque_min_max_almox` (`estoque_min_max.id_produto`) to flag items below `qtd_min`.

## Sale with invoice (write, billing — confirm every step)
1. `POST /vd_saida` with the required header fields (status starts `A`) → `id`.
2. `POST /vd_saida_produtos` per item with `id_saida=<id>`.
3. Re-read `vd_saida` and show the total to the user.
4. `GET /validar_finalizar_saida {id_saida, carteira_cobranca, nfe}` → receivables (`ids_areceber`) and, with `nfe=S`,
   the fiscal document.
5. `POST /imprimir_nota {"id": "<id>", "base64": "S"}` → save the PDF; boleto/PIX of the receivables: [financial](financial.md).

## Purchase flow
`requisicao_compra` (+ itens) → `liberar_requisicao_compra` → `pedido_compra` (+ itens) → `liberar_pedido` →
optional `enviar_pedido_fornecedor` (e-mails the supplier) → on delivery `entrada` (+ `movimento_produtos` with
`id_entrada`, `gera_estoque=S`) and `entrada_pedido` to link it to the order.

---

[Stock and transfers](inventory-sales-stock.md) · [Products and purchasing](inventory-sales-products.md) · [Sales and fleet](inventory-sales-outbound.md) · [Inventory and sales actions](inventory-sales-actions.md)
