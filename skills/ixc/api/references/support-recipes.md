# IXC support workflows

[Module index and precautions](support.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check the API user’s department and employee filters before interpreting results.

## Customer support history
1. Find the customer (`cliente`, see [customers](customers.md)) → `id_cliente`.
2. `su_ticket` list by `su_ticket.id_cliente`, sort `su_ticket.data_criacao desc`, `rp` 10–20; read `id`,
   `su_status`, `data_criacao`, `titulo`, `menssagem`, `protocolo`.
3. Details of one ticket: `su_mensagens` by `su_mensagens.id_ticket`; transfers: `su_transf_atendimento`.
4. Service orders: `su_oss_chamado` by `su_oss_chamado.id_cliente`, sort `id desc`; history via
   `su_oss_chamado_mensagem` by `id_chamado`. Translate status codes for the user (`F` = finished, `AG` = scheduled
   with `data_agenda`).

## Open a ticket (write, confirm first)
1. Pick the department: `su_ticket_setor` list, `ativo=S`. Pick the subject: `su_oss_assunto` with `ativo=S` and
   `finalidade` `AT` or `AM`.
2. Optional: `id_contrato` / `id_login` / `id_filial` from the customer's contract and login.
3. `POST /gerar_protocolo_atendimento` → protocol.
4. `POST /su_ticket` with the [minimal ticket insert](support-tickets.md) (`tipo C`, `prioridade M`, `su_status N`, `menssagem`
   double s). Check `type: success`, keep `id`, give the user the protocol.

## Open an OS (write, confirm first)
1. Subject: `su_oss_assunto` with `finalidade` `OS`/`AM`, `ativo=S`; note `setor_su_oss_chamado`,
   `contrato_obrigatorio`, `login_obrigatorio`, `permite_abrir_cliente_atraso`.
2. Sector: the subject's `setor_su_oss_chamado` or an `empresa_setor` chosen by the user (required).
3. Contract (`id_contrato_kit`) and login if the subject demands them; `id_filial` (required).
4. `POST /gerar_protocolo_ordem_servico` (optional) → `protocolo`.
5. `POST /su_oss_chamado` with the [minimal OS insert](support-orders.md) (`status A`, `origem_endereco M` or `C`/`L`/`CC`).
   An "arrears" or "duplicate OS" error comes from subject / `wfl_parametro_oss` rules; relay it.

## Move an OS through its life cycle
`A` → `su_oss_chamado_analisar` (`AN`) → `su_oss_chamado_alterar_setor` (`EN`, to sector/technician) →
`su_oss_chamado_32982` (`AS`, assume) → `su_oss_chamado_reagendar` (`AG`, schedule) → `su_oss_chamado_mensagem`
with `DS` (on the way, inferred) → `su_oss_chamado_executar` (`EX`) → wizard → `su_oss_chamado_fechar` (`F`).
Not every installation uses every step; IXC accepts skipping (e.g. `A` → `AG` → `F`) unless a workflow process
enforces the order. Can't make the visit: `su_oss_chamado_reagendamento` (`RAG`). Wrongly closed:
`su_oss_chamado_reabrir`.

## Finish an OS through the wizard (ordered; writes, confirm values and charges first)
Order follows the subject's wizard tabs (`wiz_comodato`, `wiz_produtos`, `wiz_localizacao`, `wiz_arquivos`,
`wiz_servico`, `wiz_resumo_os`); the API does not enforce the order, `su_oss_chamado_fechar` only checks the
result (inferred).
1. Read the OS (`su_oss_chamado` by `id`) and its subject (`su_oss_assunto` by `id_assunto`): note
   `exige_fotos_finalizacao_os`/`quantidade_fotos_finalizacao_os`, `exige_comodato_finalizar_os`/
   `quantidade_equipamentos`, `exige_produto_finalizar_os`/`quantidade_produtos`,
   `diagnostico_obrigatorio_finalizacao_os`, `equipe_obrigatoria_finalizacao_os`, `localizacao_obrigatoria_*`,
   `wiz_assinatura_obrig`.
2. Comodato equipment: `POST /su_oss_mov_comodato_wiz` per device (`id_oss_chamado`, `id_contrato`, `id_produto`
   or `id_patrimonio` + `patrimonio` + `numero_patrimonial` + `mac`, `id_almox`, `filial_id`, `data` DD/MM/YYYY,
   unit fields, `status_comodato: "E"`). Verify with the `su_oss_mov_comodato_wiz` listing.
3. Products consumed: `POST /su_oss_mov_produto` per item (warehouse, quantity, value). Values may be billed.
4. Services charged: `POST /su_oss_mov_servico_wiz` per service (only if the user confirmed the charge).
5. Photos/files: `POST /su_oss_chamado_arquivos_wiz` (form-data `id_oss_chamado`, `descricao`, `local_arquivo`,
   `classificacao_arquivo`), as many as `quantidade_fotos_finalizacao_os`; check with the `_wiz` listing
   (`qtype: su_oss_chamado_arquivos.id_oss_chamado`).
6. Logins affected (maintenance OS only): `su_oss_chamado_regiao_manutencao_radusuarios`.
7. `POST /su_oss_chamado_fechar` with `status: "F"`, `mensagem`, `id_tecnico`, `id_equipe`, `id_su_diagnostico`,
   `data_inicio`/`data_final`, location, and the workflow fields if the OS has `id_wfl_tarefa`
   (read `wfl_tarefa` by `id_processo` to fill `id_tarefa_atual`, `sequencia_atual`, `id_proxima_tarefa`).
8. Confirm with `su_oss_chamado` by `id` that `status = F` and `data_fechamento` is set.

## Transfer a ticket to another department
1. `su_ticket` by `id` → current `id_ticket_setor`.
2. Destination from `su_ticket_setor`; optional responsible employee from `funcionarios`.
3. `POST /su_transf_atendimento_26466` with origin, destination, `data_transferencia` `DD/MM/AAAA hh:mm:ss`.
4. Optionally add a `su_mensagens` interaction explaining the transfer.

---

[Support tickets](support-tickets.md) · [Service orders](support-orders.md) · [Subjects and departments](support-workflow.md) · [Ticket and service order actions](support-actions.md)
