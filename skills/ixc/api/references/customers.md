# IXC customers, contracts, CRM and customer-facing integrations

[IXC API](../SKILL.md) · [Request mechanics](requests.md) · [Safety rules](../SKILL.md#safety-rules)

| Reference | What to look up |
| --- | --- |
| [Customer details and identification](customers-record.md) | `cliente`, CPF/CNPJ, contact details and status codes |
| [Service contracts](customers-contracts.md) | `cliente_contrato`, access status, activation and billing fields |
| [Plans and contract products](customers-plans.md) | Sale plans, billing types, print models, add-ons and loaned equipment |
| [CRM, locations and integrations](customers-crm.md) | Files, cities, suppliers, leads, negotiations, TV/SVA and credit checks |
| [Customer and contract actions](customers-actions.md) | Activate, block, change a plan, download files, send messages and manage CRM or TV |
| [Customer workflows](customers-recipes.md) | Find customers and contracts, diagnose access and change contract status |

## Before using this module

This module covers customer records (`cliente`), service contracts (`cliente_contrato`) and their buttons (activation,
block/unblock, temporary release, cancellation, etc.), sale plans (`vd_contratos`), contract products, discounts and
add-ons, comodato equipment, CRM (leads, prospects, negotiations), suppliers and salespeople, location lookups,
TV/SVA logins, and the buttons that message the end customer (SMS, omnichannel, push). Use it to find a customer and
their contracts, or to change contract and access status. Shared mechanics (auth, `ixcsoft: listar`, search body,
`grid_param`, error shape) are in [request mechanics](requests.md); all pages use those rules.

Sources: official IXC Postman collection "API - IXC Provedor", the field catalog of the IXC wiki, and IXC's official
n8n node. Anything not stated in those sources is marked "(inferred)".

**Safety.** Every insert, update, delete and every "botão" here is a write in the customer's production ERP. Confirm
with the user before any write, and never delete unless the user explicitly asks. These markers flag the effects:
- **[ACCESS]** blocks, unblocks or changes the subscriber's internet access.
- **[MONEY]** creates, cancels or changes receivables (invoices) or prices.
- **[MESSAGES CUSTOMER]** sends something to the end customer.
- **[CANCELS]** is irreversible or hard to undo.

**Date format in this module.** The Postman insert and update examples send dates as `DD/MM/YYYY` (for example
`"data": "18/06/2024"`), and a contract record read back for a button shows `"data_ativacao": "28/09/2026"`.
Timestamps look like `2026-10-02 12:12:24`. For writes, use the format the same record has when you read it.
