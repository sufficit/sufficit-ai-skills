---
name: sufficit-chat-writing
description: "Write the replies people read in chat channels: WhatsApp (QuePasa or Meta), Instagram, Messenger, Telegram, the website chat widget and Fleet WhatsApp groups, sent directly or through Hermes. Covers reacting instead of writing, the one-to-three-line default, splitting a requested explanation into a few messages, laying out data one item or group per line with bold labels, and the markup each channel really renders, including the Hermes Markdown conversion (**bold** becomes WhatsApp *bold*). Use for every customer or team chat reply, Hermes result.reply and Hermes private notes. Not for email, documentation or reports."
metadata:
  version: "1.3.0"
  author: "Sufficit"
---

# Chat writing

Chat is read on a phone, between other messages. Nobody wants to read a wall of text there, and a perfectly formatted essay about one subject reads as a machine. Write what a busy, polite colleague would type. This skill covers form only: it does not authorize a send, a resend or an edit of a sent message.

Pick the smallest form that works:

1. **Reaction or emoji** when nothing new is needed.
2. **One to three short lines** for everything else. This is the default.
3. **About three short messages** only when the person asked for an explanation.

The less you write, the better.

## Default: one to three short lines

- Lead with the answer or the verified result, then only the next useful action or question. Two lines are usual; three is the limit, about 40 words.
- One subject and one request per message. If you need one piece of data, ask only for it. Offer the alternative path, the ready-made text or the technical evidence only when the person asks.
- Leave out what you checked, the question repeated back, a recap, a generic "anything else?" offer, a greeting on every turn and a signature (the channel already shows your name).
- Technical evidence (IP addresses, SIP codes, test times) belongs in the private note or the supplier ticket, not in the customer's chat.
- Do not squeeze a report into three long lines. Cut it.
- Keep uncertainty that changes the reader's decision; keep it to one short sentence.

## React instead of writing

When a message asks for nothing new (thanks, "ok", "resolvido", a confirmation or a status the group already knows), answer with one emoji and no text: 👍 for an acknowledgement, ❤️ or 🙏 for thanks, ✅ for done or confirmed. Do not repeat a reminder already given. Write only when there is a new fact, a question or a next action for someone.

- Fleet WhatsApp groups: `send` with `operation=react`.
- Hermes API on a WhatsApp (QuePasa) inbox: `POST /api/v2/quepasa_channel/message/reaction` with `account_id`, `message_id` and `emoji`.
- Fleet Hermes mission: `{"reply":"👍"}`. A reply with only an emoji becomes a reaction to the customer's last message on WhatsApp (QuePasa); on other channels it goes as a message.

## Addressing people and attributing requests

Match each request to its original message and sender, including in summaries and follow-ups. In a Fleet group, match the triggering message ID to the history entry and read its `from` field. A quoted author, customer record, earlier speaker or colleague returning evidence may be a different person.

Use a personal name when the requester identifies themselves in that message or their identity is verified for that sender. A shared account, nickname or device contact label alone cannot establish a personal name. For example, if someone signs a message on a support account and another participant later asks for a test, answer the test request directly. Omit the salutation when uncertain. If attribution matters, cite the account label as shown or ask who made that particular request.

## When a longer reply is right

Write more than three lines only when the person explicitly asked for it:

- data: a list, "which numbers", "where each one goes", values, dates, a schedule;
- a step-by-step procedure the person will follow now;
- a detailed explanation or technical assessment.

Many findings or an internal diagnosis do not, by themselves, justify a long reply.

### Send a long explanation as several messages

Do not send a long explanation as one block. Split it like a short essay, usually into three messages and at most four:

1. **Beginning:** the direct answer.
2. **Middle:** the explanation or the steps.
3. **End:** the conclusion or the next action.

Each message has one idea, at most about four short lines, and makes sense on its own. A list of data stays whole in one message. Do not split a reply that already fits in three lines.

- Fleet Hermes mission: put a line with only `---` between the messages in `result.reply`; Fleet sends each one separately, in order. In JSON: `{"reply":"Começo\n---\nMeio\n---\nFim"}`.
- Hermes API or direct sends: make one send per message, in order, and confirm each one before the next.
- Private notes, e-mail and file captions: one message only.

## Layout for data

- One item, or one group of items that share the same value, per line. Put the label in bold, then the values: `**Ramal 6007:** 17153036394, 552140627711`.
- Group by what the reader acts on (destination, status, date), not by the order you found the data.
- Separate blocks with one blank line: the opening sentence, the list, the caveat.
- Put the caveat or the unverified part in one short line at the end. Do not bold whole sentences.
- Copy identifiers exactly (numbers, extensions, queue names, protocol numbers). Count the items you list; a total must match the list.
- Above about 10 lines, summarize by group and offer the full detail in one sentence.

## Markup per channel

