const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const read = file => fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
const directory = read('llms.txt');
const sitemap = new Map([...read('sitemap.xml').matchAll(/<loc>([^<]+)<\/loc><lastmod>([^<]+)<\/lastmod>/g)]
  .map(([, url, date]) => [url, date]));
const fileFor = url => new URL(url).pathname.slice(1).replace(/(^|\/)$/, '$1index.html');
const schema = html => [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)]
  .map(match => JSON.parse(match[1]));
const decode = value => value.replaceAll('&#x27;', "'").replaceAll('&quot;', '"').replaceAll('&amp;', '&');
const host = 'https://pugliai.com/';

for (const prefix of ['', 'en/']) {
  const home = host + prefix;
  const file = prefix + 'index.html';
  const html = read(file);
  const data = schema(html);
  const english = Boolean(prefix);
  test(file + ' exposes each visible answer and its exact link in structured data', () => {
    const faq = data.find(item => item['@type'] === 'FAQPage');
    const page = data.find(item => item['@type'] === 'WebPage');
    assert.equal(page.hasPart['@id'], home + '#faq');
    assert.equal(faq['@id'], page.hasPart['@id']);
    assert.equal(faq.author['@id'], host + '#organization');
    assert.equal(faq.inLanguage, page.inLanguage);
    assert.equal(page.dateModified, sitemap.get(home));
    assert.ok(html.includes('<time datetime="' + page.dateModified + '">'));
    const pairs = [...html.matchAll(/<details id="([^"]+)"><summary>([^<]+)<span[^>]*>\+<\/span><\/summary><div class="answer"><p>([^<]+)<\/p>(.*?)<\/details>/g)];
    assert.ok(pairs.length >= 7);
    assert.equal(pairs.length, faq.mainEntity.length);
    for (const [, slug, heading, answer, links] of pairs) {
      const entry = faq.mainEntity.find(question => question.url === home + '#' + slug);
      assert.ok(entry, slug);
      assert.equal(entry.name, decode(heading));
      assert.equal(entry.acceptedAnswer.text, decode(answer));
      assert.equal(entry['@id'], entry.url);
      assert.match(links, /<a href=/);
      for (const [, href] of links.matchAll(/href="([^"]+)"/g)) {
        const link = new URL(href, home);
        if (link.origin !== 'https://pugliai.com') continue;
        const target = link.origin + link.pathname;
        assert.ok(sitemap.has(target), href);
        if (link.hash) assert.ok(read(fileFor(target)).includes('id="' + link.hash.slice(1) + '"'), href);
      }
    }
  });

  test(file + ' distinguishes development, hosting, agents and pilot tiers', () => {
    const prices = data.find(item => item['@type'] === 'FAQPage').mainEntity
      .find(q => q.url.endsWith(english ? '#mcp-cost' : '#costi-mcp')).acceptedAnswer.text;
    assert.match(prices, /Starter.*€290.*Business.*€590.*Enterprise/);
    assert.match(prices, english ? /separately.*VAT/ : /a parte.*IVA/);
    const agent = read(english ? 'en/ai-agents.html' : 'agenti-ai.html');
    const unit = english ? '€490 per agent per month' : '€490 al mese per agente';
    const faq = schema(agent).find(item => item['@type'] === 'FAQPage');
    assert.ok(faq.mainEntity.some(q => q.acceptedAnswer.text.includes(unit)));
    assert.ok(agent.match(/<meta name="description" content="([^"]+)"/)[1].includes(unit));
    for (const slug of ['poc-framework.html', english ? 'manufacturing.html' : 'manifatturiero.html']) {
      const body = read(prefix + slug).split('<body')[1];
      assert.match(body, english ? /Rapid POC costs €25,000 for 4 weeks.*Standard POC costs €50,000 for 8 weeks/ :
        /Rapid POC costa €25.000 per 4 settimane.*Standard POC (?:costa )?€50.000 per 8 settimane/);
    }
  });
}

test('linked questions open on entry and hash changes without opening unrelated targets', () => {
  const source = read('tools/cinematic/home.js');
  const script = source.slice(source.indexOf('function openLinkedQuestion'), source.indexOf('// All changes'));
  let change;
  const window = { location: { hash: '#permessi' }, addEventListener(type, fn) { if (type === 'hashchange') change = fn; } };
  const question = { matches: selector => selector === '.question-list details', open: false };
  const other = { matches: () => false, open: false };
  const document = { getElementById: id => ({ permessi: question, demo: other })[id] };
  vm.runInNewContext(script, { window, document });
  assert.equal(question.open, true);
  question.open = false;
  window.location.hash = '#demo';
  change();
  assert.equal(other.open, false);
  window.location.hash = '#unknown';
  change();
  window.location.hash = '#permessi';
  change();
  assert.equal(question.open, true);
});

test('the AI directory links to published pages and existing sections', () => {
  for (const [, href] of directory.matchAll(/\((https:\/\/pugliai\.com\/[^)]+)\)/g)) {
    const link = new URL(href);
    if (['/sitemap.xml', '/robots.txt'].includes(link.pathname)) continue;
    assert.ok(sitemap.has(link.origin + link.pathname), href);
    if (link.hash) assert.ok(read(fileFor(href)).includes('id="' + link.hash.slice(1) + '"'), href);
  }
});

test('startup and consulting programmes have distinct terms with no obsolete application dates', () => {
  assert.ok(directory.includes('16-week programme') && directory.includes('3 months'));
  const nav = read('src/assets/js/navigation.js');
  for (const file of ['acceleratore.html', 'en/accelerator.html', 'acceleratore-candidatura.html', 'en/accelerator-apply.html']) {
    const html = read(file);
    assert.doesNotMatch(html + nav, /Applications open (?:for )?2026|Candidature aperte (?:per il )?2026|schema.org\/InStock/);
    assert.ok(schema(html).some(item => item.dateModified === sitemap.get(host + file)), file);
  }
});
