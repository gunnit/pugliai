// Local simulation. The only data used are the quantities in the visible record.
(() => {
  const demo = document.querySelector('.stock-demo');
  if (!demo) return;

  const it = demo.lang === 'it';
  const slider = demo.querySelector('#stock-units');
  const quantity = demo.querySelector('[data-stock-quantity]');
  const available = Number(demo.querySelector('[data-stock-total]').textContent)
    - Number(demo.querySelector('[data-stock-reserved]').textContent);
  const buttons = demo.querySelectorAll('[data-stock-action]');
  const replies = demo.querySelectorAll('[data-stock-reply]');
  const stock = demo.querySelector('[data-stock-reply="stock"]');

  function show(action) {
    for (const button of buttons) {
      button.setAttribute('aria-pressed', String(button.dataset.stockAction === action));
    }
    for (const reply of replies) reply.hidden = reply.dataset.stockReply !== action;
  }

  function checkStock() {
    const requested = slider.valueAsNumber;
    const missing = requested - available;
    quantity.textContent = requested;
    let answer, detail;
    if (missing > 0) {
      answer = it
        ? (missing === 1 ? 'No, manca un pezzo.' : `No, mancano ${missing} pezzi.`)
        : `No, you’re ${missing} ${missing === 1 ? 'unit' : 'units'} short.`;
      detail = it
        ? `Puoi offrirne ${available}. Prima di prometterne ${requested}, verifica quando arriverà la prossima fornitura.`
        : `You can offer ${available}. Check when the next delivery is due before promising ${requested}.`;
    } else {
      answer = it
        ? (requested === 1 ? 'Sì, puoi offrire un pezzo.' : `Sì, puoi offrire ${requested} pezzi.`)
        : `Yes, you can offer ${requested} ${requested === 1 ? 'unit' : 'units'}.`;
      detail = it
        ? `Hai ${available} pezzi disponibili. La richiesta controlla le scorte e lascia il magazzino invariato.`
        : `You have ${available} units available. Checking stock leaves the inventory unchanged.`;
    }
    stock.querySelector('strong').textContent = answer;
    stock.querySelector('p:last-child').textContent = detail;
    show('stock');
  }

  slider.addEventListener('input', checkStock);
  for (const button of buttons) {
    button.addEventListener('click', () => show(button.dataset.stockAction));
  }
  checkStock();
  document.querySelector('.stock-instructions').hidden = false;
  demo.querySelector('.stock-demo__quantity').hidden = false;
  demo.querySelector('.stock-demo__actions').hidden = false;
  demo.classList.add('is-interactive');
  const recording = document.querySelector('.stock-video');
  recording.addEventListener('toggle', () => {
    if (!recording.open) recording.querySelector('video').pause();
  });
})();
