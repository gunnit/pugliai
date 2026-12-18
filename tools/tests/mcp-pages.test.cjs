const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const site = 'https://pugliai.com/';
const read = file => fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
const locations = Array.from(read('sitemap.xml').matchAll(/<loc>([^<]+)<\/loc>/g), m => m[1]);
const navigation = read('src/assets/js/navigation.js').match(/\bIT_TO_EN\s*=\s*\{([^}]+)\}/)[1];
const toggle = Object.fromEntries(Array.from(navigation.matchAll(/['"]([^'"]+)['"]\s*:\s*['"]([^'"]+)['"]/g), m => m.slice(1)));
const pairs = [
  ['cos-e-mcp.html', 'en/what-is-mcp.html'],
  ['sviluppo-mcp.html', 'en/mcp-development.html'],
  ['hosting-mcp.html', 'en/mcp-hosting.html'],
  ['plugin-ai.html', 'en/ai-plugins.html'],
];

function anchors(html, base) {
  return Array.from(html.matchAll(/<a\b[^>]*\shref="([^"]+)"/gi), m => new URL(m[1].replaceAll('&amp;', '&'), base));
}

for (const [it, en] of pairs) {
  test(`${it} ↔ ${en} language switcher`, () => {
    assert.equal(toggle[it], path.basename(en));
  });

  for (const page of [it, en]) {
    test(`${page} search metadata, discovery and enquiry links`, () => {
      const html = read(page);
      const url = site + page;
      const home = page === it ? 'index.html' : 'en/index.html';
      assert.ok(anchors(read(home), site + home).some(link => link.href === url), 'missing homepage link');
      assert.equal(locations.filter(loc => loc === url).length, 1, 'expected one sitemap entry');
      assert.doesNotMatch(html, /<meta\b[^>]*\bnoindex\b/i);
      assert.deepEqual(Array.from(html.matchAll(/<link rel="canonical" href="([^"]+)"/g), m => m[1]), [url]);
      for (const [lang, route] of [['it-IT', it], ['en', en], ['x-default', it]]) {
        assert.ok(html.includes(`rel="alternate" hreflang="${lang}" href="${site + route}"`), `missing ${lang} alternate`);
      }

      const schema = Array.from(html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g), m => JSON.parse(m[1]));
      assert.ok(schema.length, 'missing JSON-LD');
      for (const faq of schema.filter(item => item['@type'] === 'FAQPage')) {
        const visible = html.match(/<details class="faq__item">\s*<summary>[^<]+<\/summary>/g);
        assert.ok(visible, 'FAQPage requires visible questions');
        for (const question of faq.mainEntity) {
          assert.ok(visible.some(line => line.includes('<summary>' + question.name + '</summary>')), question.name);
        }
      }
      if (it !== 'cos-e-mcp.html') {
        const contact = site + (page === it ? 'contatti.html' : 'en/contact.html');
        assert.ok(anchors(html, url).some(link => link.origin + link.pathname === contact &&
          link.searchParams.get('interesse') === 'mcp'), 'missing MCP enquiry link');
      }
    });
  }
}
