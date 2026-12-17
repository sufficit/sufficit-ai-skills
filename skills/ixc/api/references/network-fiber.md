# IXC network infrastructure

[Module index and precautions](network.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Never display or log credentials.

## `radpop` — POPs / transmission points (POP - Pontos de transmissão)
Operations: list / insert / update / delete. Required on insert: `pop` (name), `id_cidade` → `cidade`.
Other: `id_projeto` → `df_projeto`, address fields, `latitude`/`longitude`, `abertura` (`R`=Repetidor, `PA`=Ponto de
acesso), `tp_estacao` (`P`=Própria, `T`=Terceiro, `N`=Nuvem, `V`=Virtual), `numestacao_anatel`, `id_fornecedor` →
`fornecedor`, `sn_enlace_proprio`/`sn_enlace_contratado`/`sn_enlace_satelite` S/N.

## `radpop_radio` — transmitters: OLTs and radios (Transmissores)
Operations: list / insert / update / delete. The OLT id here is the `id_olt`/`id_transmissor` used everywhere in the
fiber flow.

| Field | Meaning | Values / notes |
|---|---|---|
| `descricao` | name | REQ |
| `fabricante_modelo` | vendor/driver | REQ. `U`=Radio Ubiquiti, `M`=Radio Mikrotik, `I`=Radio Intelbras (disc.), `O`=OLT Overtek Epon, `FH`=OLT Fiberhome (ANM/UNM), `DC`=Datacom, `HW`=Huawei, `ZTE`, `NK`=Nokia, `PK`=Parks, `FK`/`FKG`=Furukawa (disc.), `INB`=Intelbras Gpon, `DIG`=Digistar, `FBT`=Fiberhome (sem ANM/UNM), `FKWGL`=Furukawa Lightdrive, `VSOL`, `RAISE`=Raisecom, `CIAEPON`/`CIAGPON`=Cianet, `ZYXEL`, `UFIBER`=Ubiquiti Ufiber, `FB6001`=Fiberhome AN6001, `FKC`=Furukawa (Conscius), `ZTEC610`, `VSOLGPON`, `PHYHOME`, `INTELBRASG16`, `2FLEX`, `INTELBRASEPON`, `TPLINK`, `SMARTOLT`, `OLTNEUTRA`=Rede Neutra, `TH`=Think. Required fields vary by vendor |
| `id_pop` | POP | REQ → `radpop` |
| `ip`, `login`, `senha`, `porta_ssh`, `porta_telnet`, `httpd_port`, `porta_api`, `timeout` | management access | REQ ip/login/senha; **`senha` secret** |
| `ativo` | enabled | REQ S/N |
| `usa_vpn` | via VPN | REQ, `1`=Sim, `0`=Não (Postman sends `N`) |
| `busca_potencia` | poll ONU power | REQ S/N |
| `perfil_fibra_padrao`, `perfil_neutro_bridge`, `perfil_neutro_router` | default ONU profiles | → `radpop_radio_cliente_fibra_perfil` |
| `conexoes_ultima`, `conexoes_ulltima_data`, `fwversion`, `uptime`, `cpu_load`, `total_memory`, `free_memory`, `temperatura`, `voltagem`, `modelo` | monitoring snapshot | read |
| `id_prov_snmp`, `id_padrao_cores`, `id_servidor_unms`, `id_pv_grupo_backup`, `operador_neutro` | relations | → `prov_snmp`, `df_padrao_cores`, `integracoes_redes`, `pv_grupo_backup`, `operadores_neutros` |

## `radpop_radio_cliente_fibra` — fiber customer / ONU (Cliente Fibra)
Operations: list / insert / update / delete. One row per ONU. All ONU buttons take this record's `id`.

| Field | Meaning | Values / notes |
|---|---|---|
| `id` | ONU record id | body `id` of every ONU button |
| `nome` | ONU name | REQ |
| `id_transmissor` | OLT | REQ → `radpop_radio` |
| `id_contrato` | contract | → `cliente_contrato` (main lookup key) |
| `id_login` | login | → `radusuarios` |
| `mac` | ONU serial / MAC (GPON SN on most vendors) | |
| `sinal_rx` / `sinal_tx` | optical power received / transmitted, dBm | `data_sinal` = when read; refresh with `botao_rel_22991` |
| `temperatura`, `voltagem`, `distancia_onu` | ONU telemetry | |
| `causa_ultima_queda` | last drop cause reported by the OLT (e.g. dying-gasp / LOS, vendor text) | there is no separate `status` field; use this, `data_sinal` and `radusuarios.online` |
| `id_perfil` | ONU profile | → `radpop_radio_cliente_fibra_perfil` |
| `ponid`, `slotno`, `ponno`, `onu_numero`, `gemport`, `service_port`, `vlan`, `vlan_pppoe`/`_dhcp`/`_tr69`/`_iptv`/`_voip`/`_outros` | OLT position and service VLANs | |
| `tipo_operacao` | `B`=Bridge, `R`=Router (PPPoE) | |
| `tipo_autenticacao`, `onu_tipo`, `versao`, `senorid` | provisioning details | |
| `id_caixa_ftth`, `porta_ftth`, `id_projeto` | splitter box / port / map project | → `rad_caixa_ftth`, `df_projeto` |
| `id_radpop_radio_porta` | PON interface | read-only → `radpop_radio_porta_fibra` |
| `ip_gerencia`, `login_onu_cliente`, `senha_onu_cliente`, `porta_telnet_onu_cliente`, `porta_web_onu_cliente`, `perfil_onu_cliente`, `script_onu_cliente` | ONU management | **`senha_onu_cliente` secret** |
| `radpop_estrutura` | own infrastructure (not a customer) | REQ, S/N |
| `onu_rede_neutra` | neutral network ONU | read-only S/N |
| `id_hardware`, `id_ramal` | → `rad_hardware`, `voip_sippeers` | |
| address fields, `latitude`/`longitude`, `id_condominio` | location | |

Customer check (used in production): `{"qtype":"radpop_radio_cliente_fibra.id_contrato","query":"<id_contrato>","oper":"=","page":"1","rp":"5","sortname":"radpop_radio_cliente_fibra.id","sortorder":"desc"}`
→ take `registros[0]` (newest ONU). ⚠ Insert/update/delete change the OLT inventory; most changes only reach the OLT
when a "Gravar" button is pressed, but treat every edit as service-affecting.

## `radpop_radio_cliente_fibra_perfil` — ONU provisioning profiles (Perfis cliente fibra)
Operations: list / insert / update / delete. All fields REQ: `fabricante_modelo` (OLT driver codes, same family as
`radpop_radio.fabricante_modelo`, e.g. `SMARTOLT`, `HW`, `ZTE`, `FH`), `nome`, `comando` (script template with
placeholders like `#pon_id#`). The `id` becomes `radpop_radio_cliente_fibra.id_perfil`.

## `fh_onu_nao_autorizadas` — ONUs seen by the OLT but not authorized (ONU não autorizada)
Operations: list. Fields: `Chassi`, `slotno`, `ponno`, `mac` (serial), `dt` (seen at), `id_pop`, `id_olt` →
`radpop_radio`. List per OLT with only `grid_param`:
```json
{"grid_param":"[{\"TB\":\"id_olt\",\"OP\":\"=\",\"P\":\"<id_olt>\"}]"}
```
(the generic `qtype: fh_onu_nao_autorizadas.id` listing also works).

## Other network tables
| Table | Purpose (UI label) | Ops | Key fields / notes |
|---|---|---|---|
| `radpop_olt_slot` | OLT slots (Interface slot) | L/I/U/D | REQ `id_transmissor` → `radpop_radio`, `numero_slot`, `portas`; `descricao` |
| `radpop_radio_porta_fibra` | PON interfaces (Interface Fibra) | L/I/U/D | REQ `id_pop_radio` (OLT), `id_slot`, `numero_pon`; `interface`, `fabricante`, `potencia_pon`, `potencia_limite`, `vlan_*`. Official listing uses `qtype: radpop_radio_porta.id` (table alias quirk) |
| `radpop_radio_cliente` | radio (wireless) customers (Cliente rádio) | L/I/U/D | REQ `id_pop_radio` → `radpop_radio`, `id_pop_radio_porta` → `radpop_radio_porta`, `mac`; `id_radusuarios` → `radusuarios`; telemetry `sinal`, `ccq`, `tx`, `rx`, `noise`, `signal_to_noise`, `distance`, `uptime`, `lastip`, `airmax_*` |
| `radpop_radio_cliente_fibra_historico` | ONU power history (Histórico de potenciação) | L/D | filter by ONU id (field name not in sources; inspect a row), sort `id desc` |
| `radpop_ocorrencias` | transmitter incidents/solutions (Ocorrências/Soluções) | L/I/U/D | REQ `transmissor` (Postman: → `radpop_radio`; wiki: → `radpop`), `data` `DD/MM/AAAA`, `problema`; `solucao` |
| `radauth_nas` | authorized concentrators / Radius clients (Concentradores autorizados) | L/I/U/D | `shortname` (description), `nasname` (IP), `secret` (**secret**), `ports` (default 1814), `type`, `server`, `community`, `description`. ⚠ wrong values break authentication for every customer on that NAS |
| `auth_usuarios` | equipment access users (Usuários auth) | L/I/U/D | `descricao`, `login`, `senha` (**secret**), `opcao` `ssh`/`winbox`, `grupo_usuarios` `full`/`read`/`write` |
| `radgroupreply` | Radius reply attributes per group (Resposta de grupo) | L/I/U/D | REQ `groupname`, `attribute`, `op` (default `=`), `value`; `prio`, `id_plano` → `radgrupos` (read-only) |
| `radusergroup` | plan x login mapping (Planos x Logins) | L/D | `id_usuario` → `radusuarios`, `username`, `groupname`, `priority` (default 1). Maintained by IXC; don't edit |
| `rad_hardware` | equipment models | L | `tipo` `R`=Rádio, `F`=Fibra, `hardware`, `ativo` S/N |
| `acs_device_grid` | ACS / TR-069 devices (Dispositivos acs) | L | listing uses `qtype: acs_device.id`; device id is the input of `botaoAjax_30774` |

## InMap (fiber map) — `df_*`, `rad_caixa_ftth`, `elemento_arquivos`
| Table | Purpose (UI label) | Ops | Key fields / notes |
|---|---|---|---|
| `df_projeto` | map project (Projetos) | L/I/U/D | REQ `nome`, `latitude`, `longitude`, `zoom` (16), `status` `A`=Ativo/`I`=Inativo; `id_filial`, `cor_mapa` |
| `df_elemento` | map elements; filter `df_elemento.tipo` | L/I/U/D | `tipo`: `CA`=Caixa de emenda, `CS`=Caixa subterrânea, `CB`=Cabo, `PT`=Poste, `AR`=Região de cobertura, `RN`=Região de rede neutra (the Postman insert example for RN sends `AR`; use `RN`). REQ `id_projeto` → `df_projeto`, `id_tipo_elemento` → `df_tipo_elemento`, `descricao`, `observacao`, `preco_unidade`; optional `latitude`/`longitude`, `codigo_identificador` (box style, CA), `comprimento` + `ativo` (CB), `total_caixas` + `ativo` (RN) |
| `df_tipo_elemento` | element types | L | id for `id_tipo_elemento` |
| `df_elemento_coordenada` | element coordinates (paths of cables/regions) | L | filter by element |
| `rad_caixa_ftth` | service boxes / splitters, CTO (Caixas de atendimento) | L/I/U/D | REQ `descricao`, `id_projeto`, `id_transmissor` → `radpop_radio`, `codigo_estilo_caixa` (color code: `7eTTWpDR` Azul, `1Pr4jX4X` Verde, `8PbLzK3P` Amarela, `9S83YSCh` Branca, `5T4gmUHG` Vermelha, `752EWQuj` Laranja, `3HHYsgRp` Cinza, `50r7nh0u` Preta (padrão), `ASydas32` Roxa, `a8sFy8ff` Rosa, `AssUd3h7` Marrom, `AhsuSS1u` Azul claro, `LIgAKPfY` Azul escuro, `YveVV4Ka` Lilás, `H63QbvyX` Limão, `w5bHIgOc` Verde escuro); `tipo` `P`=Própria/`N`=Neutra/`A`=Ambas, `id_interface` → `radpop_radio_porta_fibra`, `id_tecnologia` → `rad_caixa_ftth_tecnologia`, `capacidade`, `status` `A`/`I`, address, `id_cidade` |
| `elemento_arquivos` | images attached to boxes/elements | L/I/D | insert is **multipart form-data**: `descricao`, `local_arquivo` (file), `id_elemento`, `tabela` |

## VoIP platform
| Table | Purpose (UI label) | Ops | Key fields / notes |
|---|---|---|---|
| `voip_sippeers` | customer SIP lines / extensions (Ramal SIP - Clientes) | L/I/U/D | REQ `id_contrato` → `cliente_contrato`, `id_integracao` (VoIP integration id in IXC), `ativo` S/N, `use_area_code` S/N, `tipo_linha_sip` `N`=Normal, `P`=Portabilidade entrada, `S`=Portabilidade saída; `name` (extension), `secret` (**secret**), `callerid` (binagem), `tarifa` → `tarifas_grupos`, `id_plano_sip` → `planos_voip`, `id_perfis_voip` → `perfis_voip`, `calllimit`; registration snapshot `fullcontact`, `ipaddr`, `port`, `regseconds`, `useragent`. Hidden fields `tipo_linha_sip`, `recharge_settings` (`N`), `dia_fechamento` (`0`) must be sent or the insert returns "Erro ao processar". Platform-specific fields per integration: Flux (`id_subscriber_integration`, `id_sip`), Magnus Billing (`plano_magnus`, `accountcode`), SaperX (`saperx_*`: `saperx_tipo` 1=Pré-pago/0=Pós-pago, `sapex_plano_tipo` scm/stfc/customroute, LC/LDN/LDI/VC1-3 flags 1/0), Zeus (`plano_zeus`, `grupo_plano_zeus`, `tech_prefix_zeus` 1111/2222/5555/7777/0, `bloquear_ligacoes_*_zeus` S/N), Summit (`summit_bid_type` TERMINAL/TRUNK, `plano_summit`, `categoria_summit`), Sippulse (`sippulse_*`, `ddd`, `ddi`), VSC (`vsc_*`, `billing` C/D/L). ⚠ insert/edit provisions on the external platform and affects billing |
| `planos_voip` | VoIP plans | L/I/U/D | REQ `descricao`, `id_plataforma` |
| `tarifas_grupos` | call rate plans (Plano de tarifas) | L/I/U/D | REQ `nome`, `id_produto_ligacoes` → `produtos`; `ddd`, `ddi`, `dt_ini_vigencia`/`dt_fin_vigencia` `DD/MM/AAAA`, franchise `id_produto_franquia`, `franquia_valor`, `franquia_tempo_segundos`, `id_tarifa_franquia` → `tarifas`. ⚠ money |
| `cdr` | call detail records (Registros de chamadas) | L/I/U/D | `id_sip` (line), `clid` (extension), `calldate` `YYYY-MM-DD hh:mm:ss`, `src`, `dst` (dialed), `destino` (normalized), `duration` (total s), `billsec` (billed s), `id_tarifa`, `tp_chamada`, `custo` (buy), `valor_user` (sell), `tarifado` S/N, `lastapp` (`Dial`/`Hangup`/`Set`), `disposition` (`ANSWERED` — Postman shows `ANSWERE` —, `BUSY`, `NO ANSWER`, `FAILED`), `importado` S/N, `id_fatura`, `recordingfile`, `did`, `uniqueid`. Read only in practice; edits change billing |
| `visualizar_range_numeros` | registered number ranges (Range) | L | listing of number blocks (`range_terminais_lista`) |

## MVNO (mobile)
| Table | Purpose (UI label) | Ops | Key fields / notes |
|---|---|---|---|
| `linha_mvno` | mobile lines (Assinantes) | L/I/U/D | REQ `id_integracao` → `configuracao_mvno` (MVNA: TGN, TIP, Telecall, Americanet, EAI, Surf, Contel, brazmovel, playmovel, tatelecom, Bora, Unifique), `id_contrato` → `cliente_contrato`, `esim` S/N, `portabilidade` S/N, `api` (`A`=Na API e no IXC, `I`=Apenas no IXC); `id_prod_ixc_mvno` → `produtos_ixc_mvno`, `simcard` (ICCID), `ddd_telefone`, `numero_telefone`, `msisdn`, `status_linha` (`A`=Ativo, `BR`=Bloqueio roubo, `BP`=Bloqueio perda, `BA`=Bloqueio parcial, `I`=Inativo, `BI`=Bloqueio uso indevido, `BT`=Bloqueio total, `C`=Cancelada, `AA`=Aguardando ativação), `status_portabilidade` (`A`=Aguardando, `R`=Recusado, `CO`=Concluído, `CA`=Cancelado), `tipo_numero` (1=Normal, 2=Gold, 3=DID Móvel, 4=M2M, 5=M2M Especial, 6=Teste, 7=QA), `dia_recorrencia`, `link_esim`, `operadora_origem` → `operadoras_linha_mvno`, `login`/`senha` (**secret**). ⚠ with `api=A` inserts/edits are pushed to the carrier: activating, blocking or cancelling a real phone line |
| `produtos_ixc_mvno` | IXC product ↔ MVNO plan mapping | L/I/U/D | REQ `id_plano_integracao` (→ `planos_mvno`), `id_produto_ixc` → `produtos`, `tipo_referencia` (`C`=Contrato, `A`=Assinatura; Postman also shows `S`/`N`), `ativo` S/N; `id_integracao` → `configuracao_mvno` (when C), `id_assinatura_integracao` (when A) |
| `configuracao_mvno` | MVNO integration config | — | holds carrier credentials (`token`, `client_secret`); never read for display |

---

[Radius access and sessions](network-radius.md) · [Network actions](network-actions.md) · [Network workflows](network-recipes.md)
