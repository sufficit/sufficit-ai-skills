# IXC CRM, locations and integrations

[Module index and precautions](customers.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check access changes, charges and messages to the customer.

## `cliente_arquivos` (Arquivos do cliente/contrato, attached files)
Operations: list (filter `cliente_arquivos.id_cliente` or `cliente_arquivos.id_contrato`), insert, delete.
- Insert is **multipart form-data**, not JSON. Fields: `descricao` (the file's display name), `local_arquivo` (the
  file itself, with its exact name and extension), `id_cliente`, optional `id_contrato`, and `classificacao_arquivo`
  (default `P`).
- To download a file's content, use the [`cliente_arquivo` action](customers-actions.md#customer-buttons) (singular name).

## `cliente_condominio` (Condomínios, buildings)
Operations: list, insert, update, delete. Required: `condominio`, `endereco`, `numero`, `bairro`, `id_cidade` (→
`cidade`). Optional: `cnpj`, `cep`, `sindico`, `celular_sindico`, `data_cadastro`, `obs`, `quantidade_shafts`,
`bloco_unico`. Referenced by `cliente.id_condominio` and `cliente_contrato.id_condominio`.

## `tipo_cliente` (Tipos de clientes, customer groups)
Operations: list, insert, update, delete. Postman says all fields are required: `tipo_cliente` (name),
`tipo_assinante` (`1`–`6`, same codes as `cliente`), `contribuinte_icms` (`S`, `N`, `I`), `tipo_cliente_scm` (`01`–`99`).
Referenced by `cliente.id_tipo_cliente`.

## `cidade`, `uf`, `pais` (location lookups)
Operations: list and delete only. **Never delete these.** Look up ids before writing a customer.
- `cidade`: `id`, `nome`, `uf` (→ `uf.id`), `origem` (`N` nacional / `I` internacional), `cod_ibge`, `cod_siafi`,
  `regiao`. Find a city with `{"qtype":"cidade.nome","query":"Blumenau","oper":"=" }`, then check its `uf`, because
  many states have a city of the same name.
- `uf`: `id`, `nome`, `sigla` (e.g. `SC`), `cod_uf`, `regiao`, `id_pais` (→ `pais`), `cod_ibge`.
- `pais`: `id`, `nome`, `iso`, `iso3`, `codigo_pais`.
- `cliente.cidade`, `cliente.uf`, `cliente_condominio.id_cidade`, `vendedor.id_cidade` and `fornecedor.cidade` are
  numeric ids, never names.

## `fornecedor` (Fornecedores, suppliers)
Operations: list, insert, update, delete. Also used for installers (`cliente_contrato.id_instalador`). Required on
insert (these override the parameter settings): `ativo` (`S`/`N`), `tipo_pessoa` (`F`, `J`, `E`), `razao`, `data`
(`DD/MM/YYYY`), `cidade` (→ `cidade`). Other fields: `tipo` (→ `fornecedor_tipo`), `fantasia`, `cpf_cnpj` (**note
the field name differs from `cliente.cnpj_cpf`**), `ie_identidade`, `contribuinte_icms` (`S`, `N`, `I`), `id_conta` (→
`planejamento_analitico`), `representante`, `telefone`, `celular`, `email`, `site`, the address fields, and `obs`.

## `vendedor` (Vendedores, salespeople)
Operations: list, insert, update, delete. Required: `nome`, `comissao` (percent, e.g. `3.00`), `id_cidade`, `status`
(`A` active). Other fields: `comissao_perc_recebimento`, `comissao_v`, `telefone`, `celular`, `cnpj_cpf`, `ie_rg`,
`email`, `pipe_id_usuario` (Pipedrive). Referenced by the `id_vendedor` and `id_vendedor_ativ` fields of contracts and
plans.

## `contato` (Leads/Contatos, CRM leads)
Operations: list, insert, update, delete. Holds leads and contacts. A lead is not a `cliente` yet.
`contato.id_cliente` links a contact to an existing customer.

| Field | Meaning | Values / notes |
|---|---|---|
| `nome` | name | **Required.** |
| `data_cadastro` | registration date | **Required**, `DD/MM/YYYY`. |
| `fone_celular` | mobile | Postman marks it required. **At least one phone or the e-mail must be filled.** Postman's example is digits only (`49999999999`). |
| `fone_residencial`, `fone_comercial`, `fone_whatsapp`, `email`, `instagram`, `facebook`, `website` | contact channels | |
| `lead` | record kind | `S` Lead / `N` Contato |
| `principal` | primary contact of the customer | `S`/`N` |
| `ativo` | active | `S`/`N` |
| `id_cliente` | linked customer | → `cliente` |
| `tipo_pessoa`, `cnpj_cpf`, `razao`, `data_nascimento` | identity | |
| `id_filial` | branch | required in the catalog |
| `id_contato_tipo`, `id_candidato_tipo`, `id_campanha`, `id_concorrente`, `id_responsavel`, `id_segmento`, `id_perfil` | classification | → `contato_tipo`, `crm_tipo_candidato` (sales channel), `crm_campanha`, `crm_concorrente`, `funcionarios`, `segmento_crm`, `crm_perfil` |
| `id_vd_contrato` | plan of interest | → `vd_contratos` |
| `id_estagio`, `ordem_kanban` | kanban stage | → `crm_negociacoes_estagios` |
| `tipo_rede`, `status_viabilidade`, `caixa_mais_proxima`, `operador_neutro` | coverage (viability) | `tipo_rede`: `P` own network, `N` neutral network, `A` both |
| `origem`, `origem_source`, `origem_medium`, `origem_campaing` (typo kept), `external_id`, `external_system` | marketing attribution | read-only |
| `cep`, `endereco`, `numero`, `bairro`, `cidade` (→ `cidade`), `latitude`, `longitude`, `moradia`, `tipo_localidade` | address | |

## `crm_canditados` (Prospecções, prospects)
The table name keeps IXC's typo. Operations: list, insert, update, delete. Prospects are stored as customer-like
records with `crm = "S"`. The Postman list example filters with `qtype` `cliente.id`, which shows that the rows come from
the customer table. Required on insert: `razao`, `status_prospeccao` (the [`cliente` codes](customers-record.md); Postman example
`N`), `tipo_pessoa`, `ativo` (`S`), `telefone_celular`, `cidade` (→ `cidade`), and `crm` (must be `S`). At least
one phone or the e-mail is required. Other fields: `id_vd_contrato_desejado`, `id_vendedor`,
`prospeccao_ultimo_contato`, `prospeccao_proximo_contato`, the viability fields, and `plano_negociacao_auto_viab`
(→ `crm_planos_negociacoes`). Prospect files use `cliente_arquivos` (same list, insert and delete as the customer's).

## `crm_negociacoes` (Negociações, deals)
Operations: list, insert, update, delete. Required on insert: `id_cliente` (customer or prospect), `descricao`,
`id_estagio` (→ `crm_negociacoes_estagios`), and `status`: `N` Negociando, `D` Perdemos (lost), `V` Vencemos (won).
The catalog also requires `id_filial`. Key fields: `id_plano_negocio` (→ `crm_planos_negociacoes`), `id_contato`,
`id_funil`, `id_responsavel`, `id_canal_origem`, `valor_mensal`, `valor_fixo`, `previsao_fechamento`, `substatus` (→
`crm_substatus`), `id_plano` (→ `vd_contratos`), `id_tipo_cobranca`, `id_modelo_contrato`, `id_contrato`
(read-only, filled when won). The automation flags `inserir_contrato`, `inserir_acesso`, `inserir_atendimento` and
`inserir_tarefa` (`S`) make "won" create a contract, a login, a ticket and a task. Access settings:
`autenticacao` (`L` PPPoE, `H` Hotspot, `M` IP x MAC, `V` VLan, `D` IPoE, `I` Integração, `E` Externa),
`tipo_conexao_mapa` (`F` fibra, `L` cabo, `A` ADSL, `58`, `24`), `login`, `senha`, `id_caixa_ftth`.
Scheduling: `prioridade` (`B`, `M`, `A`, `C`), `data_reservada`, `melhor_horario_reserva` (`M`, `T`, `N`, `Q`).
`status_reserva_rede_neutra`: `S`, `E`, `A`.

## `crm_planos_negociacoes` (Planos de negociações, deal templates)
Operations: list, insert, update, delete. Required: `descricao`, `velocidade`. The other fields mirror the
automation fields of `crm_negociacoes`: `id_plano`, `id_tipo_cobranca`, `id_modelo_contrato`, `fidelidade`,
`inserir_*`, `autenticacao`, `tipo_conexao_mapa`, `id_grupo`, `prioridade`, `id_assunto`, `id_wfl_processo`,
`menssagem`. Also `valor_mensal`, `valor_fixo`, `desconto_fidelidade`, `ativo`, `cor_mapa`, `ordem`.

## TV and SVA logins
`tv_usuarios` (Login TV): list, insert, update, delete. Delete works only if the integration allows it. One row is
one streaming/TV account linked to a contract. Common fields: `id_contrato`, `plataforma`, `connection_type_tv`
(`DTH`, `MMDS`, `SAT` free satellite, `IPTV`, `OTT`, `STR` streaming), `id_vd_contratos_produtos` (the contract
product that pays for it). The `plataforma` value selects the provider and its extra fields:

| `plataforma` | Extra fields |
|---|---|
| `apptec`, `minerva` | `account_id`, `id_login_plataforma` |
| `eiTv` | `usar_email_principal`, `login`, `senha`, `account_number`, `online` |
| `globoplay`, `telecineplay`, `watchespn` | only `connection_type_tv` |
| `hubNeo` | `account_id`, `usar_email_principal`, `login`, `senha` |
| `hubNeoDirectvGo` | `id_login_plataforma`, `account_number`, `online` |
| `ITTV`, `NxPlay` | `usar_email_principal`, `login`, `senha` |
| `ministra` | `login`, `senha`, `mac_devices`, `id_dealer`, `version`, `ip`, `online` |
| `ministrav2` | `api` (`A`), `login`, `senha`, `account_number`, `online` |
| `multTv` | `pin`, `login`, `senha`, `account_number`, `online` |
| `oletv` | `usar_email_principal`, `login`, `mac_devices`, `account_number`, `id_equipamentos`, `online` |
| `panaccess` | `id_integracao`, `account_id` |
| `playhub` | `api`, `login`, `senha`, `status_assinante_watch` |
| `SmartTUBE` | `account_id`, `pin`, `login`, `senha`, `status_assinante_watch`, `device_limit_id` |
| `watch` | `api` (`A`), `usar_email_principal`, `login`, `token_assinante_watch`, `status_assinante_watch` |
| `youCast` | `api`, `account_id`, `usar_email_principal`, `profile_name`, `pin`, `birthday`, `login`, `senha`, `status_assinante_watch`, `id_portal`, `mac_devices`, `id_dealer` |

`sva_usuarios` (Login SVA): list and insert. Fields: `id_contrato`, `id_integracao`, `id_produto_contrato`,
`usar_email` (`S` = use the customer's registration data), `user`, `senha`, `msisdn` (phone), `cnpj_cpf` (with dots
and hyphen), and `status_integracao` (`A` ativo, `B` bloqueado, `D` desativado). Never fill `user_id` or
`subscription_id`; the integration sets them. Postman has templates for Campsoft, GugoTv, Hexa, Music and Skeelo.
Creating a TV or SVA login provisions an account at the third-party provider (inferred), which may be billed by that
provider.

## `consulta_spc_serasa` (Consultas de CPF/CNPJ, credit checks)
List only (via the "Consulta de crédito" button). Fields: `id_cliente`, `data_hora_consulta`, `total_ocorrencias`,
`valor_total`, `tipo_consulta`, `id_lead`, `cnpj_cpf`, `intermediador`. The installation needs at least one credit
integration: Connect S.A, Crédito na Medida or SOAWebService. Listing reads past checks. In the UI the button runs a
new check, which the bureau may bill (inferred).

## Minor and lookup tables (from the IXC n8n node resource list and catalog relations)

| Table | Purpose |
|---|---|
| `cliente_contato` | contacts of a customer |
| `contato_tipo` | contact types (`descricao`, `cor_mapa`) |
| `crm_campanha` | marketing campaigns (`campanha`, `status` `S`/`N`, `data_inicio`, `data_termino`) |
| `crm_tipo_candidato` | sales channel (canal de vendas) |
| `crm_concorrente`, `crm_perfil`, `segmento_crm`, `crm_substatus` | CRM classifications |
| `crm_funil`, `crm_negociacoes_estagios` | sales funnels (`funil`, `tipo`) and their stages |
| `crm_negociacoes_produtos` | products of a deal |
| `crm_prospeccao_propostas` | proposals: `status` `criada`, `enviada`, `recusada`, `aceita`, `cancelada`, `finalizada`; `tipo_envio` `email` or WhatsApp. Sending a proposal **[MESSAGES CUSTOMER]**. |
| `crm_prospeccao_anotacoes` | prospect notes |
| `crm_emails`, `crm_modelo_email`, `crm_email_log`, `crm_sms_log` | CRM e-mails (`destinatarios`, `assunto`, `corpo`), templates, and the e-mail and SMS logs. Use the logs to check what was sent to a customer. |
| `crm_cobranca`, `crm_cobranca_historico` | collection management and its history (see [financial](financial.md)) |
| `indicacao_contrato` | referral source (`cliente_contrato.indicacao_contrato_id`) |
| `cliente_contrato_motivo_desistencia`, `fn_areceber_mot_cancelamento`, `fn_areceber_mot_cancelamento_adicional`, `contrato_motivo_negativacao`, `cliente_contrato_motivo_inclusao` | reason lookups for give-up, cancellation, negativation and inclusion. List them to get valid reason ids. |
| `cliente_contrato_indexadores` | price-adjustment indexes |
| `cidade_bairro` | neighborhoods |
| `cliente_envio_sms` | the SMS-sending form behind `botaoAjax_22282` |

---

[Customer details and identification](customers-record.md) · [Service contracts](customers-contracts.md) · [Plans and contract products](customers-plans.md) · [Customer and contract actions](customers-actions.md) · [Customer workflows](customers-recipes.md)