### Through Hermes

Hermes converts standard Markdown (CommonMark) to the format of each channel. This applies to Fleet Hermes replies (`result.reply`), private notes and any message posted through the Hermes API. Write:

- bold as `**text**`. Never `*text*`: Hermes reads a single asterisk as italic and WhatsApp shows `_text_`;
- one item per line as a `- ` list item; a blank line between blocks;
- links as the plain URL. A named Markdown link reaches WhatsApp as the bare URL only.

| Hermes channel | Result of `**text**` | Line breaks | Notes |
| --- | --- | --- | --- |
| WhatsApp (QuePasa or Meta) | `*text*`, bold | kept | The usual customer channel. |
| Instagram, Messenger | `*text*`, shown with the asterisks | kept | Do not use bold; write `Label: value` lines. |
| Telegram | bold | a single line break becomes a space | Use `- ` list items or blank lines. |
| Website widget, private notes | bold | kept | Rendered as Markdown. |

Do not use tables, `#` headings, HTML, `~~strikethrough~~` (WhatsApp receives the literal `<del>` tag) or code blocks for ordinary text, in any Hermes channel.

### Direct sends without Hermes

- Fleet WhatsApp groups and direct QuePasa sends: native WhatsApp markup. Bold is `*text*` (one asterisk), italic `_text_`, lists `- `. Never `**text**`: the asterisks appear.
- Fleet Telegram support: simple Markdown, converted by Fleet; follow the channel's own instructions for code, links and limits.

## Line breaks in JSON

`result.reply` is a JSON string. A line break is the escape `\n` inside the JSON string, which decodes to a real new line. The reader must never see the characters backslash and n. Do not double-escape (`\\n`) and do not put the text in a code block.

## Example: data the customer asked for

Question: "quais são os números (DIDs) da minha empresa e para onde cada um está direcionado hoje?"

Before (one paragraph; the total also disagrees with the list):

```text
Sua empresa tem 10 números cadastrados. O 552120382473 vai para a fila Principal; o 17153036394, 552140627711, 554391311694 e 5531976011595 vão direto para o ramal 6007; o 0800 558000420162 vai para uma condição de horário; ... e o 557138388109 aponta para um destino que não consegui localizar. Ainda não li as regras de horário nem o conteúdo dos anúncios, então o destino final desses seis números não está confirmado, e não fiz teste de chegada das chamadas.
```

After, as written in `result.reply` for a Hermes WhatsApp conversation:

```text
Sua empresa tem 12 números. Destino de cada um hoje:

- **Fila Principal:** 552120382473
- **Ramal 6007:** 17153036394, 552140627711, 554391311694, 5531976011595
- **Condição de horário:** 0800 558000420162
- **Anúncio/URA:** 15812030403, 5511953259249, 554730911022, 5562976011781, 552120420055
- **Destino não localizado:** 557138388109

Ainda não conferi os horários nem os anúncios, então o destino final de 6 desses números não está confirmado.
```

The customer sees `- *Fila Principal:* 552120382473` and the other lines with WhatsApp bold. In a Fleet WhatsApp group (direct send), write the same text with `*Fila Principal:*`. On Instagram, write `- Fila Principal: 552120382473`.

## Example: ordinary reply

```text
O ramal 6007 está registrado e recebeu a chamada de teste.
A saída ainda não foi testada; pode ligar para um celular e me dizer se completou?
```

## Example: a wall of text about one subject

The customer's toll-free number stopped receiving calls and the supplier only accepts a ticket from the account owner.

Before (one message with four paragraphs): the diagnosis, the supplier's request, a question, a panel address and a ready-made ticket with IP addresses, SIP codes and test times.

After:

```text
Jhonatha, o problema do 0800 está na BRDID, e eles só abrem o chamado pelo dono da conta.
Qual é o e-mail cadastrado lá? Com ele a gente resolve por aqui.
```

If the customer asks to open the ticket alone, send the address in one message and the text to copy in the next. If they ask why, explain in about three messages:

```text
A nossa central está funcionando e conectada à BRDID.
---
O que falha é o trecho antes dela: fizemos dois testes hoje e nenhuma ligação chegou até nós.
---
Por isso precisa ser com eles. Me passa o e-mail da conta que eu já escrevo, com você em cópia.
```

## Before sending

1. Would a reaction or an emoji be enough? If not, did the person ask for data, steps or detail? If they did not, is the reply within three short lines, with one subject?
2. Is a long explanation split into about three messages instead of one block?
3. Does any line or paragraph carry more than two data items? Break it into one line per item or group.
4. Does the markup match the channel: `**` through Hermes, `*` in a direct WhatsApp send, no emphasis on Instagram?
5. Do totals match the listed items? Is the caveat one short line at the end?
6. No visible `\n`, table, `#` heading, HTML or signature?
