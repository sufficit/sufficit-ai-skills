# IXC service orders

[Module index and precautions](support.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check the API user’s department and employee filters before interpreting results.

## `su_oss_chamado` — service order (Ordem de serviço, OS)
Operations: list / insert / update (`PUT /su_oss_chamado/<id>`, full record) / delete. `tipo=C` for customer OS,
`tipo=E` for the ISP's own structure. After insert, move the OS with the [service order actions](support-actions.md); do not edit
`status` directly.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | OS id | autoincrement |
| `tipo` | OS kind | **REQ** (Postman). `C`=Cliente (default), `E`=Estrutura própria (then `id_estrutura` and `origem_endereco_estrutura` required) |
| `id_assunto` | subject | **REQ**, → `su_oss_assunto`. The subject drives SLA, default answer, print layout and what the finishing wizard demands |
| `id_cliente` | customer | → `cliente`; required for `tipo=C` |
| `id_filial` | branch | **REQ**, → `filial` |
| `id_login` | login | → `radusuarios` |
| `id_contrato_kit` | contract | → `cliente_contrato` (the contract field is named `id_contrato_kit`, not `id_contrato`) |
| `id_ticket` | originating ticket | → `su_ticket`, read-only |
| `protocolo` | protocol | max 20; `gerar_protocolo_ordem_servico` |
| `origem_endereco` | address source | **REQ**. `C`=Cliente, `L`=Login, `CC`=Contrato, `M`=Manual (default) |
| `origem_endereco_estrutura` | address source for `tipo=E` | `E`=Estrutura (default), `M`=Manual |
| `prioridade` | priority | **REQ**. `B`=Baixa, `N`=Normal (default), `A`=Alta, `C`=Crítica. The Postman example sends `"1"`; use the catalog letters |
| `melhor_horario_agenda` | preferred period | `M`=Manhã, `T`=Tarde, `N`=Noite, `Q`=Qualquer (default) |
| `setor` | sector responsible | **REQ**, → **`empresa_setor`** (not `su_ticket_setor`) |
| `id_tecnico` | technician | → `funcionarios` |
| `mensagem` | OS description | max 10000 (single s) |
| `mensagem_resposta` | closing answer text | max 400 |
| `status` | OS status | **REQ**. `A`=Aberta, `AN`=Análise, `EN`=Encaminhada, `AS`=Assumida, `AG`=Agendada, `DS`=Deslocamento, `EX`=Execução, `F`=Finalizada, `RAG`=Aguardando agendamento. Insert with `A` |
| `id_su_diagnostico` | diagnosis | → `su_diagnostico` |
| `id_wfl_param_os`, `id_wfl_tarefa` | workflow config / current task | → `wfl_parametro_oss`, `wfl_tarefa` |
| `origem_os_aberta` | why it was opened | `M`=Manual, `P`=Processo, `CRM`=Cobrança, `CC`=Cancelamento de contrato |
| `origem_cadastro` | record origin | `P`, `SV` (Service mobile app, inferred) |
| `status_conexao` | login online? | `S`=Online, `N`=Offline (computed) |
| `status_assinatura` | customer signature | `A`=Pendente (default), `F`=Assinada |
| `status_pesquisa_satisfacao` | satisfaction survey | `1`=Enviado, `2`=Respondida, `3`=Expirada |
| `gera_comissao` | generates technician commission | `S` (default) / `N` |
| `liberado` | released | `1`=Sim (default), `2`=Não |
| `impresso` | printed | `S` / `N` (default) |
| `id_atendente` | attendant | REQ in the catalog, filled by IXC from the API user |
| `data_abertura`, `data_inicio`, `data_hora_analise`, `data_hora_encaminhado`, `data_hora_assumido`, `data_hora_execucao`, `data_final`, `data_fechamento` | life-cycle timestamps | read-only, set by the actions |
| `data_agenda`, `data_agenda_final` | scheduled window | read-only; set by `su_oss_chamado_reagendar` |
| `data_reservada`, `data_prazo_limite`, `data_prev_final`, `data_reagendar` | reserved date, deadline, expected end, reschedule date | |
| `id_cidade`, `bairro`, `endereco`, `complemento`, `referencia`, `id_condominio`, `bloco`, `apartamento`, `latitude`, `longitude` | service address (manual origin) | |
| `regiao_manutencao`, `ids_login_regiao_manutencao` | maintenance region / affected logins | see `su_oss_chamado_regiao_manutencao_radusuarios` |
| `status_sla`, `justificativa_sla_atrasado` | SLA status / late justification | |
| `valor_total`, `valor_outras_despesas`, `valor_unit_comissao`, `valor_total_comissao` | totals and commission | money |

List a customer's OS: `qtype: su_oss_chamado.id_cliente`, `oper: =`, sort `su_oss_chamado.id desc`; open ones:
`grid_param` `[{"TB":"su_oss_chamado.status","OP":"!=","P":"F"}]`.

Minimal customer OS insert (write; appears in the technicians' queue and may notify them):
```json
{ "tipo": "C", "id_assunto": "<id_su_oss_assunto>", "id_cliente": "<id_cliente>", "id_filial": "<id_filial>",
  "id_contrato_kit": "<id_cliente_contrato>", "id_login": "<id_radusuarios>", "origem_endereco": "M",
  "prioridade": "N", "melhor_horario_agenda": "Q", "setor": "<id_empresa_setor>", "mensagem": "<description>",
  "status": "A", "protocolo": "<from gerar_protocolo_ordem_servico>" }
```
With `origem_endereco` `C`/`L`/`CC` IXC copies the address from customer/login/contract; with `M` send the
address fields if the technician needs them.

## `su_oss_chamado_mensagem` — OS interactions / history (Mensagens OS)
Operations: list (`qtype: su_oss_chamado_mensagem.id_chamado`) / insert / update / delete. Also the "Registrar
mensagem" action (same endpoint, see [support actions](support-actions.md)).

| Field | Meaning | Values / notes |
|---|---|---|
| `id_chamado` | OS | **REQ**, → `su_oss_chamado` |
| `id_evento` | event | **REQ**, → `su_oss_evento` |
| `mensagem` | text | **REQ** |
| `status` | OS status recorded with the message | **REQ**; OS status codes (`A`, `AN`, …) |
| `tipo_cobranca` | charge type of the interaction | **REQ**; Postman `NENHUM` (no charge). Other values undocumented; anything else may bill the customer (inferred) |
| `finaliza_processo` | ends the workflow process | **REQ**, `S`/`N` |
| `id_resposta` | canned answer | → `su_oss_respostas` |
| `id_tecnico`, `id_equipe` | technician / team | → `funcionarios`, `su_equipe` |
| `data_inicio`, `data_final`, `data` | work window / date | |
| `id_evento_status`, `id_proxima_tarefa` | complementary status / next workflow task | |
| `latitude`, `longitude`, `gps_time` | technician location | |

## `su_oss_chamado_arquivos` — OS attachments (Arquivos)
Operations: list (`qtype: su_oss_chamado_arquivos.id_oss_chamado`) / insert / delete. Insert is **multipart
form-data**: `descricao`, `local_arquivo` (file), `id_oss_chamado`, `classificacao_arquivo`. View with
`visualizar_arquivo_os`. The wizard variant is `su_oss_chamado_arquivos_wiz` (same fields).

## `su_oss_mov_produto` — products and assets used on the OS (Produtos)
Operations: list / insert / update / delete. Stock movement attached to an OS. The **search prefix is
`movimento_produtos`**, not the endpoint name: `qtype: movimento_produtos.id_oss_chamado`. Product lines:
`grid_param` on `movimento_produtos.id_produto >= 1`; asset (patrimônio) lines: `movimento_produtos.id_patrimonio >= 1`.

| Field | Meaning | Values / notes |
|---|---|---|
| `id_oss_chamado` | OS | **REQ** |
| `id_produto` | product | **REQ**, → `produtos` |
| `id_patrimonio`, `numero_patrimonial`, `patrimonio` | asset id / asset tag | **REQ** for asset lines |
| `data` | movement date | **REQ**, format **`DD/MM/YYYY`** in Postman (not ISO) |
| `id_unidade`, `unidade_sigla`, `fator_conversao` | unit, unit symbol (`UND`), conversion factor | **REQ** |
| `id_almox` | warehouse the item leaves | **REQ**, → `almox` |
| `qtde_saida` | quantity | **REQ** |
| `valor_unitario`, `valor_total` | unit / total price | **REQ**, money; may end up billed to the customer (see risk) |
| `pdesconto`, `vdesconto`, `pcomissao` | discount %, discount value, commission % | |
| `id_classificacao_tributaria` | tax classification | **REQ**, → `cnf_classificacao_tributaria` |
| `tipo` | product kind | **REQ**. `C`=Comércio, `S`=Serviço, `F`=Fabricação, `M`=Matéria prima, `P`=Patrimônio, `O`=Consumo |
| `estoque` | controls stock | **REQ**, `S`/`N` |
| `numero_serie`, `garantia_oss`, `id_terceiro_oss`, `id_su_oss_kit_equipamento`, `id_pedido_os`, `id_saida` | serial, warranty, third party, kit, sale order, stock exit | |

Risk: moves stock out of the warehouse; depending on the subject (`su_oss_assunto.id_tipo_doc_pedido`,
`id_cond_pag_produto`, `fat_somente_finalizada`) items become an OS sale order (`pedido_os` / `vd_saida_fat_os`)
billed to the customer (inferred from the subject fields).

## `su_oss_mov_comodato_wiz` — equipment lent to the customer through the OS (Comodato)
Operations: list / insert / update / delete. Same `movimento_produtos` prefix; listing filters
`movimento_produtos.status_comodato = E`. Fields as `su_oss_mov_produto` plus: `id_contrato` (**REQ**, contract
receiving the equipment), `filial_id` (**REQ**), `id_login`, `mac`, `status_comodato` (**REQ**, `E` in all
examples; meaning "entregue/em comodato", inferred), `status_patrimonio`, `tipo_produto`. For asset lines
`id_patrimonio`, `patrimonio`, `numero_patrimonial`, `status_patrimonio`, `mac` and `tipo_produto` are required
(Postman: "if not sent, it stays hidden in the interface"). Postman edits product-type comodato rows with
`PUT /su_oss_mov_produto/<id>` and asset rows with `PUT /su_oss_mov_comodato_wiz/<id>`; deletes likewise.
Note: the Postman comodato listing `grid_param` is malformed (`"OP":"=", ">=":"1"`); write it as
`{"TB":"movimento_produtos.id_produto","OP":">=","P":"1"}`.
Risk: links equipment to the contract and moves stock; affects later return/charge of the equipment.

## `su_oss_mov_servico_wiz` — services charged on the OS (Serviços)
Operations: list (`qtype: movimento_produtos.id_oss_chamado`) / insert / update / delete.
Insert fields (Postman comments): `id_oss_chamado` **REQ**, `descricao` **REQ** (service description), `data`
**REQ** (`DD/MM/YYYY`), `id_unidade` **REQ** (→ `produtos_unidades`), `qtde_saida` **REQ**, `valor_unitario`
**REQ**, `valor_total` **REQ**, `id_terceiro_oss` (supplier), hidden fields from the product registry:
`id_produto` (→ `produtos`), `id_classificacao_tributaria` **REQ**, `tipo` **REQ** (`S` for services; codes as
above), `estoque` **REQ** `S`/`N`, `filial_id`, `unidade_sigla` (`SER`), `fator_conversao` **REQ**,
`garantia_oss` `N`, `tipo_produto` default `S`.
Risk: **charges money** — a service line with a value is billed to the customer per the subject's
`id_tipo_doc_servico` / `id_cond_pag_servico` (inferred). Confirm value and customer agreement first.

## `su_oss_chamado_regiao_manutencao_radusuarios` — logins affected by a maintenance OS (Logins afetados)
Operations: list / insert / delete. Insert (all required): `id_radusuarios` (→ `radusuarios`), `id_su_oss_chamado`,
`id_su_oss_chamado_regiao_manutencao`. Used for outage/maintenance-region OS; subjects with
`conceder_desconto_login_regiao_manutencao=S` may grant those logins a discount (billing impact, inferred).

---

[Support tickets](support-tickets.md) · [Subjects and departments](support-workflow.md) · [Ticket and service order actions](support-actions.md) · [Support workflows](support-recipes.md)
