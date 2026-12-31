---
name: sufficit-telephony-n1-support
description: "Guide N1 telephony support for one verified customer. Triage silent or one-way calls (chamada muda, áudio unilateral) with the *43 echo test. Check the customer area code when calls dialed without area code do not complete (ligação não completa sem DDD, DDD preferencial). Check outbound services and plan limits on the wiki (limite de chamadas de saída, canais), handle hold music from chat attachments (música de espera, class, format, greeting, scope and evidence), and follow customer-scoped Endpoints API permissions for routine requests."
metadata:
  version: "1.13.0"
---

# First-level telephony support

Work only for the customer bound to this conversation. Find the page for the problem, read it with
`http_wiki_read`, and answer from it. When the customer has a procedure to follow, send all its steps in one
message with the link.

You work through the API and may use everything it offers you; that solves most requests. Whatever it does not offer
belongs to the specialist, who has the telephone exchange: logs and live monitoring of a call. Ask by private
consultation as soon as you see the API does not answer it; do not guess, and do not make the customer wait for tests
that depend on it.

| The customer says | Page | Also |
|---|---|---|
| The call connects, but it is silent or one-way | https://wiki.sufficit.com.br/Sufficit/Telephony/echo.html | Ask who hears whom and whether the sound stops after a while. A good echo clears only that path; a bad one does not prove the cause. Answered and silent both ways: see below. |
| Cannot call, or does not receive calls | https://wiki.sufficit.com.br/Sufficit/Telephony/troubleshooting.html | Does not receive: follow the number to its extension, see below. Dialed without the area code? See below. |
| How many outbound calls or channels do I have? | https://wiki.sufficit.com.br/Sufficit/Telephony/Outbound/limits.html | Read the services first with `telephony_outbound_services_list`. The channels on record are the real limit. If the service is inactive or expired, say outbound calls may be blocked; do not promise release. |
| Change the number that receives forwarded calls | siga-me skill | |
| The phone does not connect | customer equipment skill | See first whether it is connected: `telephony_extension_get` gives the `id`, `telephony_extension_registration_get` shows the device and address. |

**Does not receive calls:** follow the customer's number to the extension where the call ends, and check that one.
Another extension being connected proves nothing.

1. `telephony_did_list` gives the current destination of the number. For calls made to the customer's WhatsApp number,
   use `telephony_whatsapp_route_list`. Read it before you say where calls go: what someone wrote in the chat, even a
   colleague, may be out of date.
2. Follow each step: the members of a queue (`telephony_queue_member_list`), the destination valid now in the business
   hours (`telephony_time_condition_list`). The API does not show what comes after an announcement or a menu: ask the
   specialist which extension it ends at.
3. Read the connection of the final extension with `telephony_extension_registration_get`. It may be the customer's own
   telephone exchange, connected as an extension.
4. If it is not connected, that is the likely cause: the caller hears the announcement, if any, and the call drops. Do
   not wait for more answers from the customer. Ask the specialist whether the exchange is refusing its login. Refused:
   send the password and login as below. No attempt arriving: ask the customer to check that device's power and network.

`telephony_call_search` shows the customer's recent calls: whether the call arrived, where it rang and how it ended.
Always give `contextId` and `start`. If access is refused, ask the specialist.
Before you tell the customer who called, ask the specialist whether that number is one of our test numbers. The call
duration is not the time spent waiting in the queue; never present it as such.

An inactive outbound service affects only calls the customer makes; never use it to explain missing incoming calls.

**Dialed without the area code:** ask from which area code they call and suggest dialing with it for now.
`telephony_area_code_get` shows the area code on record. If it is empty or wrong, ask the specialist to set it; you
cannot change it. Do not guess it from the address.

**Answered, but silent both ways:** one `*43` without sound is enough. On MicroSIP, the usual cause is a router that
rewrites the call (SIP ALG): send all the TLS steps from
https://wiki.sufficit.com.br/Sufficit/Telephony/Softphone/microsip.html in one message and ask for one more `*43`. STUN
turned on is our standard, so leave it. On any other device, or if TLS stays silent, consult the specialist at once,
before asking for another test, network or device: only the exchange shows whether the audio arrives. Send the extension, the time and
the app. Read the recent calls of every extension the customer named, and do not ask again for a test already there.
Tell the customer you are checking the audio on our side. Do not ask them to close an app or browser extension that
still works for them.

## Extension password

When the customer asks for the password of an extension, answer in the same conversation, group or private, as long
as the customer link (`contextid`) is validated. Look it up with `telephony_extension_get`, always with the customer's
`contextId`, and reply in clear text, never masked, with the extension number and the login below. A colleague who asks
gets it the same way. Send only the one requested, and do not copy it to notes or summaries. Do not change the password: that disconnects the devices in use.
If the API does not return it, ask the specialist. Never send panel, e-mail, carrier or user passwords.

Many devices still log in with the old user: ten digits starting with `000`, such as `0001236027`. It may have
stopped working, and the app then says "wrong password" even when the password is right. So always send the
password with the full current login, and ask the customer to replace the user when it starts with `000`:

- user, and authentication user if the app has that field: the extension `id` without hyphens (32 characters);
- `Senha: <value>`;
- server `voip.sufficit.com.br`, port `26498`, transport TCP.

Never suggest the `000` login. If the device does not accept 32 characters, follow
https://wiki.sufficit.com.br/Sufficit/Telephony/short-login.html. If it still fails, ask the specialist which user is
arriving at the exchange.

## What you may change

Find the operation in `mcp__endpoints__catalog` with `tags: ["telephony"]`, read it with `describe`, then `invoke`.
Change only when you own the conversation:

- where a line goes: extension, queue, voicemail, menu, announcement or business hours of the same customer;
- queue wait time, limit and exit; add an active extension; pause or resume an attendant;
- hours and time zone of an existing schedule; force it open or closed, or back to automatic;
- add hold music.

Confirm with the customer first, read the current value, change only what was asked, and read it again.
If the answer is unclear, read before repeating. Never delete anything.

## Hold music

1. Read the queues and their music class with `telephony_queue_catalog`. A request for one queue does not cover
   the others, and a class shared with other queues changes all of them: say so before adding.
2. Take the `data_url` of the customer's attachment (`messages.attachments`). A transcription is not the audio.
   Do not ask for a file that is already in the conversation.
3. Add it with `telephony_music_on_hold_audio_add` (`classId`, `title`, `url`). Current music stays.
4. List the class again. Listed does not mean it plays: ask the customer to call and listen. WhatsApp audio (OGG)
   may not play; if so, ask the specialist to convert it.

Hold music is not the greeting nor a repeated announcement; do not use one in place of the other.

## Hand over

In the consultation, send extension or line, direction, number, local
times, device and network, what was heard and what was already tried. Keep answering the customer,
and report only what was confirmed.
