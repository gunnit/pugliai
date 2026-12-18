const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '../../src/assets/js/process-intake.js'), 'utf8');

function contactPage(url) {
  const handlers = { window: {}, document: {}, inquiry: {} };
  const input = {
    id: 'process-description', classList: { remove() {} },
    setAttribute() {}, removeAttribute() {}, setCustomValidity() {},
  };
  const fields = { style: {}, querySelectorAll: selector => selector === 'label' ? [] : [input] };
  const inquiry = { value: 'other', addEventListener: (name, fn) => { handlers.inquiry[name] = fn; } };
  const message = { id: 'message' };
  const messageLabel = {};
  const submit = {};
  const elements = {
    '[name="inquiry_type"]': inquiry, '[data-process-fields]': fields,
    '[name="message"]': message, 'label[for="message"]': messageLabel, '[data-submit-label]': submit,
  };
  const form = {
    dataset: {
      processMessage: 'Process', processPlaceholder: 'Describe the process', processSubmit: 'Evaluate',
      generalMessage: 'Message', generalPlaceholder: 'Your enquiry', generalSubmit: 'Send',
      mcpMessage: 'Which program?', mcpPlaceholder: 'Check overdue orders',
    },
    querySelector: selector => elements[selector] || null,
    addEventListener() {},
  };
  const window = { location: new URL(url), addEventListener: (name, fn) => { handlers.window[name] = fn; }, setTimeout: fn => fn() };
  const document = { readyState: 'complete', querySelectorAll: () => [form], addEventListener: (name, fn) => { handlers.document[name] = fn; } };
  vm.runInNewContext(source, { window, document, URL });
  return {
    inquiry, input, fields, message, messageLabel, submit,
    choose(value) { inquiry.value = value; handlers.inquiry.change(); },
    navigateHash(hash) { window.location.hash = hash; handlers.window.hashchange(); },
    click(href, modifiers = {}) {
      const anchor = { href: new URL(href, window.location).href, target: '', hasAttribute: () => false };
      handlers.document.click({ button: 0, target: { closest: () => anchor }, ...modifiers });
    },
  };
}

for (const route of ['/contatti.html', '/en/contact.html']) {
  test(`${route}: MCP enquiries use a specific label and preserve manual edits`, () => {
    const page = contactPage(`https://pugliai.com${route}?utm_source=site&interesse=mcp`);
    assert.equal(page.inquiry.value, 'mcp');
    assert.equal(page.fields.disabled, true);
    assert.equal(page.input.required, false);
    assert.equal(page.messageLabel.textContent, 'Which program?');
    assert.equal(page.message.placeholder, 'Check overdue orders');
    assert.equal(page.submit.textContent, 'Send');
    page.message.value = 'My notes';
    page.choose('voiceai');
    assert.equal(page.messageLabel.textContent, 'Message');
    assert.equal(page.message.placeholder, 'Your enquiry');
    page.choose('process');
    assert.equal(page.input.required, true);
    page.choose('mcp');
    assert.equal(page.fields.hidden, true);
    assert.equal(page.input.disabled, true);
    assert.equal(page.messageLabel.textContent, 'Which program?');
    assert.equal(page.message.value, 'My notes');
  });

  test(`${route}: only the MCP query is recognized and the process fragment takes precedence`, () => {
    assert.equal(contactPage(`https://pugliai.com${route}?interesse=process`).inquiry.value, 'other');
    assert.equal(contactPage(`https://pugliai.com${route}?interesse=mcp#valuta-processo`).inquiry.value, 'process');
  });

  test(`${route}: a same-page CTA selects process intake and allows a later manual choice`, () => {
    const page = contactPage(`https://pugliai.com${route}`);
    assert.equal(page.fields.hidden, true);
    page.click(`${route}#valuta-processo`);
    assert.equal(page.inquiry.value, 'process');
    assert.equal(page.input.required, true);
    assert.equal(page.fields.disabled, false);
    assert.equal(page.submit.textContent, 'Evaluate');
    page.choose('other');
    assert.equal(page.input.required, false);
    assert.equal(page.fields.hidden, true);
    assert.equal(page.message.placeholder, 'Your enquiry');
  });

  test(`${route}: repeated fragment visits work without reacting to modified/external clicks`, () => {
    const page = contactPage(`https://pugliai.com${route}#valuta-processo`);
    assert.equal(page.inquiry.value, 'process');
    page.choose('other');
    page.click('#valuta-processo', { ctrlKey: true });
    page.click('https://example.com/contatti.html#valuta-processo');
    assert.equal(page.inquiry.value, 'other');
    page.click('#valuta-processo');
    assert.equal(page.inquiry.value, 'process');
    page.choose('other');
    page.navigateHash('#valuta-processo');
    assert.equal(page.inquiry.value, 'process');
  });
}
