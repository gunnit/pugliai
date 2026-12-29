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

function main(file) {
  return read(file).match(/<main\b[^>]*>([\s\S]*?)<\/main>/)[1];
}

for (const [lang, development, guide, plugin, hosting, incoming] of [
  ['it', 'sviluppo-mcp.html', 'cos-e-mcp.html#esempio', 'plugin-ai.html#scelta', 'hosting-mcp.html#prezzi',
    ['agenti-ai.html', 'architettura-tecnica.html', 'guida-ai/automazione-ai-processi.html', 'guida-ai/agenti-ai-pmi-2026.html']],
  ['en', 'en/mcp-development.html', 'en/what-is-mcp.html#example', 'en/ai-plugins.html#options', 'en/mcp-hosting.html#pricing',
    ['en/ai-agents.html', 'en/technical-architecture.html']],
]) {
  test(`${plugin} connects each visible task to a matching assessment option`, () => {
    const [file, fragment] = plugin.split('#');
    const html = main(file);
    const home = main(lang === 'it' ? 'index.html' : 'en/index.html');
    const contact = lang === 'it' ? 'contatti.html' : 'en/contact.html';
    const options = main(contact).match(/<select [^>]*name="connector_task"[^>]*>(.*?)<\/select>/)[1];
    assert.ok(anchors(home, site).some(link => link.href === site + plugin));
    assert.ok(html.includes('id="' + fragment + '"'));
    const tasks = Array.from(html.matchAll(/name="task" value="(\w+)" aria-controls="([^"]+)"/g));
    assert.deepEqual(tasks.map(match => match[1]), ['quotes', 'documents', 'stock', 'updates']);
    for (const [, task, id] of tasks) {
      assert.ok(options.includes('value="' + task + '"'), task);
      const example = html.split('class="connector-result" id="' + id + '">')[1].split('</a>')[0];
      const [link] = anchors(example, site + file);
      assert.equal(link.pathname, '/' + contact);
      assert.equal(link.hash, '#richiesta');
      assert.deepEqual(Object.fromEntries(link.searchParams), {
        interesse: 'mcp', richiesta: 'assessment', caso: task,
      });
    }
  });

  test(`${development} has a readable stock example and a local recording`, () => {
    const body = main(development);
    assert.match(body, /data-stock-total>80</);
    assert.match(body, /data-stock-reserved>45</);
    assert.match(body, /data-stock-available>35</);
    for (const action of ['stock', 'cost', 'reserve']) {
      assert.ok(body.includes(`data-stock-action="${action}"`));
      assert.ok(body.includes(`<div data-stock-reply="${action}">`), 'missing static answer');
    }
    for (const asset of ['js/mcp-demo.js', 'css/mcp-demo.css', `video/mcp-demo-${lang}.mp4`]) {
      const file = 'src/assets/' + asset;
      const hash = require('node:crypto').createHash('sha256')
        .update(fs.readFileSync(path.join(__dirname, '../..', file))).digest('hex').slice(0, 12);
      assert.ok(read(development).includes(`/${file}?v=${hash}`), 'missing or stale ' + file);
    }
  });

  test(`${development} links to the working examples and plans within the page body`, () => {
    const links = anchors(main(development), site + development);
    for (const target of [guide, plugin, hosting]) {
      const [file, id] = target.split('#');
      assert.ok(links.some(link => link.href === site + target), target);
      assert.ok(main(file).includes(`id="${id}"`), target);
    }
    const [plans, prices] = hosting.split('#');
    const beforePrices = main(plans).split(`id="${prices}"`)[0];
    assert.ok(anchors(beforePrices, site + plans).some(link => link.href === site + development));
    for (const file of incoming) {
      assert.ok(anchors(main(file), site + file).some(link => link.href === site + development), file);
    }
  });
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
