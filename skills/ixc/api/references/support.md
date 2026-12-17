# IXC support (atendimentos and ordens de serviço)

[IXC API](../SKILL.md) · [Request mechanics](requests.md) · [Safety rules](../SKILL.md#safety-rules)

| Reference | What to look up |
| --- | --- |
| [Support tickets](support-tickets.md) | `su_ticket`, messages, transfers and attachments |
| [Service orders](support-orders.md) | `su_oss_chamado`, interactions, equipment, products and services |
| [Subjects and departments](support-workflow.md) | Subjects, sectors, teams, events and workflow configuration |
| [Ticket and service order actions](support-actions.md) | Protocols, assignment, scheduling, execution, closing and reopening |
| [Support workflows](support-recipes.md) | Review history, open and transfer tickets, process an order and finish the wizard |

## Before using this module

Tickets (`su_ticket`, "Atendimento"), their interactions, files and transfers; service orders (`su_oss_chamado`,
"Ordem de serviço") with every workflow button, the finishing wizard (products, comodato, services, files), the
support registries (subjects, departments, sectors, teams, events, canned answers, diagnostics, print models) and
the workflow engine (`wfl_*`). Use this module to read a customer's support history, open a ticket or OS, or move an
OS through its life cycle. Request shapes, auth, `ixcsoft: listar`, `grid_param` and error handling are in
[request mechanics](requests.md); customers, contracts and logins are in [customers](customers.md); stock,
products and comodato equipment in [inventory and sales](inventory-sales.md); users and permissions in
[administration](administration.md).

Before working with OS: the IXC wiki recommends removing the **"Filtrar setor"** and **"Filtrar funcionário"**
restrictions from the API user (Configurações → Usuários). With them on, listings silently return only the OS of
the user's own sector/employee and actions on other OS fail.

Every write here is visible to the ISP's support staff, and several actions notify the technician or the end
customer, move stock or create billable items. Confirm with the user before any insert, update or action; never
delete without an explicit request for that exact record.
