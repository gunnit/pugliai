const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const site = 'https://pugliai.com/';
const read = file => fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
const routes = [...read('sitemap.xml').matchAll(/<loc>([^<]+)<\/loc>\s*<lastmod>([^<]+)<\/lastmod>/g)];
const nav = read('src/assets/js/navigation.js').match(/\bIT_TO_EN\s*=\s*\{([^}]+)\}/)[1];
const translations = new Map([...nav.matchAll(/['"]([^'"]+)['"]\s*:\s*['"]([^'"]+)['"]/g)].map(m => m.slice(1)));
const guides = [
  { it: 'collegare-chatgpt-al-gestionale.html', en: 'en/connect-chatgpt-to-business-software.html' },
  { it: 'collegare-chatgpt-a-teamsystem.html', en: 'en/connect-chatgpt-to-teamsystem.html', vendor: 'fattureincloud.it' },
  { it: 'collegare-chatgpt-a-zucchetti.html', en: 'en/connect-chatgpt-to-zucchetti.html', vendor: 'zucchetti.it' },
];

function main(file) {
  return read(file).match(/<main\b[^>]*>([\s\S]*?)<\/main>/)[1];
}

function links(file) {
  return Array.from(main(file).matchAll(/<a\b[^>]*\shref="([^"]+)"/gi),
    m => new URL(m[1].replaceAll('&amp;', '&'), site + file));
}

function plain(html) {
  return html.replace(/<[^>]*>/g, '').replace(/&#(?:x27|39);|&apos;/gi, "'")
    .replaceAll('&quot;', '"').replaceAll('&amp;', '&').replace(/\s+/g, ' ').trim();
}

for (const guide of guides) {
  test(`${guide.it} has the matching English language switch`, () => {
    assert.equal(translations.get(guide.it), path.basename(guide.en));
  });

  for (const [lang, resources, development, contact] of [
    ['it', 'risorse.html', 'sviluppo-mcp.html', 'contatti.html'],
    ['en', 'en/resources.html', 'en/mcp-development.html', 'en/contact.html'],
  ]) {
    const file = guide[lang];
    const url = site + file;

    test(`${file} appears in the sitemap with matching metadata, breadcrumbs and FAQs`, () => {
      const html = read(file);
      const entries = routes.filter(([, loc]) => loc === url);
      assert.equal(entries.length, 1, 'expected one sitemap entry');
      assert.match(entries[0][2], /^\d{4}-\d{2}-\d{2}$/);
      assert.doesNotMatch(html, /<meta\b[^>]*\bnoindex\b/i);
      assert.deepEqual(Array.from(html.matchAll(/<link rel="canonical" href="([^"]+)"/g), m => m[1]), [url]);
      for (const [locale, target] of [['it-IT', guide.it], ['en', guide.en], ['x-default', guide.it]]) {
        assert.ok(html.includes(`rel="alternate" hreflang="${locale}" href="${site + target}"`), locale);
      }
      const data = Array.from(html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g), m => JSON.parse(m[1]));
      const page = data.find(item => item.url === url && item.dateModified);
      assert.equal(page?.dateModified, entries[0][2], 'revision date should match the sitemap');
      assert.equal(page.inLanguage, lang === 'it' ? 'it-IT' : 'en');

      const body = plain(main(file));
      const crumbs = data.find(item => item['@type'] === 'BreadcrumbList')?.itemListElement;
      assert.ok(crumbs?.length >= 2, 'missing breadcrumb trail');
      assert.equal(crumbs.at(-1).item, url);
      for (const crumb of crumbs) assert.ok(body.includes(plain(crumb.name)), crumb.name);
      const questions = data.find(item => item['@type'] === 'FAQPage')?.mainEntity;
      assert.ok(questions?.length, 'missing FAQ');
      for (const question of questions) {
        const answer = question.acceptedAnswer.text;
        assert.ok(question.name && body.includes(plain(question.name)), question.name);
        assert.ok(answer && body.includes(plain(answer)), answer);
      }
    });

    test(`${file} links to related guides, primary sources and a localized MCP assessment`, () => {
      const outgoing = links(file);
      for (const target of [development, ...guides.filter(other => other !== guide).map(other => other[lang])]) {
        assert.ok(outgoing.some(link => link.origin + link.pathname === site + target), target);
      }
      for (const source of [resources, development]) {
        assert.ok(links(source).some(link => link.origin + link.pathname === url), 'missing link from ' + source);
      }
      for (const domain of ['openai.com', guide.vendor].filter(Boolean)) {
        assert.ok(outgoing.some(link => link.protocol === 'https:' &&
          (link.hostname === domain || link.hostname.endsWith('.' + domain))), domain);
      }
      assert.ok(outgoing.some(link => link.origin + link.pathname === site + contact &&
        link.searchParams.get('interesse') === 'mcp' && link.searchParams.get('richiesta') === 'assessment' &&
        link.hash === '#richiesta'), 'missing MCP assessment link');
    });
  }
}
