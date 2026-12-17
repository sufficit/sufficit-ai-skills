# IXC subjects and departments

[Module index and precautions](support.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check the API user’s department and employee filters before interpreting results.

## `su_oss_assunto` — subjects for tickets and OS (Assunto)
Operations: list / insert / update / delete. Read it to pick `id_assunto` and to know what finishing an OS will
demand. Insert requires `assunto`, `ativo`, `layout_impressao`, `numero_de_vias`, `exige_comodato_finalizar_os`,
`exige_produto_finalizar_os`, `tipo_comissao` (plus `quantidade_equipamentos` / `quantidade_produtos` when the
matching `exige_*` is `S`); the catalog also marks `considerar_sla` and `metas_horas_abertura_ticket` required.

| Field | Meaning | Values / notes |
|---|---|---|
| `assunto` | subject name | **REQ**, max 100 |
| `ativo` | active | `S`/`N` |
| `tipo` | applies to | `C`=Cliente, `E`=Estrutura, `A`=Ambos (default) |
| `finalidade` | used by | `OS`=Ordem de serviço, `AT`=Atendimento, `AM`=Ambos (default). Filter on it when picking a subject |
| `endereco_padrao` | default address source | `C`, `L` (default), `CC`, `M`, `E` |
| `prioridade_padrao` | default priority | `B`, `N` (default), `A`, `C` |
| `setor_su_oss_chamado` | default OS sector | → `empresa_setor` |
| `id_processo`, `obrigar_processo_atendimento` | workflow process / force it | → `wfl_processo`; `S`/`N` |
| `contrato_obrigatorio`, `login_obrigatorio` | contract / login required on the OS | `S`/`N` |
| `permite_abrir_cliente_atraso` | allow OS for customers in arrears | `S`, `N`, `P`=Padrão |
| `id_resposta_padrao`, `id_resposta_padrao_finalizacao` | default answers (open / close) | → `su_oss_respostas` |
| `exige_fotos_finalizacao_os` + `quantidade_fotos_finalizacao_os` | photos required to finish | `S`/`N`, count |
| `exige_comodato_finalizar_os` + `quantidade_equipamentos` | comodato required to finish | |
| `exige_produto_finalizar_os` + `quantidade_produtos` | products required to finish | |
| `diagnostico_obrigatorio_finalizacao_os`, `equipe_obrigatoria_finalizacao_os` | diagnosis / team required to finish | |
| `localizacao_obrigatoria_cliente_finalizacao_os`, `localizacao_obrigatoria_login_finalizacao_os` | location required to finish | |
| `wiz_comodato`, `wiz_produtos`, `wiz_mensalidade`, `wiz_autorizar_ONU`, `wiz_localizacao`, `wiz_arquivos`, `wiz_resumo_os`, `wiz_servico` | finishing-wizard tabs | `M`=Mostrar, `E`=Esconder |
| `wiz_assinatura_obrig`, `habilita_assinatura_cliente`, `integracao_assinatura_digital` | signature | |
| `considerar_sla` | SLA counted from | `AB`=Abertura (default), `AG`=Agendamento |
| `meta_horas_abertura`, `meta_horas_agendamento`, `metas_horas_abertura_ticket` | SLA hours | default `72.0` |
| `sla_apenas_dias_uteis` | business days only | `S`, `N`, `P`=Padrão |
| `validar_choque_horarios_agendamento_os` | block overlapping schedules | `S`/`N` |
| `tipo_comissao`, `valor_comissao` | commission | `F`=Fixa, `H`=Por hora |
| `id_tipo_doc_*`, `id_cond_pag_*`, `fat_somente_finalizada`, `tipo_cobranca` (default `NENHUM`), `id_vendedor_faturamento` | how OS products/services/comodato are invoiced | `fat_somente_finalizada=S` invoices only finished OS |
| `layout_impressao` | built-in print layout | `1`=Assistência Internet Rádio, `2`=Assistência Fibra, `3`=Instalação Rádio, `4`=Instalação Fibra, `5`=Serviço de Manutenção, `6`=Chamado Técnico, `7`=OS simples, `8`=OS Simples Modelo 2, `9`=Assistência Modelo 2, `10`=OS Instalação Modelo 2, `11`=Instalação Rádio Modelo 2, `12`=OS fibra |
| `su_oss_modelo_impressao`, `numero_de_vias`, `modelo_email` | custom print model, copies, e-mail model | → `su_oss_modelo_impressao` |
| `mostra_hotsite`, `mostrar_no_service` | visible in hotsite / Service app | |
| `wiz_service_mobile_enviar_sms_deslocamento` | notify customer when technician is on the way | `N`=Não notificar, `S`=Por SMS (default), `O`=WhatsApp (Opa Suite) — **messages the end customer** on `DS` |
| `id_checklist`, `id_feedback`, `mostrar_checklist_analise_risco` (`i`/`F`/`N`) | checklist, satisfaction survey, risk checklist | |

## `su_ticket_setor` — ticket departments (Departamento do atendimento)
Operations: list / insert / update / delete. Source of `su_ticket.id_ticket_setor` and of
`su_transf_atendimento_26466` department ids. In the Postman collection it sits under "Folha de pagamento →
Cadastros → Departamentos". Fields: `setor` (**REQ**, name), `ordem` (**REQ**, sort, default 10), `ativo`
(**REQ** in Postman, `S`/`N`), `email`, `presta_atendimento` (provides support), `mostra_hotsite`,
`exige_vinculo_produto` (checkboxes, default `S`).

## `empresa_setor` — company sectors (Setor)
Operations: list / insert / update / delete. Source of `su_oss_chamado.setor`, `su_diagnostico.id_setor`,
`su_oss_respostas.setor`, `su_oss_assunto.setor_su_oss_chamado`. Fields: `setor` (**REQ**), `ativo` (**REQ**,
`S`/`N`), `id_depto` (→ `su_ticket_setor`, the department this sector belongs to), `cor`, `recebe_telegram_setor`
(default `N`), `token_bot_telegram_setor`, `empresa_setor_chatid_telegram` (Telegram notification of the sector;
the bot token is a secret, never echo it).

## Other registries

| Table | Purpose (UI label) | Operations | Key fields |
|---|---|---|---|
| `su_diagnostico` | diagnoses for tickets/OS (Diagnóstico de suporte) | list / insert / update / delete | `descricao` **REQ** (max 150), `ativo` **REQ** `S`/`N`, `id_setor` → `empresa_setor` |
| `su_equipe` | technician teams (Equipe) | list / insert / update / delete | `descricao` **REQ** (max 100), `ativo` `S`/`N` |
| `funcionarios_equipes` | team members (Colaboradores da Equipe) | list / insert / update / delete | all required: `id_equipe` → `su_equipe`, `id_funcionario` → `funcionarios`, `percentual_comissao` (e.g. `1.0`) |
| `su_oss_evento` | OS event types (Cadastro de eventos) | list / insert / update / delete | `descricao` **REQ**. Source of `id_evento` in OS actions/messages |
| `su_oss_respostas` | canned answers (Resposta) | list / insert / update / delete | `titulo` **REQ**, `resposta` **REQ**, `ativo` **REQ**, `su_status` **REQ** (ticket status it applies: `N`, `P`, `EP` default, `S`, `C`), `interacao_pendente` **REQ** (`E`, `I` default, `N`, `A`), `setor` → `empresa_setor`, `id_evento_status_processo` → `su_evento_status` |
| `su_oss_modelo_impressao` | custom OS print models (OS modelos) | list / insert / update / delete | both required: `nome` (max 150), `texto` (HTML template); `os_teste_impressao` → `su_oss_chamado` |

## Workflow (`wfl_*`, Configurações → Processos)

| Table | Purpose | Operations | Key fields |
|---|---|---|---|
| `wfl_processo` | workflow process (Processo) | list / insert / update / delete | **REQ**: `id_depto` (→ `su_ticket_setor`, inferred), `descricao`, `ativo` `S`/`N`; `ultima_atualizacao`, `operador_ultima_atualizacao` |
| `wfl_tarefa` | process task (Tarefa) | list (`qtype: wfl_tarefa.id_processo`, sort `wfl_tarefa.id asc`) / insert / update / delete | **REQ**: `id_processo`, `id_setor`, `descricao`, `sequencia`, `id_proxima_tarefa`. Others: `prazo_minutos`, `ativo`, `permite_finalizar` `S`/`N`, `finaliza_processo` `S`/`N`, `gera_comissao` (example `ROS`, codes undocumented), `origem_prioridade_os` (example `OS`), `decisao` `S`/`N` (decision task), `obrigatorio` `S`/`N`, `id_tarefa_anterior` |
| `wfl_interacoes` | automatic interactions fired by a task (Interação) | list (`qtype: wfl_interacoes.id_tarefa`) / insert / update / delete | `id_tarefa`, `id_wfl_param_os`, `id_email`, `id_sms`, `su_status_evento`, `ativa_contrato` `S`/`N` (**activates the contract**), `destinatario_email` (example `C`), `email_destino`, `dispara_proxima` `S`/`N`, `gatilho` (example `Conclusao`), `ativo`. Postman sends insert/edit to `/wfl_tarefa` — a collection error; use `/wfl_interacoes` (inferred) |
| `wfl_parametro_oss` | OS auto-open configuration (Configurações ordem de serviço) | list / insert / update / delete | `descricao`, `id_assunto` → `su_oss_assunto`, `id_setor`, `id_tecnico`, `prioridade` (example `N`), `processo` (example `NE`, codes undocumented), `id_wfl_processo`, duplicate rules `abre_duplicada_cliente`, `abre_duplicada_contrato`, `abre_duplicada_areceber`, `considera_contrato_inativo`, `considera_contrato_negativado`, `considera_finalizada` (`S`/`N`). Postman shows an `IXC_Session` cookie on this request; it is a browser artifact, use normal Basic auth |

Workflow registries change how every future ticket/OS behaves (emails, SMS, contract activation). Treat any
write to them as an admin change and get explicit confirmation.

---

[Support tickets](support-tickets.md) · [Service orders](support-orders.md) · [Ticket and service order actions](support-actions.md) · [Support workflows](support-recipes.md)
