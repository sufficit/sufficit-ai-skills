# IXC customer details and identification

[Module index and precautions](customers.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Check access changes, charges and messages to the customer.

## `cliente` (Cliente, the customer record)
Operations: list, insert, update (`PUT /cliente/<id>`), delete. Start here for nearly every customer task. A
customer has 0..n contracts (`cliente_contrato.id_cliente`). Prospects use the same table with `crm = "S"` (see
`crm_canditados`).

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | customer id | auto-increment. Do not send it on insert. |
| `ativo` | active record | `S` Sim / `N` Não. **Required on insert.** This flag is about the record. Service status lives on the contract. |
| `tipo_pessoa` | person type | `F` Física (individual), `J` Jurídica (company), `E` Estrangeiro (foreigner). **Required.** |
| `razao` | name | The person's full name, or the company's legal name (razão social). **Required.** Always read this as "the customer name". |
| `fantasia` | trade name | Company trade name (nome fantasia). Usually empty for individuals. |
| `nome_social` | social name | optional |
| `cnpj_cpf` | CPF/CNPJ | **Stored with punctuation**: CPF `000.000.000-00`, CNPJ `00.000.000/0000-00` (Postman example `175.181.720-20`). Max 30 characters. Mask the value before searching with `=`. Required on insert per Postman. |
| `ie_identidade` | state registration (IE) or RG | |
| `contribuinte_icms` | ICMS taxpayer | `S` Sim, `N` Não, `I` Isento, `E` Excluído, plus the codes `1` `4` `5` `6` `15` (other countries' fiscal regimes). Postman marks it required (example `I`). |
| `tipo_assinante` | subscriber type | `1` Comercial/Industrial, `2` Poder Público, `3` Residencial/Pessoa física, `4` Público, `5` Semi-Público, `6` Outros. **Required.** |
| `tipo_cliente_scm` | fiscal customer class | `01` Comercial … `03` Residencial/PF … `99` Outros (full list in the catalog). Default `01`. |
| `id_tipo_cliente` | customer group | → `tipo_cliente` |
| `data_nascimento` | birth date, or company founding date | `DD/MM/YYYY` |
| `Sexo` | sex | Capital S. `F`, `M`, `NB`, `O`, `PNI` |
| `estado_civil` | marital status | `Casado`, `Solteiro`, `Divorciado`, `Viúvo` |
| `filial_id` | branch | → `filial`. Users can be restricted to the customers of certain branches. |
| `idx` | external id | integration key for other systems |
| `data_cadastro` | registration date | Filled automatically on insert. Keep the original value on update. |
| `ativo_serasa` | negativation active | `1` Sim, `2` Não. Read-only. |
| `cep`, `endereco`, `numero`, `bairro` | address | All **required on insert**. CEP is masked `00000-000`. |
| `complemento`, `referencia` | address extras | |
| `cidade` | city | **Numeric id** → `cidade.id`. **Required.** Never send a city name. |
| `uf` | state | **Numeric id** → `uf.id`. Read-only, derived from the city. |
| `tipo_localidade` | area type | `U` urbana / `R` rural. **Required.** |
| `moradia` | housing | `P` própria (owned) / `A` alugada (rented) |
| `id_condominio`, `bloco`, `apartamento` | building | → `cliente_condominio` |
| `latitude`, `longitude` | coordinates | read-only in the form |
| `*_cob` (`cep_cob`, `endereco_cob`, `cidade_cob`, …) | billing address | `cidade_cob` → `cidade.id` |
| `fone` | landline | max 20 characters, masked |
| `telefone_celular` | mobile | Free text with a mask. Usually `(DD) 9XXXX-XXXX`. Max 20 characters. |
| `whatsapp` | WhatsApp number | Same mask style as `telefone_celular`. Often empty, or the same number as the mobile. |
| `telefone_comercial`, `ramal` | work phone, extension | |
| `id_operadora_celular` | mobile carrier | → `operadora_telefonia` |
| `email` | main e-mail | max 256 characters |
| `hotsite_email`, `senha` | Central do Assinante login and password | The customer self-service portal login. Never read the password back or echo it. |
| `acesso_automatico_central`, `alterar_senha_primeiro_acesso` | portal behavior | `S`, `N`, `P` (Padrão = system default) |
| `crm` | is a prospect | `S` = still a prospect, not yet a customer. `N` = customer. |
| `status_prospeccao` | CRM stage | `C` Novo, `S` Sondagem, `A` Apresentando, `N` Negociando, `V` Vencemos (won), `P` Perdemos (lost), `AB` Abortamos, `SV` Sem viabilidade, `SP` Sem porta disponível |
| `crm_data_*` | date each CRM stage was reached | |
| `id_candato_tipo` (typo kept), `id_campanha`, `id_concorrente`, `id_perfil`, `id_segmento` | CRM classification | → `crm_tipo_candidato`, `crm_campanha`, `crm_concorrente`, `crm_perfil`, `segmento_crm` |
| `responsavel` | account owner | → `funcionarios` |
| `indicado_por` | referred by | → `cliente` |
| `id_vendedor` | salesperson | → `vendedor` |
| `participa_cobranca`, `participa_pre_cobranca`, `cob_envia_email`, `cob_envia_sms` | joins automated collection (and pre-collection) by e-mail or SMS | `S`/`N`. The full Postman insert body marks `cob_envia_email` and `cob_envia_sms` as required. |
| `regua_cobranca_considera`, `regua_cobranca_wpp`, `regua_cobranca_notificacao` | collection-cadence participation and its WhatsApp and notification channels | `S`, `N`, `P` |
| `grau_satisfacao` | satisfaction | `1` Nada … `5` Completamente satisfeito |
| `obs`, `alerta` | notes, and an alert shown to operators | |

Required on insert (Postman `//Obrigatório`): `ativo`, `tipo_pessoa`, `razao`, `cnpj_cpf`, `contribuinte_icms`,
`tipo_assinante`, `cep`, `endereco`, `numero`, `bairro`, `cidade`, `tipo_localidade`, `cob_envia_email`,
`cob_envia_sms`. Installations can add more required fields under **Parâmetros gerais**. If an insert fails, read the
`message`.

Update: the Postman comment says "É necessário trazer todos os campos" (send every field, even empty ones). List the
record by `cliente.id`, change the fields you need, and `PUT` the whole object back.

```json
{"qtype":"cliente.cnpj_cpf","query":"123.456.789-09","oper":"=","page":"1","rp":"1"}
{"qtype":"cliente.telefone_celular","query":"(11) 98765-4321","oper":"=","page":"1","rp":"5"}
```
Useful result fields: `registros[0].id`, `razao`, `email`, `telefone_celular`, `whatsapp`, `ativo`, `cidade`, `filial_id`.
More than one record can match a phone number; confirm which one with the CPF or the name.

---

[Service contracts](customers-contracts.md) · [Plans and contract products](customers-plans.md) · [CRM, locations and integrations](customers-crm.md) · [Customer and contract actions](customers-actions.md) · [Customer workflows](customers-recipes.md)
