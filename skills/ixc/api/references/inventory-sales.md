# IXC inventory, purchasing and sales

[IXC API](../SKILL.md) · [Request mechanics](requests.md) · [Safety rules](../SKILL.md#safety-rules)

| Reference | What to look up |
| --- | --- |
| [Stock and transfers](inventory-sales-stock.md) | Warehouses, assets, transfers and material requests |
| [Products and purchasing](inventory-sales-products.md) | Product records, inbound invoices and purchase orders |
| [Sales and fleet](inventory-sales-outbound.md) | Outbound invoices, contract products and fleet records |
| [Inventory and sales actions](inventory-sales-actions.md) | Transfer confirmation, assets, material requests, purchasing, sales and stock reports |
| [Inventory workflows](inventory-sales-recipes.md) | Check stock, locate products, transfer goods, sell or purchase |

## Before using this module

Stock (almoxarifados, balances, transfers, material requests, patrimony), product catalog, purchasing
(requisição → pedido → compra/entrada), sales and invoices (vd_saida), fleet, and the "products of a technician /
of a contract" flows. Use it for "what equipment does technician X hold", "is product Y in stock", "issue/print the
sale invoice", "move a router to another warehouse". Shared mechanics (auth, `ixcsoft: listar`, search body,
errors) are in [request mechanics](requests.md); contracts and plans are in [customers](customers.md), receivables
in [financial](financial.md), service orders in [support](support.md).

Notes for this module:
- Insert/update examples in the official collection send dates as `DD/MM/YYYY` (UI format), e.g. `"data": "20/06/2024"`;
  listings return `YYYY-MM-DD`. Send the format the examples show for each table.
- Quantities and conversion factors are decimals with many places (`"qtde": "1.00000"`, `"fator_conversao": "1.000000000"`).
- Several listings use a **different table prefix** in `qtype` than the endpoint name (marked "prefix" in the tables), e.g.
  `vd_saida_produtos` filters on `movimento_produtos.*`, `vd_pedido_venda` on `pedido.*`,
  `estoque_min_max_almox` on `estoque_min_max.*`. Use the prefix shown, not the endpoint name.
- Most writes here move stock or create fiscal/financial documents. Confirm every write with the user; never delete
  without an explicit request for that record.
