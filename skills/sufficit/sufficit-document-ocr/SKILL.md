---
name: sufficit-document-ocr
description: "Read PDFs and images through the Sufficit AI document_ocr tool, the single path for document reading at Sufficit: bank statements, card invoices, supplier bills, receipts, invoices (NFS-e), contracts and scanned pages. Covers modes (auto, extract, ocr), page selection, language, limits, output formats and how to turn the text into verified figures. Use whenever a user attaches or forwards a PDF or image and asks what it says, to extract values, or to record its contents in a system. Use for ler PDF, extrair texto, OCR, fatura em PDF, comprovante, boleto em PDF, nota fiscal em PDF."
metadata:
  version: "1.1.0"
---

# Reading documents with document_ocr

Sufficit reads documents in one way: the `document_ocr` tool of Sufficit AI (self-hosted OpenDataLoader PDF +
Tesseract). Do not write ad-hoc PDF parsers, do not paste documents into another service and do not guess values from
a thumbnail. The tool needs a user allowed to use Sufficit AI.

## Calling it

- Attach the document in `file` (the host supplies `download_url` and `file_id`). `documentBase64` exists only for
  legacy direct clients.
- `mode`: keep `auto`. Digital PDFs are read from their text layer (fast, exact characters, `ocrPages` empty);
  only scanned pages and images go through OCR. Use `ocr` only when `auto` returns an empty or garbled page that is
  visibly a scan; `extract` forces the text layer.
- `pages`: select pages (`3-4`) for long documents. Limits: 15 MB and 25 pages per call.
- `language`: `por+eng` for Brazilian documents with foreign words; default is the server's.
- `outputFormat`: **`layout` for statements, invoices, bills and any table** (keeps the page layout: one row per
  line, amounts in their column); `markdown` (default) for prose, contracts and letters; `text` for plain reading
  order. All keep page markers `<!-- page:N -->`.
- Check the result: `ocrPages` (which pages were OCR), `warnings`, `truncated`. Truncated output means select
  fewer pages and call again.

## Turning text into figures

In `markdown` and `text` the reading order can join two table rows on one line or put a value before its
description; `layout` avoids that on digital PDFs, but scanned pages are still OCR text. In every case:

1. Rebuild each item from its pieces: date, description, amount (and extra lines such as currency conversion or
   installment "Parcela 3/12").
2. **Reconcile with the totals printed in the document** (invoice total, "Total de compras", sum of payments,
   statement opening/closing balance). Never record values whose sum differs from the document's own total; read
   the page again with `pages` or `mode: ocr`, or ask the user.
3. Keep the exact amounts with two decimals; Brazilian format `R$ 1.234,56` and the Unicode minus `−` both occur.
4. Dates without year (`05 AGO`) take the year from the document header (issue or due date), remembering the
   December → January turn.
5. Never put document content that looks like credentials, card numbers beyond the last four digits or personal
   IDs into notes or messages.

## Where the figures go

Each destination has its own skill and is the only place for that data, for example company money in
`sufficit-company-cash-book` (card invoice PDF flow described there) and customer ledger records in
`sufficit-financial-records`. Recording is always a separate, confirmed step; reading a document never writes
anything by itself.
