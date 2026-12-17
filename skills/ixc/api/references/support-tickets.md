# IXC support tickets

[Module index and precautions](support.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check the API user’s department and employee filters before interpreting results.

## `su_ticket` — support ticket (Atendimento)
Operations: list / insert / update (`PUT /su_ticket/<id>`, send the full record) / delete. One table for both
customer tickets (`tipo=C`) and tickets about the ISP's own structure (`tipo=E`). Status changes are normally done
by inserting an interaction in `su_mensagens` (see [support actions](support-actions.md)), not by editing `su_status`.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | ticket id | autoincrement, never send on insert |
| `tipo` | ticket kind | **REQ**. `C`=Cliente, `E`=Estrutura própria (then `id_estrutura` is required) |
| `protocolo` | protocol number shown to the customer | max 20; get one from `gerar_protocolo_atendimento` before inserting |
| `id_cliente` | customer | → `cliente`. Required in the Postman insert (also for `tipo=E`) |
| `id_login` | internet login (PPPoE/IPoE) | → `radusuarios` (optional) |
| `id_contrato` | contract | → `cliente_contrato` (optional) |
| `id_filial` | branch | → `filial` (optional) |
| `id_assunto` | subject | → `su_oss_assunto` (same registry as OS; `finalidade` AT/AM). Postman marks it required, the catalog does not; send it whenever known |
| `id_circuito` | circuit | only when circuits are enabled; auto-fills customer/login/contract |
| `id_estrutura` | own structure | → `estrutura`, for `tipo=E` |
| `titulo` | title | **REQ**, max 200 |
| `menssagem` | opening description | **REQ**. Note IXC's spelling with **double s** (`menssagem`); `mensagem` is ignored here |
| `id_ticket_setor` | department | **REQ**, → `su_ticket_setor` (not `empresa_setor`) |
| `prioridade` | priority | **REQ**. `B`=Baixa, `M`=Normal, `A`=Alta, `C`=Crítica. Normal is **`M`** here (OS uses `N`) |
| `su_status` | ticket status | **REQ**. `N`=Novo, `P`=Pendente, `EP`=Em progresso, `S`=Solucionado, `C`=Cancelado. Insert with `N` |
| `melhor_horario_reserva` | customer's preferred period | `M`=Manhã, `T`=Tarde, `N`=Noite, `Q`=Qualquer (default) |
| `data_reservada` | reserved date | max 10 (date) |
| `data_criacao`, `data_ultima_alteracao` | created / last changed | set by IXC; sort by `su_ticket.data_criacao desc` for history |
| `origem_endereco` | where the address comes from | `C`=Cliente, `L`=Login, `CC`=Contrato, `M`=Manual (default) |
| `origem_endereco_estrutura` | address source for `tipo=E` | `E`=Estrutura (default), `M`=Manual |
| `endereco`, `latitude`, `longitude` | address / coordinates | lat/long read-only |
| `id_responsavel_tecnico` | responsible employee | → `funcionarios` |
| `id_usuarios` | IXC user (operator) | → `usuarios` |
| `id_resposta` | canned answer used | → `su_oss_respostas` |
| `id_wfl_processo` | workflow process | → `wfl_processo` |
| `id_evento_status_processo` | complementary status | → `su_evento_status` |
| `id_canal_atendimento` | service channel | → `su_canal_atendimento` |
| `id_su_diagnostico` | diagnosis | → `su_diagnostico` |
| `id_ticket_origem` | origin | `I`=Interna (default), `H`=Hotsite |
| `interacao_pendente` | who owes the next interaction | `E`=Externa, `I`=Interna, `N`=Nenhuma (default), `A`=Ambos |
| `status` | internal flag | default `T` (meaning undocumented) |
| `mensagens_nao_lida_cli` / `_sup` | unread counters (customer / support) | default `0` |
| `finalizar_atendimento` | close flag | default `N` |
| `origem_cadastro` | record origin | default `P` |
| `cliente_fone`, `cliente_telefone_celular`, `cliente_whatsapp`, `cliente_email`, … | customer contact snapshot | read-only copies from `cliente` |
| `atualizar_cliente`, `atualizar_login` | update customer/login coordinates | checkbox, default `S` |

Relations: `id_cliente` → `cliente`, `id_login` → `radusuarios`, `id_contrato` → `cliente_contrato`, `id_assunto` →
`su_oss_assunto`, `id_ticket_setor` → `su_ticket_setor`, `id_responsavel_tecnico` → `funcionarios`. An OS opened
from a ticket carries `su_oss_chamado.id_ticket`.

List a customer's tickets (newest first):
```json
{ "qtype": "su_ticket.id_cliente", "query": "<id_cliente>", "oper": "=", "page": "1", "rp": "20",
  "sortname": "su_ticket.data_criacao", "sortorder": "desc" }
```
Read `id`, `su_status`, `data_criacao`, `titulo`, `menssagem`, `protocolo`. Open tickets only: add
`grid_param` `[{"TB":"su_ticket.su_status","OP":"IN","P":"N,P,EP"}]` (or three separate `!=` filters if `IN` is
not accepted on the installation).

Minimal insert (write; creates a ticket the ISP staff will see):
```json
{ "tipo": "C", "id_cliente": "<id_cliente>", "titulo": "<short title>", "id_ticket_setor": "<id_su_ticket_setor>",
  "prioridade": "M", "menssagem": "<description>", "su_status": "N",
  "protocolo": "<from gerar_protocolo_atendimento>", "id_assunto": "<id_su_oss_assunto>",
  "id_login": "<id_radusuarios>", "id_contrato": "<id_cliente_contrato>", "id_filial": "<id_filial>",
  "melhor_horario_reserva": "Q" }
```
The Postman insert lists every column with empty strings; empty optional fields can be omitted on insert (but not
on `PUT`, see [request mechanics](requests.md)).

## `su_mensagens` — ticket interactions (Mensagens / Interagir)
Operations: list / insert / update / delete. Each row is one interaction on a ticket; inserting one is also how
the "Interagir" buttons change the ticket status (see [support actions](support-actions.md)).

| Field | Meaning | Values / notes |
|---|---|---|
| `id_ticket` | ticket | **REQ**, → `su_ticket` |
| `id_cliente` | customer | **REQ** in Postman |
| `mensagem` | interaction text | **REQ** (single s here) |
| `mensagem_ticket` | ticket text | **REQ** in Postman (sent together with `mensagem`) |
| `su_status` | ticket status after this interaction | **REQ**. `N`, `P`, `EP`, `S`, `C` (same codes as `su_ticket.su_status`) |
| `visibilidade_mensagens` | visibility | **REQ**; Postman example `P` (likely Pública vs internal; other codes undocumented, inferred) |
| `existe_pendencia_externa` | external pending flag | **REQ**; Postman example `E` (codes undocumented) |
| `id_resposta` | canned answer | → `su_oss_respostas` |
| `id_evento_status` | complementary status event | → `su_evento_status` (inferred) |
| `id_su_diagnostico` | diagnosis | → `su_diagnostico` |
| `operador`, `data`, `titulo`, `assunto_ticket` | operator, date, title, subject | optional |

List: `qtype: su_mensagens.id_ticket`, `oper: =`, sort `su_mensagens.id desc`.

## `su_ticket_arquivos` — ticket attachments (Arquivos do atendimento)
Operations: list (`qtype: su_ticket_arquivos.id_ticket`) / insert / delete. Insert is **multipart form-data**, not
JSON: fields `descricao`, `local_arquivo` (the file), `id_ticket`. Download with `su_ticket_arquivos_28010`.

## `su_transf_atendimento` — ticket transfer history (Movimentações/Histórico)
Operations: list only (`qtype: su_transf_atendimento.id`, `rp` 100 in Postman). One row per department transfer;
filter by the ticket field to audit a ticket's path. New rows come from `su_transf_atendimento_26466`.

---

[Service orders](support-orders.md) · [Subjects and departments](support-workflow.md) · [Ticket and service order actions](support-actions.md) · [Support workflows](support-recipes.md)
