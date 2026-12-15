---
name: sufficit-zabbix-voice-alerts
description: "Help a customer personalize what the Sufficit voice alert call says for each Zabbix problem: the sufficit_speech trigger tag, the parameters the Sufficit webhook sends, the most useful Zabbix macros, ready-made phrases per problem type and how to refresh an integration configured before the tag existed. Use for texto falado do alerta, mensagem da ligação do Zabbix, personalizar a fala do alarme, ligação muda ou falando em inglês. The customer edits their own Zabbix; nothing is stored at Sufficit."
metadata:
  version: "1.0.1"
  author: "Sufficit"
---

# Sufficit voice alerts for Zabbix: custom spoken text

The Sufficit Zabbix gateway turns a Zabbix problem into a phone call that reads a
text aloud in Brazilian Portuguese. By default the call says something like
"Alerta Zabbix. Severidade: Alta. Host: srv-01. <problem name>." Each customer can
replace that text **per trigger**, in their own Zabbix, with a tag. Sufficit keeps
no copy of these texts and the assistant never edits the customer's triggers: it
explains and drafts, the customer applies.

Public, generic explanation for end users: the Sufficit wiki page
[Alertas de monitoramento por ligação](https://wiki.sufficit.com.br/Sufficit/Gateway/Zabbix/alerts.html).

## How it works

1. The integration (`configure_zabbix` on the Blazor Zabbix setup page) creates a
   webhook media type named `Sufficit Voice Alerts — <integration id>` with these
   parameters:

   | Parameter | Value sent | Used for |
   | --- | --- | --- |
   | `URL` | Sufficit callback | where the alert is delivered |
   | `SourceEventId` | `{EVENT.ID}` | event identity |
   | `Host` | `{HOST.HOST}` | default text |
   | `Trigger` | `{EVENT.NAME}` | default text |
   | `Severity` | `{EVENT.SEVERITY}` | default text (spoken in Portuguese) |
   | `Subject` | `{ALERT.SUBJECT}` | default text |
   | `Message` | `{ALERT.MESSAGE}` | default text |
   | `Speech` | `{EVENT.TAGS.sufficit_speech}` | **custom text** |

2. When the problem's trigger has a tag named **`sufficit_speech`**, Zabbix expands
   the macros inside its value and the call says **only that text**.
3. Without the tag Zabbix sends `*UNKNOWN*`; the gateway then uses the default text.
   Blank or unexpanded values also fall back to the default.

The tag name is a technical identifier and stays in English. The text inside it is
what the person hears, so write it in Portuguese.

## Where the customer puts it

In Zabbix: **Data collection → Hosts (or Templates) → Triggers → the trigger → Tags**,
add `sufficit_speech` with the text as value. Putting it in a **template** trigger
applies to every host using that template. Tags set on the host or template level
are inherited by its problems too, which is useful for one text per equipment type.

## Useful macros

| Macro | What it says |
| --- | --- |
| `{HOST.NAME}` | visible host name (prefer it over `{HOST.HOST}`, the technical name) |
| `{EVENT.NAME}` | problem name as shown in Zabbix |
| `{EVENT.SEVERITY}` | severity in the Zabbix language (may be English) |
| `{ITEM.LASTVALUE}` | last collected value, with unit |
| `{ITEM.NAME}` | item name |
| `{EVENT.DATE}` / `{EVENT.TIME}` | when the problem started |
| `{EVENT.DURATION}` | how long it has lasted |
| `{HOST.IP}` | host address (avoid: hard to understand by voice) |

Zabbix only expands macros it supports in tag values for that event; test with a
real or forced problem.

## Ready-made phrases

- Power: `Atenção: o nobreak {HOST.NAME} está sem energia da rede. Tensão de entrada {ITEM.LASTVALUE}.`
- Generator: `O gerador {HOST.NAME} foi ligado. Verifique o fornecimento de energia.`
- Link: `O link de internet {HOST.NAME} está fora do ar desde {EVENT.TIME}.`
- Server: `O servidor {HOST.NAME} não responde. Problema: {EVENT.NAME}.`
- Disk: `O disco do servidor {HOST.NAME} está quase cheio: {ITEM.LASTVALUE} de uso.`
- Temperature: `Temperatura alta na sala de equipamentos: {ITEM.LASTVALUE}.`

## Writing for the ear

- One or two short sentences; the call can be answered in a noisy place.
- Say what happened and what to do; skip codes, IPs and long identifiers.
- Avoid abbreviations the voice may spell out (write "por cento" instead of "%"
  when the unit is not attached to a value).
- Keep it well under 1000 characters; longer texts are cut.
- Never put passwords, tokens or personal data in a tag.

## Integrations configured before the tag existed

The `Speech` parameter is added by `configure_zabbix`. For an integration configured
earlier, run the configuration again on the Blazor Zabbix setup page (it updates the
managed media type), or add the parameter `Speech` = `{EVENT.TAGS.sufficit_speech}`
to the media type and `speech: params.Speech` to its webhook payload by hand.

Calling `POST /Gateway/Zabbix/Automation/Configure` directly: send the integration
`id` and **always** the stored `minimum_severity` (snake_case, read it first with
`GET /Gateway/Zabbix/Automation?id=`). Omitting it applies the default 3 (Average)
and lowers the customer's action threshold. The Blazor page always sends it.

On the Blazor Zabbix setup page the assistant has the read-only ability
`speech_text_guide`, which returns this same guide in short form.

## Troubleshooting

- Call says the default text: the trigger has no `sufficit_speech` tag, the tag name
  is misspelled, or the media type lacks the `Speech` parameter.
- Call reads a macro literally: that macro is not supported in this context; replace it.
- Severity heard in English inside a custom text: `{EVENT.SEVERITY}` comes from the
  customer's Zabbix language; write the level in words instead.
