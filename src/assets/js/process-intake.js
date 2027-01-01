/** Progressive enhancement for contact enquiries; no process data is sent on other routes. */
(function () {
  'use strict';

  const subscriptions = ['starter', 'business', 'enterprise'];
  const programmes = ['accelerator', 'transformation', 'partnership'];
  const plans = {
    mcp: subscriptions, voiceai: subscriptions, knowledgeai: ['team', 'business', 'enterprise'],
    consulting: programmes, quote: programmes,
    training: ['executive', 'technical', 'tailored'], poc: ['rapid', 'standard', 'advanced']
  };

  function choose(control, value) {
    const match = Array.from(control.options).find(option => !option.disabled && option.value === value);
    control.value = match ? match.value : '';
    control.disabled = !control.value;
  }

  // The floating button can cover fields in the single-column layout.
  // Leave the dialogue alone so an open conversation stays usable.
  function keepFormClear(form) {
    const launcher = document.getElementById('chataziendale-widget-container')?.shadowRoot?.getElementById('launcher');
    if (!launcher || !window.IntersectionObserver) return;
    const compact = window.matchMedia('(max-width: 1023px)');
    let inView = false;
    function sync() {
      launcher.style.visibility = inView && compact.matches ? 'hidden' : '';
    }
    new IntersectionObserver(([entry]) => {
      inView = entry.isIntersecting;
      sync();
    }, { rootMargin: '-80px 0px 0px' }).observe(form);
    compact.addEventListener('change', sync);
  }

  function init() {
    document.querySelectorAll('form[data-process-intake]').forEach(function (form) {
      var inquiry = form.querySelector('[name="inquiry_type"]');
      var fields = form.querySelector('[data-process-fields]');
      var message = form.querySelector('[name="message"]');
      if (!inquiry || !fields || !message) return;
      var messageLabel = form.querySelector('label[for="' + message.id + '"]');
      var submitLabel = form.querySelector('[data-submit-label]');
      if (!messageLabel || !submitLabel) return;
      const options = form.querySelector('[data-intake-options]');
      const plan = form.querySelector('[name="plan"]');
      const task = form.querySelector('[name="connector_task"]');
      const taskChoice = options.querySelector('[data-task-choice]');
      const request = form.querySelector('[name="request_type"]');
      const params = new URL(window.location.href).searchParams;
      let edited = false;

      function setContext(topic) {
        // Never reflect free text from a query in the form. A new manual topic
        // clears the old commercial context without changing a typed message.
        const allowed = plans[topic] || [];
        for (const option of plan.options) {
          option.hidden = option.disabled = !!option.value && !allowed.includes(option.value);
        }
        choose(plan, topic && params.get('piano'));
        // A hosting tier and a software compatibility example are distinct enquiries.
        choose(task, topic === 'mcp' && plan.disabled && params.get('caso'));
        choose(request, topic && params.get('richiesta'));
        const sameRequest = ['demo', 'quote'].includes(topic);
        if (sameRequest && request.value !== topic) choose(request, '');
        const showRequest = !sameRequest && !request.disabled;
        const showContext = !task.disabled || !plan.disabled;
        taskChoice.hidden = task.disabled;
        options.querySelector('[data-plan-choice]').hidden = plan.disabled;
        options.querySelector('[data-request-choice]').hidden = !showRequest;
        options.hidden = !showContext && !showRequest;
        options.firstElementChild.classList.toggle('form__row--2', showContext && showRequest);
      }

      function update() {
        var process = inquiry.value === 'process';
        fields.hidden = !process;
        fields.disabled = !process;
        fields.style.display = process ? 'flex' : 'none';
        fields.querySelectorAll('input, select, textarea').forEach(function (field) {
          field.disabled = !process;
          field.required = process && field.name === 'process_systems';
          if (field.required) field.setAttribute('aria-required', 'true');
          else field.removeAttribute('aria-required');
          if (!process) {
            field.setCustomValidity('');
            field.classList.remove('error');
            field.removeAttribute('aria-invalid');
            var error = form.querySelector('#' + field.id + '-error');
            if (error) { error.textContent = ''; error.style.display = 'none'; }
          }
        });
        fields.querySelectorAll('label[for="process-systems"]').forEach(function (label) {
          label.classList.toggle('form-label--required', process);
        });
        const prompt = task.value && !task.disabled ? taskChoice : inquiry.selectedOptions[0] || inquiry.options[0];
        messageLabel.textContent = prompt.dataset.message;
        message.placeholder = prompt.dataset.placeholder;
        submitLabel.textContent = process ? form.dataset.processSubmit : form.dataset.generalSubmit;
      }

      function activate(hash) {
        edited = false;
        const interest = params.get('interesse');
        const requested = interest !== 'process' && interest !== 'other' &&
          Array.from(inquiry.options).some(option => option.value === interest);
        const topic = hash === '#valuta-processo' ? 'process' : requested ? interest : 'other';
        inquiry.value = topic;
        setContext(topic === 'process' || topic === 'other' ? null : topic);
        update();
      }

      // A link back to the form is only a scroll target after someone edits a
      // selection. An explicit assessment link can still open the process fields.
      window.addEventListener('hashchange', function () {
        if (window.location.hash === '#valuta-processo' || (!edited && window.location.hash === '#richiesta')) activate(window.location.hash);
      });
      document.addEventListener('click', function (event) {
        if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        var anchor = event.target.closest('a[href]');
        if (!anchor || anchor.hasAttribute('download') || (anchor.target && anchor.target !== '_self')) return;
        var destination = new URL(anchor.href, window.location.href);
        if (destination.origin === window.location.origin && destination.pathname === window.location.pathname &&
            destination.search === window.location.search && destination.hash === '#valuta-processo') activate(destination.hash);
      });
      // A jump to the same form must not discard the context of typed details.
      form.addEventListener('input', function () { edited = true; });
      inquiry.addEventListener('change', function () { edited = true; setContext(null); update(); });
      plan.addEventListener('change', function () { edited = true; });
      task.addEventListener('change', function () { edited = true; update(); });
      request.addEventListener('change', function () { edited = true; });
      form.addEventListener('reset', function () { window.setTimeout(() => activate(window.location.hash), 0); });
      activate(window.location.hash);
      // The deferred chat embed runs after this script.
      window.addEventListener('load', () => keepFormClear(form), { once: true });
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
