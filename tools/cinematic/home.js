import { animate as motionAnimate } from 'motion/mini';

import { setupScene } from './scene-motion.js';

const uiAnimations = new Set();
function animate(...args) {
  const animation = motionAnimate(...args);
  uiAnimations.add(animation);
  animation.then(() => uiAnimations.delete(animation));
  return animation;
}
document.documentElement.addEventListener('scene-reset', () => {
  uiAnimations.forEach((animation) => animation.cancel());
  uiAnimations.clear();
});

const motionAllowed = () => document.documentElement.dataset.motion === 'active';
setupScene();

const tabs = [...document.querySelectorAll('[role="tab"]')];
function activateTab(tab, moveFocus = false) {
  tabs.forEach((item) => {
    const active = item === tab;
    item.setAttribute('aria-selected', String(active));
    item.tabIndex = active ? 0 : -1;
    document.getElementById(item.getAttribute('aria-controls')).hidden = !active;
  });
  if (moveFocus) tab.focus({ preventScroll: true });
  if (motionAllowed()) {
    const panel = document.getElementById(tab.getAttribute('aria-controls'));
    animate(panel, { opacity: [0, 1], transform: ['translateY(6px)', 'translateY(0px)'] }, { duration: 0.22, ease: 'easeOut' });
  }
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => activateTab(tab));
  tab.addEventListener('keydown', (event) => {
    let next;
    if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
    if (event.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
    if (matchMedia('(max-width: 760px)').matches && ['ArrowUp', 'ArrowDown'].includes(event.key)) {
      next = (index + 2) % tabs.length;
    }
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = tabs.length - 1;
    if (next !== undefined) { event.preventDefault(); activateTab(tabs[next], true); }
  });
});

function openLinkedQuestion() {
  const id = window.location.hash.slice(1);
  if (!id) return;
  const question = document.getElementById(id);
  if (question?.matches('.question-list details')) question.open = true;
}
window.addEventListener('hashchange', openLinkedQuestion);
openLinkedQuestion();

// All changes are local to this sample order. Switching departments keeps its date.
function setupOrderDemo(demo) {
  const roles = demo.querySelector('fieldset');
  const pickup = demo.querySelector('[data-pickup]');
  const replies = demo.querySelectorAll('[data-reply]');
  const action = demo.querySelector('[data-confirm]');
  const logistics = roles.querySelector('[value="logistics"]');
  let changed = false;

  function render() {
    const state = logistics.checked
      ? (changed ? 'changed' : 'logistics')
      : (changed ? 'updated' : 'sales');
    pickup.textContent = changed ? pickup.dataset.tomorrow : pickup.dataset.today;
    replies.forEach((reply) => { reply.hidden = reply.dataset.reply !== state; });
    action.hidden = state === 'sales';
    action.textContent = changed ? action.dataset.reset : action.dataset.confirm;
    action.classList.toggle('is-reset', changed);
  }

  roles.addEventListener('change', render);
  action.addEventListener('click', () => {
    if (!changed && !logistics.checked) return;
    changed = !changed;
    if (!changed) {
      const sales = roles.querySelector('[value="sales"]');
      sales.checked = true;
      sales.focus({ preventScroll: true });
    }
    render();
  });
  roles.hidden = false;
  render();
}
document.querySelectorAll('[data-order-demo]').forEach(setupOrderDemo);

document.querySelectorAll('.question-list details').forEach((detail) => {
  detail.addEventListener('toggle', () => {
    if (detail.open && motionAllowed()) {
      animate(detail.querySelector('.answer'), { opacity: [0, 1], transform: ['translateY(-4px)', 'translateY(0px)'] }, { duration: 0.2 });
    }
  });
});

// Use the displayed client year as a fallback; no analytics or third-party embeds.
document.querySelector('#year').textContent = String(new Date().getFullYear());
