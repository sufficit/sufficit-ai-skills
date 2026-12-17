# IXC Radius access and sessions

[Module index and precautions](network.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Never display or log credentials.

## `radusuarios` — Radius login / internet access account (Login)
Operations: list / insert / update / delete. One record per access credential; a contract can have several. This is
the source for "is the customer online", IP, MAC, plan and last connection.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | login id | used by `desconectar_clientes`, `radusuarios_25452`, `radusuarios_consumo*.id_login`, `radpop_radio_cliente_fibra.id_login` |
| `login` | PPPoE/Hotspot user name | REQ, max 50; matches `radacct.username` |
| `senha` | login password | **secret, never show**; `senha_md5` S/N = stored as MD5 (default N) |
| `ativo` | login enabled | REQ, `S`=Sim, `N`=Não. `N` blocks authentication entirely |
| `online` | current Radius status | `S`=online, `N`=offline, `SS`=Sem status (never seen / unknown). Updated by IXC from Radius accounting, not real time |
| `id_cliente` | customer | REQ → `cliente` |
| `id_contrato` | contract | → `cliente_contrato` |
| `id_grupo` | speed plan | REQ → `view_radgrupos_vd_contratos_produtos` (i.e. `radgrupos`) |
| `autenticacao` | auth type | REQ, default `L`. `L`=PPPoE, `H`=Hotspot, `M`=IP x MAC, `V`=VLAN, `D`=IPoE, `I`=Integração, `E`=Externa |
| `tipo_conexao_mapa` | access medium | REQ. `58`=5.8 GHz, `24`=2.4 GHz, `F`=Fibra, `L`=Cabo, `A`=ADSL, `LTE`=LTE, `LDD`=Link dedicado |
| `ip` / `pd_ipv6` / `framed_pd_ipv6` | assigned IPv4 / delegated / framed IPv6 | |
| `mac` | MAC learned or bound | cleared by `radusuarios_25452` |
| `ultima_conexao_inicial` / `ultima_conexao_final` | start / end of the last session | `YYYY-MM-DD HH:MM:SS`; `0000-00-00 00:00:00` = never |
| `tempo_conectado`, `tempo_conexao` | connected time counters | seconds (inferred) |
| `motivo_desconexao`, `count_desconexao` | last disconnect reason (Radius terminate cause) / count | |
| `login_simultaneo` | simultaneous sessions allowed | REQ, default 1 |
| `auto_preencher_ip`, `fixar_ip`, `relacionar_ip_ao_login` | IP learning/pinning | REQ, `H`=Configuração padrão, `S`=Sempre, `N`=Nunca. Same codes for `auto_preencher_mac`, `relacionar_mac_ao_login`, `relacionar_concentrador_ao_login` and the `*_ipv6` variants |
| `autenticacao_por_mac` | MAC check | REQ, default `P`. `N`=Não, `S`=Sim, `P`=Padrão, `MK`=Mikrotik, `UN`=UBNT, `WP`=WPA2-AES (Postman comments use `H` for "Não") |
| `tipo_vinculo_plano` | how the plan is bound | REQ, `D`=Padrão, `C`=Contrato, `P`=Pré-pago, `G`=Grátis |
| `franquia_maximo`, `franquia_consumo`, `franquia_consumo_up`, `franquia_atingida` | data cap, usage, cap reached | `franquia_atingida` S/N |
| `download_atual`, `upload_atual` | current rates reported by IXC | |
| `id_concentrador` / `concentrador` / `ip_concentrador` / `interface` | NAS | → `nas` / `mk_interfaces` |
| `pool_radius`, `id_radgrupos_pools`, `id_rad_dns` | pools / DNS | → `radpool`, `radgrupos_pools`, `rad_dns` |
| `vlan`, `vlan_ip_rede`, `service_tag_vlan`, `mtu` | VLAN/IPoE params | required for `V`/`D`/`I`/`E` inserts |
| `id_transmissor`, `interface_transmissao(_fibra)`, `id_caixa_ftth`, `ftth_porta`, `onu_mac`, `id_hardware`, `tipo_equipamento` | physical path | → `radpop_radio`, `radpop_radio_porta(_fibra)`, `rad_caixa_ftth`, `rad_hardware`; `tipo_equipamento` `C`=Comodato, `P`=Próprio |
| `endereco_padrao_cliente` | address source | REQ, `S`=Padrão cliente, `N`=Manual, `C`=Padrão contrato |
| `ssid_router_wifi(_5ghz)` | Wi-Fi SSIDs | passwords in `senha_rede_sem_fio*` are secrets |
| `onu_compartilhada`, `franquia_atingida`, `cliente_tem_a_senha`, `autenticacao_wps`, `autenticacao_mac` | flags | S/N |
| `id_filial` | branch | read-only → `filial` |

Relations: `id_cliente` → `cliente`, `id_contrato` → `cliente_contrato`, `id_grupo` → `radgrupos`, `id_integracao` →
`radintegracao`, `lte_id` → `radacessoslte`, `id_df_projeto` → `df_projeto`, `id_reserva_rede_neutra` →
`reserva_rede_neutra`, `id_condominio` → `cliente_condominio`.

Listing examples:
```json
{"qtype":"radusuarios.id_contrato","query":"<id_contrato>","oper":"=","page":"1","rp":"20","sortname":"radusuarios.id","sortorder":"desc"}
{"qtype":"radusuarios.login","query":"<login>","oper":"=","page":"1","rp":"1"}
{"qtype":"radusuarios.autenticacao","query":"L","oper":"=","page":"1","rp":"20"}
```
Insert minimum (Postman, "todos os campos são obrigatórios"): `autenticacao`, `tipo_conexao_mapa`, `id_cliente`,
`id_contrato`, `id_grupo`, `login`, `senha_md5`, `senha` (not for IPoE/Integração/Externa), `login_simultaneo`,
`ativo`, `auto_preencher_ip`, `fixar_ip`, `relacionar_ip_ao_login`, `autenticacao_por_mac`, `auto_preencher_mac`,
`relacionar_mac_ao_login`, `tipo_vinculo_plano`; Hotspot adds `ip`; IP x MAC adds `ip`, `mac`; VLAN/IPoE/
Integração/Externa add `id_concentrador`, `interface`, `vlan`, `vlan_ip_rede` (Integração also `id_integracao`).
⚠ Insert/update/delete change the customer's ability to authenticate. Changing `id_grupo` changes their speed;
`ativo=N` cuts access.

## `radusuarios_consumo`, `radusuarios_consumo_d`, `radusuarios_consumo_m` — traffic usage (Consumo / Diário / Mensal)
Operations: list / insert / update / delete (insert/update/delete only for data correction; normally written by
IXC). Raw, daily and monthly aggregates per login.

| Field | Meaning | Values / notes |
|---|---|---|
| `id_login` | login | → `radusuarios.id` |
| `data` | period date | insert format `DD/MM/AAAA hh:mm:ss` |
| `consumo` | download | bytes |
| `consumo_upload` | upload | bytes |

Example: `{"qtype":"radusuarios_consumo_m.id_login","query":"<id_login>","oper":"=","page":"1","rp":"12","sortname":"radusuarios_consumo_m.id","sortorder":"desc"}`.

## `radacct` — Radius session history (Conexões Radius)
Operations: list only. One row per accounting session; use for "when did it drop / how long / which IP or MAC".

| Field | Meaning |
|---|---|
| `radacctid` | session row id (sort by this, desc) |
| `username` | login (= `radusuarios.login`) |
| `callingstationid` | customer MAC |
| `framedipaddress` / `framedipv6prefix` / `delegatedipv6prefix` | assigned addresses |
| `nasipaddress` | concentrador (NAS) IP |
| `calledstationid` | service name, e.g. `PPPoE_1` (Hotspot/PPPoE) |
| `acctstarttime` / `acctstoptime` | session start / end (`YYYY-MM-DD HH:MM:SS`; empty stop = still open) |
| `acctsessiontime` | duration, seconds |
| `acctinputoctets` / `acctoutputoctets` | bytes in / out (NAS perspective) |
| `acctterminatecause` | disconnect reason (e.g. `User-Request`, `Lost-Carrier`, `Admin-Reset` — standard Radius values, inferred) |
| `acctsessionid`, `acctuniqueid`, `groupname`, `nasportid`, `acctupdatetime` | technical |

Official example (sessions of one IP on one day):
```json
{"qtype":"radacct.framedipaddress","query":"172.16.0.23","oper":"=","page":"1","rp":"1000",
 "sortname":"radacct.radacctid","sortorder":"desc",
 "grid_param":"[{\"TB\":\"radacct.acctstarttime\",\"OP\":\">=\",\"P\":\"2020-11-13 00:00:00\"},{\"TB\":\"radacct.acctstarttime\",\"OP\":\"<=\",\"P\":\"2020-11-13 23:59:59\"}]"}
```
For a customer, filter by login: `"qtype":"radacct.username","query":"<login>"`, `rp` 10–50, `radacctid desc`.
`radacct` is large; always filter by `username`/IP and a date range.

## `radgrupos` — speed plans (Planos de velocidade)
Operations: list / insert / update / delete. The plan a login uses (`radusuarios.id_grupo`).

| Field | Meaning | Values / notes |
|---|---|---|
| `grupo` | plan name (Radius group) | REQ |
| `tipo` | product type | REQ, `I`=Internet, `T`=Telefonia, `S`=Serviço/Produto |
| `id_produto` | product | REQ → `produtos` |
| `download` / `upload` (+ `_busrt`, `_busrt_th`, `_busrt_time`), `garantia_*`, `prioridade` (1–8) | normal profile | `qos_ativo` S/N (if S, fill download/upload) |
| `red_*` / `id_plano_reduzir` / `horas_reduzido` | reduced profile | `red_ativo` S/N |
| `tur_*` / `id_plano_turbinar` / `horas_turbinado` | boosted profile | `tur_ativo` S/N |
| `alteracao_velocidade` | allow speed change by routine | REQ; wiki `P`=Sim, `C`=Não; Postman uses `S`/`N` |
| `ativo_normal`, `horas_normal` | scheduled return to normal | REQ S/N; hours 0–23 comma separated |
| `franquia_mensal`, `tipo_franquia`, `id_plano_franquia` | data cap | REQ; `tipo_franquia` `M`=Mês atual, `U`=Últimos 30 dias, `P`=Período vencimento do contrato |
| `reduzir_dias_atraso`, `id_plano_atraso` | plan when payment is late | → `radgrupos` |
| `id_pool`, `id_rad_dns`, `address_list(_ipv6)` | pools/DNS/address list | → `radgrupos_pools`, `rad_dns` |
| `sici_tecnologia` | Anatel SICI tech | REQ, `A`=xDSL, `B`=Cable Modem, `C`=Spread Spectrum (Wi-Fi), `D`=FWA, `E`=SeAC, … (full list in wiki) |
| `dici_tipo_conexao_mapa` | DICI medium | same codes as `radusuarios.tipo_conexao_mapa` |
| `tipo_integracao_neutra`, `operador_neutro` | neutral network | `ixcsoft`, `fibrasil` → `operadores_neutros` |
| `type_band_control` | `l2` / `l3` | |

⚠ Editing a plan changes the speed of every login on it.

## `radgrupos_pools` — IP pools (Pool IP)
Operations: list / insert / update / delete. Filter by `radgrupos_pools.tipo`.

| Field | Meaning | Values / notes |
|---|---|---|
| `descricao` | name | REQ |
| `tipo` | pool kind | `RAD`=Radius, `CON`=Concentrador IPv4, `CONV6`=Concentrador IPv6, `DUALSTACK`=Concentrador Dual Stack |
| `nome` | IPv4 pool name on the concentrator | REQ for `CON`/`DUALSTACK` |
| `nomepoolipv6` | IPv6 pool name | REQ for `CONV6`/`DUALSTACK` |
| `id_rad_pool` | Radius pool | REQ for `RAD` → `radpool` |

---

[Network infrastructure](network-fiber.md) · [Network actions](network-actions.md) · [Network workflows](network-recipes.md)
