// All examples and assessment links are available before enhancement.
(() => {
  const comparison = document.querySelector('.connector-comparison');
  if (!comparison) return;
  const choices = comparison.querySelector('fieldset');
  const examples = comparison.querySelectorAll('.connector-result');
  function showChoice() {
    const selected = choices.querySelector('input:checked');
    if (!selected) return;
    examples.forEach(example => {
      example.hidden = example.id !== selected.getAttribute('aria-controls');
    });
  }
  choices.addEventListener('change', showChoice);
  window.addEventListener('pageshow', showChoice);
  showChoice();
  choices.hidden = false;
})();
