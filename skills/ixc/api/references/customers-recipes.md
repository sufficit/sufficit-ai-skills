# IXC customer workflows

[Module index and precautions](customers.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check access changes, charges and messages to the customer.

1. **Identify the caller by CPF/CNPJ.** Strip the input to digits. Mask 11 digits as `000.000.000-00` and 14 digits
   as `00.000.000/0000-00`. List `cliente` with `qtype` `cliente.cnpj_cpf`, `oper` `=` and `rp` `1`. Check that
   `type` is not `error` and that `total` is greater than 0, then read `registros[0].id`, `razao`, `email` and
   `telefone_celular`.
2. **Identify the caller by phone.** Format the number as `(DD) 9XXXX-XXXX` (an 8-digit landline is
   `(DD) XXXX-XXXX`). List `cliente` with `cliente.telefone_celular` `=`, and if there is no match retry with
   `cliente.whatsapp` and `cliente.fone`. As a last resort use `L` with the last 8 digits. With several matches, ask
   for the CPF.
3. **Contract status for a customer.** List `cliente_contrato` by `id_cliente`. For each contract report
   `contrato`, `status` and `status_internet` using the code tables. For `D`, `I` or `N` add `obs_desistencia`,
   `obs_cancelamento` or `data_negativacao`. To get the plan name, look up `vd_contratos` by `id_vd_contrato`.
4. **"My internet is blocked."** Run recipe 3. If `status_internet` is `CA` or `FA`, list the open invoices
   ([financial](financial.md)) and send the boleto or PIX. If the customer asks for a release, use
   `desbloqueio_confianca` ([network](network.md)). Use `cliente_contrato_15464` only when an operator authorizes it.
   If `status_velocidade` is `R` after payment, `liberacao_reducao_contrato_29157` restores the speed. Confirm every
   step.
5. **New customer and contract.** Resolve `cidade` (and check its `uf`). Insert `cliente` with the required fields
   and get its `id`. Insert `cliente_contrato` with `id_cliente`, `id_vd_contrato`, the billing type, model, branch,
   document type, wallet and salesperson ids (list `vd_contratos`, `cliente_contrato_tipo` and
   `cliente_contrato_modelo` to choose them). Attach the products in `vd_contratos_produtos` if the plan does not add
   them. Activate with `cliente_contrato_ativar_cliente` only when the user says so (**[MONEY] [ACCESS]**).
6. **Cancel on request.** List the reason ids from `fn_areceber_mot_cancelamento`. Show the contract and its open
   invoices to the user, and get explicit confirmation. Call `desativar_cancelar_financeiro_nao_vencido` with the
   date, reason and note. Optionally add a `cliente_contrato_historico` entry.
7. **Message the customer.** Get `telefone_celular` from `cliente`. For SMS, get the gateway id from the user or the
   ISP config, then call `botaoAjax_22282` with `tipo_envio_mensagem` `sms`. For WhatsApp templates use `omnichannel`
   with `msg_omnichannel`. For app users, `botao_rel_26658`. Confirm the text first, and check `crm_sms_log` afterwards
   if delivery is in doubt.
8. **Equipment on loan.** List `cliente_contrato_comodato` with `grid_param` `movimento_produtos.status_comodato = E`
   plus the contract id. When the equipment comes back, `baixar_comodato_23069` returns it to a warehouse.

---

[Customer details and identification](customers-record.md) · [Service contracts](customers-contracts.md) · [Plans and contract products](customers-plans.md) · [CRM, locations and integrations](customers-crm.md) · [Customer and contract actions](customers-actions.md)
