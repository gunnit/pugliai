const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = fs.readFileSync(path.join(__dirname, '../../src/assets/js/process-intake.js'), 'utf8');

function contactPage(url) {
  const handlers = { window: {}, document: {}, inquiry: {}, form: {} };
  const input = {
    id: 'process-systems', name: 'process_systems', classList: { remove() {} },
    setAttribute() {}, removeAttribute() {}, setCustomValidity() {},
  };
  const volume = { ...input, id: 'work-volume', name: 'work_volume' };
  const fields = { style: {}, querySelectorAll: selector => selector.startsWith('label') ? [] : [input, volume] };
  const prompts = { other: ['Message', 'Your enquiry'], mcp: ['Which program?', 'Check overdue orders'] };
  const inquiry = {
    value: 'other',
    options: ['other', 'process', 'mcp', 'voiceai', 'knowledgeai', 'poc', 'training', 'technical',
      'agents', 'infrastructure', 'consulting', 'demo', 'quote', 'roi'].map(value => {
        const [message, placeholder] = prompts[value] || [value, value + ' example'];
        return { value, dataset: { message, placeholder } };
      }),
    get selectedOptions() { return this.options.filter(option => option.value === this.value); },
    addEventListener: (name, fn) => { handlers.inquiry[name] = fn; },
  };
  const plan = { options: ['', 'starter', 'business', 'enterprise', 'team', 'accelerator', 'transformation',
    'partnership', 'rapid', 'standard', 'advanced', 'executive', 'technical', 'tailored'].map(value => ({ value })) };
  const request = { options: ['', 'demo', 'quote', 'assessment'].map(value => ({ value })) };
  const task = { options: ['', 'quotes', 'documents', 'stock', 'updates'].map(value => ({ value })),
    dataset: { message: 'Which software?', placeholder: 'Name and version' } };
  for (const control of [plan, request, task]) {
    control.addEventListener = (name, fn) => { control[name] = fn; };
  }
  const options = {
    firstElementChild: { classList: { toggle() {} } },
    querySelector: selector => ({ '[data-plan-choice]': plan, '[data-request-choice]': request, '[data-task-choice]': task })[selector],
  };
  const message = { id: 'message' };
  const messageLabel = {};
  const submit = {};
  const elements = {
    '[name="inquiry_type"]': inquiry, '[data-process-fields]': fields,
    '[name="plan"]': plan, '[name="request_type"]': request, '[data-intake-options]': options,
    '[name="connector_task"]': task,
    '[name="message"]': message, 'label[for="message"]': messageLabel, '[data-submit-label]': submit,
  };
  const form = {
    dataset: { processSubmit: 'Evaluate', generalSubmit: 'Send' },
    querySelector: selector => elements[selector] || null,
    addEventListener(name, fn) { handlers.form[name] = fn; },
  };
  const window = { location: new URL(url), addEventListener: (name, fn) => { handlers.window[name] = fn; }, setTimeout: fn => fn() };
  const document = { readyState: 'complete', querySelectorAll: () => [form], addEventListener: (name, fn) => { handlers.document[name] = fn; } };
  vm.runInNewContext(source, { window, document, URL });
  return {
    inquiry, input, volume, fields, message, messageLabel, submit, plan, request, task, options,
    typeSystems(value) { input.value = value; handlers.form.input({ target: input }); },
    reset: () => handlers.form.reset(),
    choose(value) { inquiry.value = value; handlers.inquiry.change(); },
    navigateHash(hash) { window.location.hash = hash; handlers.window.hashchange(); },
    click(href, modifiers = {}) {
      const anchor = { href: new URL(href, window.location).href, target: '', hasAttribute: () => false };
      handlers.document.click({ button: 0, target: { closest: () => anchor }, ...modifiers });
    },
  };
}

