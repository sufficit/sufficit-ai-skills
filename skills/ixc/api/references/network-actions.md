# IXC network actions

[Module index and precautions](network.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Never display or log credentials.

All actions: no `ixcsoft` header, JSON body, response `{"type":"success"|"error","message":"…"}` (check `type`;
HTTP 200 on errors). Some buttons return script text or HTML in `message` (inferred for "Visualizar script").

## `desconectar_clientes` — disconnect a login's current session (Desconectar Login) ⚠
`POST /desconectar_clientes`, body `{"id": "<radusuarios.id>"}`. Same as UI Provedor → Logins → Editar →
Desconectar. IXC sends a Radius disconnect/CoA to the concentrator; the customer's connection drops and the router
re-authenticates (normally back in seconds if the login and contract are OK). Effect: write, network access.
- Which id: the official collection and IXC's n8n node attach this action to resource `radusuarios` with field `id`,
  which in IXC buttons is the record id, so send **`radusuarios.id`**. A Sufficit customer flow sends the login
  text (`registros[0].login`) instead; that is unverified. Prefer the numeric id; if it returns `type: error`, report
  the message rather than retrying blindly with the other form, and only try the login text if the user accepts.
- Use it after changing plan/IP/MAC so the new settings apply, or to force a reconnect. Never in bulk.

## `radusuarios_25452` — clear the login's bound MAC (Limpar MAC) ⚠
`POST /radusuarios_25452`, official body `{"get_id": "<radusuarios.id>"}` (n8n node also uses `get_id`). A
Sufficit flow sends `{"id": …}`; if that returns error, use `get_id`. Effect: write; clears `radusuarios.mac` so the
next device to connect is learned (needed after a router/ONU swap when `relacionar_mac_ao_login` pins the MAC).
Usually followed by `desconectar_clientes`.

## Other `radusuarios` buttons
`atualiza_wifi` (likely pushes Wi-Fi SSID/password to the CPE, inferred) and `botao_rel_24730` (a report) exist in
IXC's n8n node with no body documented. Do not call without a confirmed body.

## `desbloqueio_confianca` — trust unblock of a contract (Desbloqueio confiança) ⚠
Official form: `POST /desbloqueio_confianca`, body `{"id": "<id_contrato>"}` (Postman comment: "ID do Contrato").
Same as Contrato → Status de Acesso → Desbloqueio confiança. Releases a contract blocked for late payment for a
period without payment ("in trust"). Effect: write, network access (restores the end customer's internet) and
collections policy.
- Sufficit flows also sent it as `PUT /desbloqueio_confianca` with the body and as `PUT /desbloqueio_confianca/<id>`
  with `{"id": <id_contrato>}`; prefer the documented POST.
- IXC enforces per-contract rules configured in the installation (how many days, how often): `cliente_contrato.desbloqueio_confianca`
  (`S`=Habilitado, `N`=Desabilitado, `P`=Padrão), `desbloqueio_confianca_ativo` (S/N, currently in a trust unblock),
  `restricao_auto_desbloqueio` (S/N) with `motivo_restricao_auto_desbloq`, `dt_ult_des_bloq_conf` (last use). A refusal
  comes back as `type: error` with the reason (limit reached, not allowed); relay it, never loop.
- Afterwards read the contract (`status_internet` should leave `CA`/`CM`/`FA`) and the login (`online`). If the
  customer stays offline, `desconectar_clientes` forces re-authentication.

## Fiber ONU buttons (all bodies use the `radpop_radio_cliente_fibra.id`)
| Endpoint | UI button | Body | Effect / risk |
|---|---|---|---|
| `botao_gravar_dispositivo_22408` | Integração OLT → Gravar no dispositivo | `{"id": "<id_cliente_fibra>"}` | ⚠ writes the ONU config (profile, VLANs, service-port) to the **OLT**; completes authorization |
| `radpop_radio_cliente_fibra_22407` | Integração OLT → Visualizar Script | `{"id": …}` | read; returns the OLT script that would be applied |
| `botao_excluir_dispositivo_22434` | Integração OLT → Excluir dispositivo | `{"id": …}` | ⚠ destructive: removes the ONU from the OLT; customer loses service until re-authorized |
| `radpop_radio_cliente_fibra_24700` | Integração ONU → Gravar na ONU | `{"id": …}` | ⚠ writes configuration into the ONU itself (WAN/Wi-Fi), may restart services |
| `radpop_radio_cliente_fibra_22952` | Integração ONU → Alterar credenciais do dispositivo | `{"id": …}` | ⚠ changes the ONU management credentials |
| `radpop_radio_cliente_fibra_24699` | Integração ONU → Resetar ONU | `{"id": …}` | ⚠ destructive: factory reset; customer offline until re-provisioned |
| `radpop_radio_cliente_fibra_24701` | Integração ONU → Visualizar script ONU | `{"id": …}` | read |
| `radpop_radio_cliente_fibra_26379` | Integração ONU → Reboot ONU | `{"id": …}` | ⚠ reboots the ONU (a few minutes offline) |
| `radpop_radio_cliente_fibra_28120` | Integração ONU → Libera acesso web | `{"id": …}` | ⚠ enables remote web access to the ONU |
| `botao_rel_22991` | Potência / Resumo ONU | `{"id": …}` | read on the OLT; returns current power/summary and refreshes `sinal_rx`/`sinal_tx`/`data_sinal` (inferred). Safe diagnostic |
| `sincronizar_olt_22397` | Sincronizar ONU | `{"transmissor": "<id_olt>"}` | write (inventory): syncs the OLT's ONU list into IXC; heavy on big OLTs |
| `radpop_radio_cliente_fibra_28571`, `radpop_radio_cliente_fibra_29661` | unmapped | unknown | do not call |

## `fh_onu_nao_autorizadas_22396` — authorize a pending ONU (Autorizar ONU) ⚠
`POST /fh_onu_nao_autorizadas_22396`, body `{"get_id": "<fh_onu_nao_autorizadas.id>"}`. Creates the fiber customer
record for that ONU (the `id_cliente_fibra` used in the next steps). Effect: write. `autorizar_onu` and
`select_id_olt` also appear in IXC's n8n node as unmapped helpers; use the documented `_22396` flow.

## `botaoAjax_30774` — push Wi-Fi data to the device via ACS (Enviar dados acs wifi) ⚠
`POST /botaoAjax_30774`, body `{"id": "<id>"}` (ACS device id from `acs_device_grid`, inferred). Sends SSID/password
to the CPE over TR-069; Wi-Fi clients disconnect and must reconnect.

## `viabilidade_tecnica` — technical viability (Viabilidade técnica)
`POST /viabilidade_tecnica`. Two forms: by address `{"endereco","numero","bairro","cidade","estado" (REQ, UF
sigla),"cep"}` or by point `{"latitude": "-16.302805", "longitude": "-39.024840"}` (both REQ). Read. Requires the
InMap module and the "Autoviabilidade" feature enabled; otherwise returns an error. Use for "do you serve my
address?" pre-sales.

## `consultar_regiao_manutencao` — is a point inside a maintenance region (Consultar Região de Manutenção)
`POST /consultar_regiao_manutencao`, body `{"latitude": "…", "longitude": "…"}` (both REQ). Read. Use to tell a
customer that an outage is a known maintenance in their area.

## `bloquear_desbloquear_sip` — block / unblock a SIP line ⚠
`POST /bloquear_desbloquear_sip`, body `{"get_id": "<voip_sippeers.id>"}`. Toggles the line state (read the line
first to know which way it goes). Affects the customer's phone service. `chamada_ura` and
`retornar_funcionario_ramal` exist on `voip_sippeers` in the n8n node, unmapped; do not call.

## `rfn_bloqueio_cliente_comodatos_21558` — contracts report with loaned equipment (Relatórios contratos, Comodatos)
`POST /rfn_bloqueio_cliente_comodatos_21558` with `ixcsoft: listar` and the report filter object (`contrato`,
`status`, `tipo_conexao_mapa`, `desbloqueio_confianca_ativo`, `status_comodato`, date ranges…; `T` = todos). Read,
heavy; narrow filters.

---

[Radius access and sessions](network-radius.md) · [Network infrastructure](network-fiber.md) · [Network workflows](network-recipes.md)
