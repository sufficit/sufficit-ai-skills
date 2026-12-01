---
name: sufficit-company-cash-book
description: "Keep the Sufficit company cash book through the corporate API (Finance/CashBook): every receipt and expense of the company money, partners' personal expenses included, by account (Efí, Nubank, Nubank card, Asaas), category and month; recurring bills and their due dates; bank statement import (OFX, Nubank CSV) and the monthly result. Use when asked how much came in or went out, to record or classify an expense, to import a statement, to check which bills are paid or overdue, or to compare receipts with expenses. Use for caixa da empresa, gastos, despesas, saídas, DRE, contas a pagar do mês, vencimentos, extrato do banco, fatura do cartão."
metadata:
  version: "1.2.0"
---

# Sufficit company cash book

The cash book is API only (no screen). Use `sufficit_api_search` to confirm each operation in the live OpenAPI, then
`sufficit_api_call` to run it. Routes are under `Finance/CashBook`. The connected user's credentials are attached
outside the prompt; the API requires an internal manager or administrator.

It replaces the finance spreadsheets: one place for **all** company money, including what the company pays for the
partners. Customer statements and balances are a different system (`fina_financial_records`); never mix them.

## Rules that keep the numbers right

- **Sign:** positive amount = money in, negative = money out. Two decimals.
- **Card:** each card purchase is an expense on the card account. Paying the card bill is a **transfer** between own
  accounts, never an expense. Import both statements, then join the two sides with `POST Transfers/Link`, or record it
  with `POST Transfers`. Otherwise every purchase counts twice.
- **Partners:** withdrawals and personal expenses go to categories of group `partners`; operation goes to `company`.
  When reporting a result, show both: with and without partners.
- **Category:** never invent one silently. Use an existing category (`GET Categories`); create a new one only when the
  user asks or confirms.
- **Planned vs done:** a bill not yet paid is `planned`, never `done`. Reports count only `done` unless asked.
- **Revisions:** to change or delete, read first and send the `revision` read. A 409 means someone changed it: read again.
- Confirm with the user before deleting entries or importing (committing) a statement.
- **Who decides what:** what a movement or a bill *means* (who a name is, which bill a payment belongs to, whether an
  expected amount changed, whether a new recurring expense should become a bill) is decided by the person responsible
  for the finances. Ask that person directly, a few short questions at a time, and record the answer; never guess and
  never send the doubt to the developers. Developers only change the system: when the API lacks a function, a filter or
  a report, or behaves wrongly, say so and file it through the internal report of this app instead of working around it.

## Common tasks

**How much came in / went out this month:** `GET Summary?from=2026-11-01&to=2026-11-30`. Report `in`, `out`, `net`,
the groups and the largest categories. Mention `uncategorized` when it is not zero, and that the month may be incomplete
when statements were not imported yet (`GET Imports`).

**Record an expense:** `PUT Entries` with `accountId`, `occurredOn`, `amount` (negative), `description`, `counterparty`,
`categoryId`, `invoice` (`yes`, `no` or `missing`) and, when it pays a recurring bill, `billId`.

**Import a statement:** `POST Imports` (multipart `file`, `accountId`) with `dryRun=true`; show how many lines are new,
duplicated and without suggestion; after confirmation send again with `dryRun=false`. Then classify the rest:
`GET Entries?importId=…&uncategorized=true` and `POST Entries/Categorize`. Accepted: OFX (any bank), Nubank account CSV,
Nubank card CSV.

**Card invoice in PDF (Nubank "Extrato da fatura" without OFX):** read it with `document_ocr` (skill
`sufficit-document-ocr`, `mode: auto`, `outputFormat: layout`). Each purchase becomes an entry on the card account: negative amount, the
merchant as `description` and `counterparty`, the card's last four digits in `notes` (`Cartão •••• 9976`), currency
conversion in `notes`; the IOF line is a separate entry (category Impostos e taxas). "Pagamento em …" lines are the
bill payment (transfer, never an expense) and are left to `Transfers`. Before writing, the sum of the purchases and
IOF must equal the invoice's "Total de compras" plus IOF; otherwise stop. Send them with `POST Entries/Batch` using
`externalId` = `nubank-pdf:<due yyyy-MM>:<yyyy-MM-dd>:<amount>:<last4>:<n>` (n = 1, 2… for equal lines), so the same
PDF never enters twice. Use one source per card account and month: either the PDF or the OFX, not both.

**Bills of the month:** `GET Bills/Month?month=2026-11` lists each bill with due date, expected, paid and situation
(`open`, `partial`, `paid`, `overdue`). Link a payment to its bill with `billId` so it counts as paid.

**Keep the recurring bills complete:** a bill only helps when it has `categoryId`, `accountId` and its payments linked.
For each bill of `GET Bills` missing any of them: look for its payments in the history (`GET Entries?text=…&direction=out`;
names differ between the bill and the statement, so also compare the amount and the day of the month), then
`PUT Bills` with the category and account most used by those payments, and `POST Entries/Categorize` with `billId` to
link them, in one call per category already on the entries so no payment changes category. One bill may be paid by
several movements (a partner's withdrawal in two instalments). When the match is only by amount, when two bills share
one description, when the expected amount no longer matches the last payments, when a bill has no payment at all, or
when something is paid every month without a bill, ask before writing. The card bill itself is a reminder with a due
day and no category: its payment is a transfer.

**Find movements:** `GET Entries` with `from`, `to`, `accountId`, `categoryId`, `group`, `text`, `direction=in|out`.

## Seed

Accounts: Efí `7b0b5d1e-3c55-4f0e-9a0a-0c0a5f1e0001`, Nubank `…0002`, Cartão Nubank `…0003`, Asaas `…0004`
(always read `GET Accounts` for the full ids). Categories follow the former DRE spreadsheet: Receita, Fornecedor,
Terceirizado, Impostos e taxas, Ferramenta, IA, Escritório, Comissão, Reembolso, Outros (company) and Retirada sócios,
Mensal sócios, Saúde sócios, Lazer sócios (partners).

Reference: `sufficit-endpoints/docs/USAGE-COMPANY-CASH-BOOK.md`.
