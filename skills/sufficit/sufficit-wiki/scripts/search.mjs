#!/usr/bin/env node
// Purpose: full-text search of the public Sufficit wiki through its Pagefind index.
// Usage: node search.mjs "<terms>" [--limit N] [--json] [--namespace Sufficit.Telephony]
//        SUFFICIT_WIKI_URL overrides the site (default https://wiki.sufficit.com.br).
// Depends on: sufficit-wiki publishing (.github/workflows/pages.yml pins the
//             Pagefind version; _layouts/default.html sets data-pagefind-body
//             the title meta and the namespace filter). That workflow's smoke job runs this script
//             against the live site, so keep its arguments and --json shape
//             stable or update the job in the same delivery. Consumer list:
//             "Quem depende da wiki" in sufficit-wiki AGENTS.md.
// Last modified: 2026-11-30
const SITE = (process.env.SUFFICIT_WIKI_URL || 'https://wiki.sufficit.com.br').replace(/\/+$/, '');

const terms = [];
let limit = 8;
let json = false;
let namespace = null;
const args = process.argv.slice(2);
for (let index = 0; index < args.length; index++) {
  if (args[index] === '--json') json = true;
  else if (args[index] === '--limit') limit = Number(args[++index]);
  else if (args[index] === '--namespace') namespace = args[++index];
  else terms.push(args[index]);
}
const query = terms.join(' ').trim();
if (!query || !Number.isInteger(limit) || limit < 1 || namespace === undefined) {
  console.error('usage: node search.mjs "<terms>" [--limit N] [--json] [--namespace Sufficit.Telephony]');
  process.exit(2);
}

const response = await fetch(`${SITE}/pagefind/pagefind.js`);
if (!response.ok) {
  console.error(`search index unavailable: HTTP ${response.status} from ${SITE}/pagefind/pagefind.js`);
  process.exit(1);
}
const source = Buffer.from(await response.text()).toString('base64');
const pagefind = await import(`data:text/javascript;base64,${source}`);
await pagefind.options({ basePath: `${SITE}/pagefind/` });

const search = await pagefind.search(query, namespace ? { filters: { namespace } } : {});
const pages = await Promise.all(search.results.slice(0, limit).map(result => result.data()));
const plain = html => html.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const results = pages.map(page => ({
  title: page.meta.title,
  url: new URL(page.url, SITE).href,
  namespace: page.filters?.namespace?.[0] ?? null,
  excerpt: plain(page.excerpt),
  sections: (page.sub_results || [])
    .filter(sub => sub.title !== page.meta.title)
    .sort((a, b) => (b.locations?.length || 0) - (a.locations?.length || 0))
    .slice(0, 3)
    .map(sub => ({ title: sub.title, url: new URL(sub.url, SITE).href })),
}));

if (json) {
  console.log(JSON.stringify({ query, namespace, total: search.results.length, results }, null, 2));
} else {
  const shown = search.results.length > limit ? `, showing ${limit}` : '';
  console.log(`${search.results.length} page(s) for "${query}"${shown}`);
  for (const result of results) {
    console.log(`\n${result.title}${result.namespace ? ` [${result.namespace}]` : ''}\n  ${result.url}\n  ${result.excerpt}`);
    for (const section of result.sections) console.log(`  - ${section.title}: ${section.url}`);
  }
}
