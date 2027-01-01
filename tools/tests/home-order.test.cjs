const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const read = file => fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
const source = read('tools/cinematic/home.js');
const demo = source.slice(source.indexOf('function setupOrderDemo'), source.indexOf("document.querySelectorAll('.question-list"));

for (const [home, contact] of [['index.html', '/contatti.html'], ['en/index.html', '/en/contact.html']]) {
  const page = read(home);
  test(`${home} offers the right assessment and product demos`, () => {
    const main = page.split('<main id="main">')[1].split('</main>')[0];
    const assessment = contact + '?interesse=mcp&amp;richiesta=assessment';
    const hero = main.split('</section>')[0];
    assert.ok(hero.includes('href="' + assessment + '#richiesta"'));
    assert.ok(hero.includes('href="#demo"') && main.includes('id="demo"'));
    assert.ok(main.includes('href="' + assessment + '&amp;caso=updates#richiesta"'));
    for (const [tab, topic] of [['agenti','agents'], ['knowledge','knowledgeai'], ['voice','voiceai']]) {
      const panel = main.split('id="panel-' + tab + '"')[1].split('class="solution-links">')[1].split('</div>')[0];
      assert.ok(panel.includes('href="' + contact + '?interesse=' + topic + '&amp;richiesta=demo#richiesta"'));
    }
  });

  test(`${home} limits confirmation to logistics and shares the simulated date across departments`, () => {
    const [_, today, tomorrow] = page.match(/data-today="([^"]+)" data-tomorrow="([^"]+)"/);
    const [, confirm, reset] = page.match(/data-confirm="([^"]+)" data-reset="([^"]+)"/);
    const replies = Array.from(page.matchAll(/data-reply="(\w+)"/g), m => ({dataset: {reply: m[1]}}));
    const pickup = {dataset: {today, tomorrow}};
    let selected = 'sales';
    const sales = {set checked(value) { if (value) selected = 'sales'; }, focus() {}};
    const logistics = {get checked() { return selected === 'logistics'; }};
    const listen = function (name, handler) { this[name] = handler; };
    const roles = {
      querySelector: key => key === '[value="sales"]' ? sales : logistics, addEventListener: listen,
    };
    const action = {dataset: {confirm, reset}, classList: {toggle() {}}, addEventListener: listen};
    const panel = {
      querySelector: key => ({'fieldset': roles, '[data-pickup]': pickup, '[data-confirm]': action})[key],
      querySelectorAll: key => key === '[data-reply]' ? replies : [],
    };
    const document = {querySelectorAll: key => key === '[data-order-demo]' ? [panel] : []};
    vm.runInNewContext(demo, { document });
    function check(reply, scheduled, button) {
      assert.equal(replies.filter(item => !item.hidden).length, 1);
      assert.equal(replies.find(item => !item.hidden).dataset.reply, reply);
      assert.equal(pickup.textContent, scheduled);
      assert.equal(action.hidden, !button);
      if (button) assert.equal(action.textContent, button);
    }
    check('sales', today);
    action.click();
    check('sales', today);
    selected = 'logistics';
    roles.change();
    check('logistics', today, confirm);
    action.click();
    check('changed', tomorrow, reset);
    selected = 'sales';
    roles.change();
    check('updated', tomorrow, reset);
    action.click();
    check('sales', today);
  });
}
