// The examples use fictional data. Choices never leave this page.
(() => {
  const page = document.querySelector('.why-page');
  if (!page) return;
  const one = selector => page.querySelector(selector);
  const all = selector => [...page.querySelectorAll(selector)];

  function showChoice(selector, selected) {
    all(selector).forEach((element, index) => {
      element.hidden = index !== selected;
    });
  }

  function choices(selector, onSelect, canClear = false) {
    const buttons = all(selector);
    buttons.forEach((button, index) => {
      button.addEventListener('click', () => {
        const selected = canClear && button.getAttribute('aria-pressed') === 'true' ? -1 : index;
        buttons.forEach((item, n) => item.setAttribute('aria-pressed', String(n === selected)));
        onSelect(selected);
      });
    });
  }

  choices('[data-mode]', index => showChoice('.chapter', index));
  choices('[data-desk]', index => showChoice('.outcome > div', index));
  choices('.choices button', index => {
    showChoice('#result > div', index + 1);
    one('#result').classList.toggle('yes', index === 0);
  }, true);

  const reserve = one('#reserve');
  reserve.addEventListener('click', () => {
    const planned = one('#reserved').hidden;
    reserve.setAttribute('aria-pressed', String(planned));
    one('#reserved').hidden = !planned;
    one('#wishlist').hidden = planned;
    showChoice('#cash > span', Number(planned));
    showChoice('#reserve > span', Number(planned));
    one('#meter').style.width = planned ? '82.5%' : '65%';
  });

  one('#time').addEventListener('click', () => {
    const opened = one('#openLetter').hidden;
    one('#sealed').hidden = opened;
    one('#openLetter').hidden = !opened;
    showChoice('#time > span', Number(opened));
  });

  // Use the direct screenshot link if a native dialog isn't supported.
  const dialog = one('#sharing');
  const preview = one('#view-sharing');
  if (dialog.showModal) {
    preview.setAttribute('aria-haspopup', 'dialog');
    preview.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
      event.preventDefault();
      dialog.showModal();
      dialog.scrollTop = 0;
    });
    dialog.addEventListener('click', event => {
      if (event.target === dialog) dialog.close();
    });
  }
})();
