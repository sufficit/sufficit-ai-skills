# IXC network / provisioning

[IXC API](../SKILL.md) · [Request mechanics](requests.md) · [Safety rules](../SKILL.md#safety-rules)

| Reference | What to look up |
| --- | --- |
| [Radius access and sessions](network-radius.md) | `radusuarios`, traffic, connection history, speed plans and IP pools |
| [Network infrastructure](network-fiber.md) | POPs, OLTs, ONUs, fiber coverage, InMap, VoIP and MVNO |
| [Network actions](network-actions.md) | Disconnect, clear MAC, unblock, authorize ONUs, change Wi-Fi and manage SIP |
| [Network workflows](network-recipes.md) | Check connectivity, access restrictions, signal levels and provisioning |

## Before using this module

Radius logins (PPPoE, Hotspot, IP x MAC, VLAN, IPoE), online status, sessions and traffic, trust unblock, session
disconnect, fiber ONU/OLT and the "authorize ONU" flow, transmitters/POPs, IP pools, speed plans, Radius NAS and
reply attributes, ACS/TR-069, InMap (fiber map, technical viability), the VoIP platform and MVNO mobile lines. Use
this module for any "is the customer's internet up / why is it down / what is their signal" question. Request shapes,
the `ixcsoft: listar` header, `grid_param` and error handling are in [request mechanics](requests.md). Contract
status and blocking live in `cliente_contrato` ([customers](customers.md)); invoices in [financial](financial.md).

Safety rules for this module:
- **Never display passwords or secrets.** `radusuarios.senha`, `senha_router1/2`, `senha_rede_sem_fio*`,
  `senha_wpa2aes`, `radpop_radio.senha`/`senha_anm`, `senha_onu_cliente`, `voip_sippeers.secret`,
  `radauth_nas.secret`, `auth_usuarios.senha`, `linha_mvno.senha` come back in clear text in listings. Drop them
  from anything you show or log. When an update needs the full record (see the PUT warning in
  [request mechanics](requests.md)), pass the stored value back unchanged without echoing it.
- **Actions that change the end customer's service** (marked ⚠ in [network actions](network-actions.md)): disconnect, MAC clear, trust unblock,
  editing `radusuarios`/`radpop_radio_cliente_fibra`, any ONU/OLT button (write, reset, reboot, delete,
  credentials), ACS Wi-Fi push, SIP block/unblock, MVNO line status. Confirm with the user first, state what the
  customer will experience (connection drop, reboot, lost configuration), and never run them in loops or bulk.
