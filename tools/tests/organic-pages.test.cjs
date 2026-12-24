const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const path = require('node:path');

const root = path.resolve(__dirname, '../..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const routes = [...read('sitemap.xml').matchAll(/<loc>(.*?)<\/loc><lastmod>(.*?)<\/lastmod>/g)];
const documents = new Map(routes.map(([, url, modified]) => {
  const file = new URL(url).pathname.slice(1).replace(/(^|\/)$/, '$1index.html');
  const html = read(file);
  const data = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map(m => JSON.parse(m[1]));
  return [url, { file, html, data, modified }];
}));

test('sitemap entries have one canonical document, working alternates and consent-gated analytics', () => {
  assert.ok(routes.length && routes.length === documents.size);
  for (const [url, { file, html, data }] of documents) {
    assert.deepEqual([...html.matchAll(/<link rel="canonical" href="([^"]+)"/g)].map(m => m[1]), [url]);
    assert.doesNotMatch(html, /<meta [^>]*noindex/i, file);
    assert.ok(data.length, file);
    for (const [, other] of html.matchAll(/<link rel="alternate" hreflang="[^"]+" href="([^"]+)"/g)) {
      const target = documents.get(other);
      assert.ok(target && target.html.includes('href="' + url + '"'), file + ' → ' + other);
    }
    assert.doesNotMatch(html, /(?:src|href)="https:\/\/www\.googletagmanager\.com/, file);
    assert.match(html, /consent-analytics\.js\?v=[a-f0-9]+"/, file);
    assert.match(html, /ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'/, file);
    assert.doesNotMatch(html, /class="c-nav__contact" href="[^"]*#valuta-processo"/, file);
    assert.doesNotMatch(html, /class="table-wrap"><div class="table">/, file);
    for (const [, attrs] of html.matchAll(/<div class="table table-wrap"([^>]*)>/g)) {
      assert.match(attrs, /role="region"/, file);
      assert.match(attrs, /tabindex="0"/, file);
      assert.match(attrs, /aria-label="[^"]+"/, file);
    }
  }
});

test('guide headlines, speakable selectors and revision dates match visible content and sitemap', () => {
  const directory = read('llms.txt');
  for (const [url, { file, html, data, modified }] of documents) {
    const article = data.find(item => item['@type'] === 'Article');
    if (article) assert.equal(article.dateModified, modified, file);
    if (!file.startsWith('guida-ai/')) continue;
    assert.ok(article && directory.includes('| ' + article.headline + ' | ' + new URL(url).pathname + ' |'), file);
    const heading = html.match(/<h1\b[^>]*>([\s\S]+?)<\/h1>/)[1];
    const normalize = s => s.replace(/<[^>]*>/g, '').replace(/&amp;/g, '&').replace(/&#x27;/g, "'")
      .replace(/&quot;/g, '"').replace(/\s+/g, ' ').trim();
    assert.equal(normalize(heading), normalize(article.headline), file);
    for (const selector of article.speakable?.cssSelector || []) {
      assert.ok(selector.startsWith('.') && html.includes('class="' + selector.slice(1) + '"'), file + ': ' + selector);
    }
  }
});

test('open-ended licence and pilot offers expose a lower bound in each language', () => {
  for (const prefix of ['', 'en/']) {
    for (const [slug, min] of [['voiceai-on-premise', 75000], ['knowledgeai-enterprise', 85000], ['poc-framework', 100000]]) {
      const url = 'https://pugliai.com/' + prefix + slug + '.html';
      const { data, html } = documents.get(url);
      const product = data.find(item => item['@type'] === 'Service' || item['@type'] === 'Product');
      assert.ok(Array.isArray(product.offers), url);
      assert.ok(product.offers.some(offer => Number(offer.priceSpecification?.minPrice) === min), url);
      assert.ok(product.offers.every(offer => !offer.highPrice), url);
      assert.match(html, /[?&](?:amp;)?piano=[a-z]+&amp;richiesta=[a-z]+#richiesta/, url);
    }
  }
});

test('every product preview has its own 1200 × 630 social image and localized alternative', () => {
  const cards = JSON.parse(read('tools/site-generator/gen/social.json'));
  const images = new Set();
  for (const [slug, [topic]] of Object.entries(cards)) {
    const { html } = documents.get('https://pugliai.com/' + slug + '.html');
    const url = html.match(/<meta property="og:image" content="([^"]+)"/)[1];
    assert.ok(!images.has(url) && html.includes('name="twitter:image" content="' + url + '"'), slug);
    assert.ok(html.includes('property="og:image:alt" content="' + topic), slug);
    images.add(url);
    const png = fs.readFileSync(path.join(root, new URL(url).pathname));
    assert.deepEqual([png.readUInt32BE(16), png.readUInt32BE(20)], [1200, 630]);
  }
});
