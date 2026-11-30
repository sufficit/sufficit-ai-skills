---
name: sufficit-wiki
description: "Search and cite the public Sufficit wiki (wiki.sufficit.com.br), the canonical public explanation of how Sufficit products behave: telephony, voicemail, queues, sales and renewal, integrations, Sufficit AI, Genius and Fleet. Use before answering a customer or user question about Sufficit product rules or availability, when you need a public link to send, or to check whether a topic is already documented. Not for private operations, customer data or infrastructure."
metadata:
  author: "Sufficit"
  version: "1.1.0"
---

# Sufficit wiki search

The [Sufficit wiki](https://wiki.sufficit.com.br/) is the public knowledge base of
the Sufficit CRM/ERP. Every page states its namespace (for example
`Sufficit.Telephony`), its availability (available, legacy, in validation or
planned) and the rules a customer can rely on. Pages are written in Brazilian
Portuguese, so search with Portuguese terms.

## When to use it

- Before explaining a Sufficit product rule to a customer: find the page, read it,
  then answer and send the page link.
- When the user asks "is this documented?" or wants a link to share.
- Before proposing new wiki content, to find the canonical page to extend.

Do not use the wiki as evidence about a specific customer account. It describes
product behavior, not the state of an account; check the account through the
matching API skill.

## Search

The site publishes a [Pagefind](https://pagefind.app/) full-text index at
`https://wiki.sufficit.com.br/pagefind/`. Accents are optional (`renovacao`
finds "renovação"). Use one of these routes, in this order:

1. **Shell with Node.js 18 or newer** — run the bundled script:

   ```bash
   node scripts/search.mjs "caixa postal"
   node scripts/search.mjs "renovacao" --limit 3 --json
   node scripts/search.mjs "fila" --namespace Sufficit.Telephony
   ```

   It prints, per page, the title, the namespace, the absolute URL, an excerpt
   and up to three matching sections with anchor links. `--namespace` keeps only
   pages of one namespace (exact value, such as `Sufficit.Telephony.Outbound`). Exit code 2 means bad arguments; 1 means
   the index could not be fetched.

2. **Browser tools** (for example Genius `web_open` + `web_eval`) — open
   `https://wiki.sufficit.com.br/` and evaluate:

   ```js
   const pagefind = await import('/pagefind/pagefind.js');
   const search = await pagefind.search('caixa postal');
   const pages = await Promise.all(search.results.slice(0, 5).map(r => r.data()));
   pages.map(p => ({ title: p.meta.title, url: new URL(p.url, location.origin).href, excerpt: p.excerpt }));
   ```

   The search box on any page ("Buscar na wiki") gives the same results to a
   person.

3. **No shell and no browser** — use web search with
   `site:wiki.sufficit.com.br <terms>`, or browse from the
   [index](https://wiki.sufficit.com.br/) to the namespace index (for example
   `https://wiki.sufficit.com.br/Sufficit/Telephony/`). Search engines can lag
   behind recent pages.

The Markdown source lives in the public repository
[sufficit/sufficit-wiki](https://github.com/sufficit/sufficit-wiki); with the
GitHub CLI, `gh search code --repo sufficit/sufficit-wiki "<terms>"` also works.

## Reading and citing

- Read the page itself before answering; an excerpt is not enough to state a rule.
- Respect the availability line. "Em validação" or "planejado" means the feature
  is not promised to the customer; say so. The
  [pending page](https://wiki.sufficit.com.br/pendencias.html) lists every item
  the wiki declares as planned, in validation or limited, with links to the
  explaining section; it is not in the search index, so open it directly.
- Cite the page URL (an anchor URL from the search output is better when the rule
  sits in one section). Answer in the user's language even though the page is in
  Portuguese.
- No result is a result: say the topic is not documented publicly, answer from
  verified sources if you have them, and do not invent a wiki link.

## Gaps and corrections

If a page is missing, wrong or contradicts what the product does, report it
through the [support skill](../sufficit-support/SKILL.md) with the page URL and
the observed difference. Contributors editing the wiki follow the repository
`AGENTS.md`: public content only, fictitious examples, no customer data,
credentials or internal hosts.

## Updates

Changes to this skill are listed in the [CHANGELOG](CHANGELOG.md).
