const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const quickReply = require('../../src/assets/js/pugliai-chat.js');

const root = path.join(__dirname, '../..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');
const site = 'https://pugliai.com/';
const widget = 'https://chatniuexa.onrender.com/widget.js';
const asset = 'src/assets/js/pugliai-chat.js';
const version = createHash('sha256').update(read(asset)).digest('hex').slice(0, 12);
const ids = { it: 'cmy94w15h011a12aab4db6811', en: 'cmy94w1bdc9b1598bcfced168' };

// Keep chat on the same pages in both languages, including the two homepages.
const pairs = [
  ['index', 'index'],
  ['acceleratore', 'accelerator'],
  ['agenti-ai', 'ai-agents'],
  ['chi-siamo', 'about-us'],
  ['consulenza-strategica', 'strategic-consulting'],
  ['contatti', 'contact'],
  ['gregor-maric', 'gregor-maric'],
  ['infrastrutture-ai', 'ai-infrastructure'],
  ['manifatturiero', 'manufacturing'],
  ['moda-lusso', 'fashion-luxury'],
  ['poc-framework', 'poc-framework'],
  ['prodotti', 'products'],
  ['servizi-finanziari', 'financial-services'],
  ['servizi', 'services'],
  ['settori', 'sectors'],
];

test('each chat page loads its PugliAI profile once, followed by the current local script', () => {
  const pages = pairs.flatMap(([it, en]) => [it + '.html', 'en/' + en + '.html']);
  const found = [];
  for (const dir of ['', 'en/', 'guida-ai/']) {
    for (const file of fs.readdirSync(path.join(root, dir)).filter(name => name.endsWith('.html'))) {
      const page = dir + file;
      const html = read(page);
      const scripts = (html.match(/<script\b[^>]*>/gi) || []).filter(tag =>
        tag.includes('data-chatbot-id') || tag.includes(widget) || tag.includes(asset));
      if (!scripts.length) continue;
      found.push(page);
      const lang = dir === 'en/' ? 'en' : 'it';
      assert.equal(scripts.length, 2, page);
      const [remote, local] = scripts;
      assert.ok(remote.includes('src="' + widget + '"'), page);
      assert.deepEqual([...html.matchAll(/data-chatbot-id="([^"]*)"/g)].map(m => m[1]), [ids[lang]], page);
      assert.ok(remote.includes('data-chatbot-id="' + ids[lang] + '"'), page);
      const src = local.match(/\bsrc="([^"]+)"/)?.[1];
      assert.equal(new URL(src, site + page).href, site + asset + '?v=' + version, page);
      for (const tag of scripts) {
        assert.match(tag, /\sdefer\b/, page);
        assert.doesNotMatch(tag, /\sasync\b/, page);
      }
    }
  }
  assert.deepEqual(found.sort(), pages.sort());
});

function reply(question, lang) {
  const result = quickReply(question, lang);
  assert.ok(result, question);
  assert.match(result.text, /\bPugliAI\b/, question);
  assert.doesNotMatch(result.text, /ChatAziendale/i, question);
  assert.ok(result.label.trim(), question);
  const url = new URL(result.href);
  assert.equal(url.origin, 'https://pugliai.com', question);
  assert.equal(url.pathname.startsWith('/en/'), lang === 'en', question);
  const page = read(url.pathname.slice(1));
  if (url.hash) assert.ok(page.includes('id="' + url.hash.slice(1) + '"'), result.href);
  return result;
}

for (const lang of ['it', 'en']) {
  const it = lang === 'it';
  test(lang + ' greetings and identity questions introduce PugliAI', () => {
    const questions = it ? ['Ciao!', 'Chi sei?', 'Sei ChatAziendale?']
      : ['Hello!', 'Who are you?', 'Are you ChatAziendale?'];
    for (const question of questions) {
      const identity = reply(question, lang);
      assert.match(identity.text, it ? /assistente/i : /assistant/i);
      assert.equal(identity.href, site + (it ? 'chi-siamo.html' : 'en/about-us.html'));
    }
  });

  test(lang + ' suggested prompts point to the right PugliAI pages and contact details', () => {
    const services = reply(it ? 'Cosa fa PugliAI?' : 'What does PugliAI do?', lang);
    assert.equal(services.href, site + (it ? 'servizi.html' : 'en/services.html'));
    const erp = reply(it ? 'Posso collegare l’AI al gestionale?' : 'Can I connect AI to my ERP?', lang);
    assert.equal(erp.href, site + (it ? 'plugin-ai.html#scelta' : 'en/ai-plugins.html#options'));
    const contact = reply(it ? 'Come contatto PugliAI?' : 'How can I contact PugliAI?', lang);
    assert.match(contact.text, /sales@pugliai\.com/);
    assert.equal(contact.href, site + (it ? 'contatti.html#richiesta' : 'en/contact.html#richiesta'));
  });

  test(lang + ' pricing points to published plans', () => {
    const pricing = reply(it ? 'Quanto costa?' : 'How much does it cost?', lang);
    assert.equal(pricing.href, site + (it ? 'investimenti-ai.html' : 'en/ai-investment.html'));
  });

  test(lang + ' unrelated questions pass through to the chatbot', () => {
    for (const question of it
      ? ['Come posso esportare un PDF?', 'Quanto costa il treno per Bari?', 'Posso riassumere una email?']
      : ['How can I export a PDF?', 'How much is a train ticket to Bari?', 'Can I automate email drafts?']) {
      assert.equal(quickReply(question, lang), null, question);
    }
  });
}

test('a clear identity question takes precedence over the page language', () => {
  assert.match(quickReply('Who am I talking to?', 'it').text, /PugliAI’s virtual assistant/);
  assert.match(quickReply('Con chi sto parlando?', 'en').text, /assistente virtuale di PugliAI/);
});
