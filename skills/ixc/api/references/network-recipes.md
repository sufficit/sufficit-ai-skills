# IXC network workflows

[Module index and precautions](network.md) · [IXC API](../SKILL.md) · [Request mechanics](requests.md)

Confirm every write with the user. Delete only on explicit request for that record. Never display or log credentials.

1. **Is the customer's internet up?** `cliente` by CPF → `cliente_contrato` by `id_cliente` (check `status_internet`:
   `A` ok, `CM`/`CA` blocked, `FA` overdue) → `radusuarios` by `id_contrato` (`ativo`, `online`, `ip`,
   `ultima_conexao_inicial/final`, `motivo_desconexao`) → if fiber, `radpop_radio_cliente_fibra` by `id_contrato`,
   `sort id desc`, take `registros[0]` and read `sinal_rx` (typical GPON healthy range about -8 to -27 dBm,
   inferred) and `causa_ultima_queda`; optionally `botao_rel_22991` for a fresh reading.
2. **Recent drops**: `radacct` with `qtype radacct.username = <login>`, `grid_param` on `acctstarttime >= <date>`,
   `sortname radacct.radacctid desc`, `rp 20`; report start/stop, `acctsessiontime`, `acctterminatecause`.
3. **Router swapped, customer can't connect** ⚠: confirm with user → `POST radusuarios_25452 {"get_id":"<id>"}` →
   `POST desconectar_clientes {"id":"<id>"}` → re-read `radusuarios` after ~1 min for `online=S` and the new `mac`.
4. **Blocked for late payment, customer promises to pay** ⚠: confirm with the user (this restores access before
   payment) → `POST desbloqueio_confianca {"id":"<id_contrato>"}` → on `success` re-read contract and login; on
   `error` relay the reason (limit/permission). See [financial](financial.md) for the boleto/PIX to send.
5. **Authorize a new ONU** (official order) ⚠:
   1. `radpop_radio` list → pick the OLT `id` (`id_transmissor`).
   2. `radpop_radio_cliente_fibra_perfil` list → pick the profile `id` (`id_perfil`).
   3. `fh_onu_nao_autorizadas` with `grid_param` `id_olt = <OLT id>` → find the ONU by `mac` (serial) → its `id`.
   4. `POST fh_onu_nao_autorizadas_22396 {"get_id":"<pending id>"}` → note the created fiber customer id.
   5. Read that `radpop_radio_cliente_fibra` record, set `id_perfil`, `id_transmissor`, plus `id_contrato`,
      `id_login`, `nome`, VLANs as needed, and `PUT /radpop_radio_cliente_fibra/<id>` with the full object.
   6. Optional: `radpop_radio_cliente_fibra_22407` to preview the script.
   7. `POST botao_gravar_dispositivo_22408 {"id":"<id_cliente_fibra>"}` to write to the OLT; then `botao_rel_22991`
      to confirm signal.
6. **Monthly usage**: `radusuarios_consumo_m` by `id_login`, sort `id desc`, `rp 12`; convert bytes to GB.
7. **Coverage check before sale**: `POST viabilidade_tecnica` with `estado` + `cep` (or lat/long) → if error mentions
   the module, the installation lacks InMap/Autoviabilidade; fall back to `df_elemento` `tipo=AR` regions only if the
   user wants a manual check.
8. **Outage near a customer**: `consultar_regiao_manutencao` with the login's or contract's `latitude`/`longitude`.

---

[Radius access and sessions](network-radius.md) · [Network infrastructure](network-fiber.md) · [Network actions](network-actions.md)
