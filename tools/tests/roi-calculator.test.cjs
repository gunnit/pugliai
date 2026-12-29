const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

// Exercise the published inline script, including the actual sector data and defaults.
function calculator(file, clipboard) {
  const html = fs.readFileSync(path.join(__dirname, '../..', file), 'utf8');
  const source = Array.from(html.matchAll(/<script>([\s\S]*?)<\/script>/g), m => m[1])
    .find(script => script.includes('roi_calculated'));
  function element(tag) {
    return {
      dataset: Object.fromEntries(Array.from(tag.matchAll(/data-(\w+)="([^"]*)"/g), m => m.slice(1))),
      value: tag.match(/value="([^"]*)"/)?.[1] ?? '', hidden: /\shidden\b/.test(tag),
      classList: { add() {}, remove() {} }, setAttribute() {}, focus() {}, select() {},
      reportValidity: () => true,
      addEventListener(name, listener) { this[name] = listener; },
    };
  }
  const fields = Object.fromEntries(Array.from(html.matchAll(/<[^>]*\sid="([^"]+)"[^>]*>/g),
    ([tag, id]) => [id, element(tag)]));
  const sectors = Array.from(html.matchAll(/<button [^>]*data-industry=[^>]+>/g), m => element(m[0]));
  const document = { getElementById: id => fields[id], querySelectorAll: () => sectors };
  const events = [];
  const window = { innerWidth: 1280 };
  vm.runInNewContext(source, { document, window, navigator: { clipboard }, gtag: (...args) => events.push(args) });
  sectors[0].click();
  return {
    fields, sectors, window, events,
    edit(id, value) {
      fields[id].value = String(value);
      fields[id].input?.();
      fields.calcForm.input?.({ target: fields[id] });
    },
    calculate() { fields.calcForm.submit({ preventDefault() {} }); },
  };
}

for (const file of ['roi-calculator.html', 'en/roi-calculator.html']) {
  const it = !file.startsWith('en/');
  test(file + ' uses the same ramp-up for payback and three-year value', () => {
    const { fields, calculate, edit } = calculator(file);
    calculate();
    assert.equal(fields.paybackTime.textContent, it ? '5 mesi' : '5 months');
    assert.equal(fields.roiPercentage.textContent, '+165%');
    edit('employees', 10);
    edit('hours', 2);
    edit('processes', 1);
    calculate();
    // €5,775.28 in year one, €8,250.40 per year thereafter. Break-even in month 33.
    assert.equal(fields.paybackTime.textContent, it ? '33 mesi' : '33 months');
    assert.equal(fields.netBenefit3y.textContent, '€' + (2276).toLocaleString(it ? 'it-IT' : 'en-GB'));
    edit('employees', 1);
    calculate();
    assert.equal(fields.paybackTime.textContent, it ? 'oltre 36 mesi' : 'over 36 months');
  });

  test(file + ' applies the higher tier when either size threshold is exceeded', () => {
    const { fields, calculate, edit } = calculator(file);
    for (const [employees, revenue, pkg] of [
      [100, 10000000, 'Accelerator'], [101, 5000000, 'Transformation'], [50, 12000000, 'Transformation'],
      [500, 50000000, 'Transformation'], [501, 5000000, 'Partnership'], [50, 50000001, 'Partnership'],
    ]) {
      edit('employees', employees);
      edit('revenue', revenue);
      calculate();
      assert.ok(fields.recommendedPackage.textContent.includes('AI ' + pkg));
    }
  });

  test(file + ' changing any input hides old results, projection and copy fallback', () => {
    const { fields, sectors, calculate, edit, window, events } = calculator(file);
    for (const change of [() => edit('revenue', 9000000), () => edit('employees', 90),
      () => edit('hours', 7), () => edit('processes', 5), () => sectors[1].click()]) {
      calculate();
      assert.equal(fields.resultsCard.hidden, false);
      fields.copyBtn.click();
      assert.equal(fields.copyFallback.hidden, false);
      assert.ok(fields.copyText.value.includes(fields.roiPercentage.textContent));
      change();
      assert.equal(fields.resultsCard.hidden, true);
      assert.equal(fields.projection.hidden, true);
      assert.equal(fields.initialMessage.hidden, false);
      fields.copyBtn.click();
      assert.equal(fields.copyFallback.hidden, true);
      assert.equal(fields.copyText.value, '');
      assert.equal(fields.copyMsg.textContent, '');
    }
    assert.deepEqual(events, []);
    window.PugliAIConsent = { read: () => ({ analytics: true }) };
    calculate();
    assert.deepEqual(events, [['event', 'roi_calculated']]);
  });

  test(file + ' a late clipboard failure cannot reopen an old estimate', async () => {
    let rejectCopy;
    const { fields, calculate, edit } = calculator(file, {
      writeText: () => new Promise((resolve, reject) => { rejectCopy = reject; }),
    });
    calculate();
    fields.copyBtn.click();
    edit('employees', 20);
    calculate();
    rejectCopy(new Error('Permission denied'));
    await Promise.resolve();
    assert.equal(fields.copyFallback.hidden, true);
    assert.equal(fields.copyMsg.textContent, '');
  });
}
