// The native disclosure also works without JavaScript.
(() => {
  document.querySelector('.ht-footer p span').textContent = new Date().getFullYear();
  const menu = document.querySelector('.site-bar details');
  const summary = menu.querySelector('summary');
  let pointerType = '';

  menu.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse') menu.open = true;
  });
  menu.addEventListener('pointerleave', event => {
    if (event.pointerType === 'mouse' && !menu.querySelector('div').contains(document.activeElement)) {
      menu.open = false;
    }
  });
  summary.addEventListener('pointerdown', event => { pointerType = event.pointerType; });
  summary.addEventListener('click', event => {
    if (event.detail > 0 && pointerType === 'mouse' && menu.open) event.preventDefault();
  });
  menu.addEventListener('focusout', event => {
    if (!menu.contains(event.relatedTarget)) menu.open = false;
  });
  document.addEventListener('pointerdown', event => {
    if (!menu.contains(event.target)) menu.open = false;
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.open) {
      menu.open = false;
      summary.focus();
    }
  });
})();