for (const route of ['/contatti.html', '/en/contact.html']) {
  test(`${route}: connector tasks are editable and limited to relevant enquiries`, () => {
    const base = `https://pugliai.com${route}?`;
    for (const task of ['quotes', 'documents', 'stock', 'updates']) {
      const page = contactPage(base + 'interesse=mcp&richiesta=assessment&caso=' + task);
      assert.equal(page.task.value, task);
      assert.equal(page.task.disabled, false);
      assert.equal(page.task.hidden, false);
      assert.equal(page.options.hidden, false);
      assert.equal(page.plan.disabled, true);
      assert.equal(page.messageLabel.textContent, 'Which software?');
      page.task.value = '';
      page.task.change();
      assert.equal(page.messageLabel.textContent, 'Which program?');
      page.task.value = 'stock';
      page.task.change();
      page.navigateHash('#richiesta');
      assert.equal(page.task.value, 'stock');
      page.choose('voiceai');
      assert.equal(page.task.disabled, true);
      assert.equal(page.task.value, '');
      page.reset();
      assert.equal(page.task.value, task);
    }
    for (const query of ['caso=stock', 'interesse=mcp&caso=unknown', 'interesse=roi&caso=updates',
      'interesse=mcp&caso=stock&piano=starter', 'interesse=mcp&caso=quotes#valuta-processo']) {
      const page = contactPage(base + query);
      assert.equal(page.task.disabled, true, query);
      assert.equal(page.task.value, '', query);
    }
  });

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
    assert.equal(page.messageLabel.textContent, 'voiceai');
    assert.equal(page.message.placeholder, 'voiceai example');
    page.choose('process');
    assert.equal(page.input.required, true);
    page.choose('mcp');
    assert.equal(page.fields.hidden, true);
    assert.equal(page.input.disabled, true);
    assert.equal(page.messageLabel.textContent, 'Which program?');
    assert.equal(page.message.value, 'My notes');
  });

  test(`${route}: valid topics, plans and actions work with the contact anchor`, () => {
    for (const [topic, plan, request] of [
      ['mcp', 'starter', 'quote'], ['voiceai', 'business', 'demo'], ['knowledgeai', 'team', 'quote'],
      ['consulting', 'transformation', 'assessment'], ['poc', 'rapid', 'quote'], ['poc', 'standard', 'quote'],
      ['poc', 'advanced', 'assessment'], ['training', 'technical', 'quote'], ['training', 'tailored', 'assessment'],
      ['training', 'executive', 'quote'], ['infrastructure', '', 'assessment'], ['agents', '', 'demo'],
      ['demo', '', 'demo'], ['quote', '', 'quote'], ['roi', '', ''], ['technical', '', ''],
    ]) {
      const page = contactPage(`https://pugliai.com${route}?interesse=${topic}&piano=${plan}&richiesta=${request}#richiesta`);
      assert.equal(page.inquiry.value, topic);
      assert.equal(page.plan.value, plan);
      assert.equal(page.plan.disabled, !plan);
      assert.equal(page.request.value, request);
      assert.equal(page.request.disabled, !request);
      assert.equal(page.options.hidden, !plan && (!request || request === topic));
      assert.equal(page.fields.disabled, true);
      page.choose('other');
      assert.equal(page.options.hidden, true);
      assert.equal(page.plan.disabled, true);
      assert.equal(page.request.disabled, true);
      page.reset();
      assert.equal(page.plan.value, plan);
      assert.equal(page.request.value, request);
    }
  });

  test(`${route}: unknown inputs are ignored and process details require explicit intent`, () => {
    for (const topic of ['process', 'constructor', '__proto__', 'unknown', 'email%40example.org']) {
      const page = contactPage(`https://pugliai.com${route}?interesse=${topic}&piano=business&richiesta=quote`);
      assert.equal(page.inquiry.value, 'other');
      assert.equal(page.plan.disabled, true);
      assert.equal(page.request.disabled, true);
    }
    const mixed = contactPage(`https://pugliai.com${route}?interesse=knowledgeai&piano=starter&richiesta=x#richiesta`);
    assert.equal(mixed.inquiry.value, 'knowledgeai');
    assert.equal(mixed.plan.disabled, true);
    assert.equal(mixed.request.disabled, true);
    const page = contactPage(`https://pugliai.com${route}?interesse=mcp&piano=business&richiesta=demo#valuta-processo`);
    assert.equal(page.inquiry.value, 'process');
    assert.equal(page.input.required, true);
    assert.equal(page.volume.required, false);
    assert.equal(page.plan.disabled, true);
    assert.equal(page.request.disabled, true);
    page.navigateHash('#richiesta');
    assert.equal(page.inquiry.value, 'mcp');
    assert.equal(page.plan.value, 'business');
    assert.equal(page.input.disabled, true);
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

  test(`${route}: returning to the form keeps typed process details active`, () => {
    const page = contactPage(`https://pugliai.com${route}#valuta-processo`);
    page.typeSystems('ERP');
    page.navigateHash('#richiesta');
    assert.equal(page.inquiry.value, 'process');
    assert.equal(page.fields.hidden, false);
    assert.equal(page.input.disabled, false);
    assert.equal(page.input.value, 'ERP');
  });

  test(`${route}: jumping back to the form preserves edited plans, requests and topics`, () => {
    const page = contactPage(`https://pugliai.com${route}?interesse=mcp&piano=starter&richiesta=quote`);
    page.plan.value = 'business';
    page.plan.change();
    page.navigateHash('#richiesta');
    assert.equal(page.plan.value, 'business');
    page.request.value = 'demo';
    page.request.change();
    page.navigateHash('#richiesta');
    assert.equal(page.request.value, 'demo');
    page.navigateHash('#valuta-processo');
    page.choose('voiceai');
    page.navigateHash('#richiesta');
    assert.equal(page.inquiry.value, 'voiceai');
    assert.equal(page.plan.disabled, true);
    assert.equal(page.request.disabled, true);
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
