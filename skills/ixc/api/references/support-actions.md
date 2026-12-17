# IXC ticket and service order actions

[Module index and precautions](support.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check the API user’s department and employee filters before interpreting results.

All are `POST` to `/<action>` with a JSON body and **no** `ixcsoft` header unless stated. `id_chamado` is the OS id
(`su_oss_chamado.id`). Common optional fields: `id_evento` (→ `su_oss_evento`), `id_resposta` (→
`su_oss_respostas`), `mensagem` (text recorded in the OS history), `data` (action date; empty = now, inferred),
`latitude` / `longitude` / `gps_time` (technician location, mobile app). Each action records an
`su_oss_chamado_mensagem` row and updates `su_oss_chamado.status` and the matching timestamp. Check the response
`type`; a refusal (wrong current status, missing wizard requirement, restricted user) comes back as HTTP 200
`type: error`.

## `gerar_protocolo_atendimento` — reserve a ticket protocol number
`POST /gerar_protocolo_atendimento`, empty body. Returns the next protocol for a ticket; put it in
`su_ticket.protocolo`. Response shape is not documented in the collection: log the raw response once and read the
number from it. Effect: write (consumes a sequence number, nothing else). Low risk.

## `gerar_protocolo_ordem_servico` — reserve an OS protocol number
`POST /gerar_protocolo_ordem_servico`, empty body. Same as above for `su_oss_chamado.protocolo`. Low risk.

## `su_mensagens` "Interagir" buttons — change ticket status with an interaction
`POST /su_mensagens` with `id_ticket`, `id_cliente`, `mensagem`, `mensagem_ticket`, `visibilidade_mensagens`,
`existe_pendencia_externa`, optional `id_resposta`, `id_evento_status`, `id_su_diagnostico`, and `su_status`:
`N` (Novo), `P` (Pendente), `EP` (Em progresso), `S` (Solucionado — closes), `C` (Cancelado — cancels).
Effect: write. `S`/`C` end the ticket; public interactions are visible to the end customer in the hotsite/app and
may notify them (inferred). Confirm text and status with the user.

## `su_transf_atendimento_26466` — transfer a ticket to another department ("Transferir atendimento")
`POST /su_transf_atendimento_26466`. Body: `id_atendimento` (ticket id, `su_ticket.id`), `data_transferencia`
(`DD/MM/AAAA hh:mm:ss`), `id_departamento_origem`, `id_departamento_destino` (both → `su_ticket_setor`),
`id_responsavel_tecnico` (→ `funcionarios`). Effect: write; changes the ticket's department/owner and adds a
`su_transf_atendimento` row. Medium risk (ticket leaves the current queue).

## `su_ticket_arquivos_28010` — download a ticket attachment ("Visualizar arquivo do atendimento")
`GET /su_ticket_arquivos_28010`, body `{ "id": "<su_ticket_arquivos.id>" }`. Effect: read (returns the file).

## `visualizar_arquivo_os` — download an OS attachment ("Visualizar arquivo da O.S")
`GET /visualizar_arquivo_os`, header `ixcsoft: listar`, body `{ "id": "<su_oss_chamado_arquivos.id>" }`. Read.

## `su_oss_chamado_analisar` — put an OS in analysis ("Analisar", status `AN`)
Body: `id_chamado`, `id_setor`, `id_tecnico`, `mensagem`, `data_inicio`, `data_final`, `status: "AN"`, `data`,
`id_evento`, location fields. Effect: write (status change). Low risk.

## `su_oss_chamado_alterar_setor` — forward an OS ("Encaminhar" / "Encaminhar (alterar setor)", status `EN`)
Body: `id_chamado`, `id_setor` (→ `empresa_setor`), `id_tecnico`, `id_assunto` (may change the subject),
`mensagem`, `status: "EN"`, `data`, `id_evento`, location. Effect: write; moves the OS to another sector and/or
technician (the technician gets it in their queue/app). Both Postman entries are the same call.

## `su_oss_chamado_32982` — technician assumes the OS ("Assumir", status `AS`, inferred)
`POST /su_oss_chamado_32982`, body `{ "id_chamado": "<id>" }` (the OS being assumed). The API user's employee
becomes the one handling it (inferred). Effect: write.

## `su_oss_chamado_reagendar` — schedule or reschedule ("Agendar" `AG` / "Reagendar" `RAG`)
Body: `id_chamado`, `data_agendamento`, `data_agendamento_final` (scheduled window; format not documented, use the
installation's `DD/MM/YYYY HH:MM:SS` convention, inferred), `id_resposta`, `mensagem`, `id_tecnico`, `id_equipe`
(→ `su_equipe`), `status` (`AG` for Agendar; Postman uses `RAG` for Reagendar), `data`, `id_evento`,
`id_compromisso` (agenda entry), location. Effect: write; fills `data_agenda` / `data_agenda_final`, books the
technician's agenda. The subject may reject overlapping times (`validar_choque_horarios_agendamento_os`). Tell the
user the customer will expect a visit in that window. IXC's n8n node also lists `su_oss_chamado_reagendar_28895`
(no parameters documented).

## `su_oss_chamado_reagendamento` — mark for rescheduling ("Marcar para reagendamento", status `RAG`)
Body: `id_chamado`, `id_resposta`, `mensagem`, `status: "RAG"` (Aguardando agendamento), `data`, `id_evento`,
`id_compromisso`, location, `id_setor` (sector that must reschedule), `id_tecnico`. Effect: write; clears the visit
from the current schedule (inferred) and returns the OS to the scheduling queue.

## `su_oss_chamado_mensagem` — record a message on the OS ("Registrar mensagem")
`POST /su_oss_chamado_mensagem`, fields from the [OS interaction table](support-orders.md) (`id_chamado`, `id_evento`, `mensagem`, `status`,
`tipo_cobranca`, `finaliza_processo`, optional `id_tecnico`, `id_equipe`, `data_inicio`, `data_final`,
`id_evento_status`, `id_proxima_tarefa`, location). With a different `status` it also moves the OS (e.g. `DS`
Deslocamento, which can SMS/WhatsApp the customer per the subject; inferred — no dedicated `DS` action exists in
the collection). Keep `tipo_cobranca: "NENHUM"` unless the user asked to charge. Effect: write.

## `su_oss_chamado_executar` — start execution ("Executar", status `EX`)
Body: `id_chamado`, `data_inicio`, `data_final`, `id_resposta`, `mensagem`, `id_tecnico`, `id_equipe`,
`gera_comissao`, `status: "EX"`, `data`, `id_evento`, `id_su_diagnostico`, `justificativa_sla_atrasado`,
`id_evento_status`, location, and the workflow fields (below). Effect: write.

## `su_oss_chamado_fechar` — finish the OS ("Finalizar" / "Finalizar com tarefa", status `F`)
Body, OS part: `id_chamado`, `data_inicio`, `data_final`, `id_resposta`, `mensagem`, `id_tecnico`, `id_equipe`,
`gera_comissao` / `gera_comissao_aux` (`S`/`N`, technician commission), `status: "F"`, `data`, `id_evento`,
`id_su_diagnostico` (required when the subject demands a diagnosis), `justificativa_sla_atrasado` (when past SLA),
location (required when the subject demands it).
Workflow part (must match `wfl_tarefa` of the OS's process; leave empty for OS without process): `id_processo`,
`id_tarefa_atual`, `eh_tarefa_decisao` (current task is a decision), `sequencia_atual`, `proxima_sequencia_forcada`,
`finaliza_processo_aux`, `id_evento_status`, `id_proxima_tarefa`, `id_proxima_tarefa_aux`.
Effect: write, **hard to undo** (only `su_oss_chamado_reabrir`). Can trigger workflow interactions (e-mail/SMS to
the customer, contract activation via `wfl_interacoes.ativa_contrato`), commission, invoicing of OS products and
services (`fat_somente_finalizada`) and the satisfaction survey. Fails if the subject's wizard requirements (photos,
comodato, products, team, diagnosis, location, signature) are not met — run the wizard recipe first. IXC's n8n
node also exposes `su_oss_chamado_fechar_wiz_29956`, `enviar_wifi_acs`, `sincronizar_dispositivo_acs` (wizard
close / ACS Wi-Fi push / device sync; parameters undocumented, do not call blind).

## `su_oss_chamado_reabrir` — reopen a finished OS ("Reabrir", status `A`)
Two shapes in the collection, both with header **`ixcsoft: listar`**:
- `POST /su_oss_chamado_reabrir`, body `{ "id_chamado": "<id>", "status": "A", "mensagem": "<reason>",
  "id_operador": "", "data": "", "id_evento": "", "id": "", "id_tecnico": "" }`.
- `POST /su_oss_chamado_reabrir/<id_chamado>`, body with `"id": "<id>"` instead of `id_chamado`.
Required: OS id, `status` must be `A`, `mensagem`. Effect: write; reopens SLA and the technician queue.

## Print and e-mail
| Endpoint | What it does | Body | Effect |
|---|---|---|---|
| `GET /imprimir_jato_laser_os` | print the OS, standard inkjet/laser model ("Jato de Tinta/Laser") | `{ "id": "<OS id>" }` | read (returns printable document; may set `impresso=S`, inferred) |
| `GET /imprimir_jato_tinta_com_historico` | print the OS with its history | `{ "id": "<OS id>" }` | read |
| `GET /su_oss_chamado_22873` | print with the subject's custom model ("Do modelo de OS", `su_oss_modelo_impressao`) | `{ "id": "<OS id>" }` | read |
| `GET /botao_rel_23367` | **e-mail the OS to the technician** ("Enviar e-mail ao técnico") | `{ "id": "<OS id>" }` | sends an e-mail; confirm first |

Other OS/ticket endpoints listed only in IXC's n8n node, with no documented parameters (do not call without
testing on a non-production record): `botao_ajax_30002`, `botao_rel_30001` (OS); `su_ticket_26468`,
`su_ticket_26885`, `su_ticket_26886`, `su_mensagens_cliente`, `buscar_endereco_completo_26307` (ticket);
`su_transf_atendimento_26521`; `retornar_deptos_contrato`, `retornar_deptos_usuario`, `retornar_usuarios_depto`
(department lookups, read); `su_oss_mov_comodato_wiz_novo`, `baixar_comodato_23441` (comodato return — stock);
`su_oss_chamado_transf_automatica_29446` / `_29447` (automatic stock transfer).

---

[Support tickets](support-tickets.md) · [Service orders](support-orders.md) · [Subjects and departments](support-workflow.md) · [Support workflows](support-recipes.md)
