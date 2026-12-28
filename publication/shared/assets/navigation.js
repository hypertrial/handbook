// The native disclosures also work without JavaScript.
(() => {
  document.querySelector('.ht-footer p span').textContent = new Date().getFullYear();
  const menus = [...document.querySelectorAll('.site-bar details')];

  menus.forEach(menu => {
    const summary = menu.querySelector('summary');
    let pointerType = '';
    const open = () => {
      menus.forEach(other => { if (other !== menu) other.open = false; });
      menu.open = true;
    };

    menu.addEventListener('toggle', () => {
      if (menu.open) menus.forEach(other => { if (other !== menu) other.open = false; });
    });
    menu.addEventListener('pointerenter', event => {
      if (event.pointerType === 'mouse' && !menus.some(other =>
        other !== menu && other.querySelector('div').contains(document.activeElement))) open();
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
      if (event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open = false;
    });
  });
  document.addEventListener('pointerdown', event => {
    menus.forEach(menu => { if (!menu.contains(event.target)) menu.open = false; });
  });
  document.addEventListener('focusin', event => {
    menus.forEach(menu => { if (!menu.contains(event.target)) menu.open = false; });
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      const menu = menus.find(item => item.open);
      if (menu) {
        menu.open = false;
        menu.querySelector('summary').focus();
      }
    }
  });
})();
