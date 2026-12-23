// All exercises use sample values. Nothing leaves this page.
(() => {
  for (const demo of document.querySelectorAll('.fd-demo')) {
    const status = demo.querySelector('.fd-status');
    const reset = demo.querySelector('.fd-reset');
    const data = demo.dataset;
    let restart;
    function write(text) {
      status.textContent = text;
    }
    const checks = [...demo.querySelectorAll('input[type="checkbox"]')];
    if (checks.length) {
      const meter = demo.querySelector('.fd-meter');
      const bar = meter.querySelector('progress');
      const budget = data.example === 'occasions';
      const cash = new Intl.NumberFormat(demo.lang, {
        style: 'currency', currency: 'USD', maximumFractionDigits: 0
      });
      const amount = n => '\u2068' + cash.format(n) + '\u2069';
      bar.max = budget ? 80 : checks.length;
      function sum() {
        const total = checks.reduce((n, input) => n + (input.checked ? Number(input.value) : 0), 0);
        bar.value = Math.min(total, bar.max);
        const left = bar.max - total;
        meter.classList.toggle('fd-over', left < 0);
        if (budget) {
          const cost = data.spent.replace('{sum}', amount(total)).replace('{budget}', amount(bar.max));
          write(cost + ' · ' + (left < 0 ? data.over : data.left).replace('{amount}', amount(Math.abs(left))));
        } else {
          write(left ? '\u2066' + total + ' / ' + checks.length + '\u2069' : data.finish);
        }
      }
      checks.forEach(input => input.addEventListener('change', sum));
      restart = () => {
        checks.forEach(input => { input.checked = false; });
        sum();
      };
      meter.hidden = false;
    } else if (data.example === 'smart-sharing') {
      const items = [...demo.querySelectorAll('li')];
      const buttons = [...demo.querySelectorAll('.fd-action')];
      function show(index, move) {
        items.forEach((li, i) => {
          li.hidden = i > index;
          li.classList.toggle('fd-current', i === index);
        });
        buttons.forEach((button, i) => { button.hidden = i !== index; });
        write(buttons[index] ? '' : status.dataset.finish);
        if (move) (buttons[index] || reset).focus({preventScroll: true});
      }
      buttons.forEach((button, i) => button.addEventListener('click', () => show(i + 1, true)));
      restart = () => show(0, false);
    } else {
      const stars = data.example === 'watchlists';
      const options = [...demo.querySelectorAll('[aria-pressed]')];
      function choose(n) {
        options.forEach((button, i) => {
          button.setAttribute('aria-pressed', String(n === i));
          if (stars) button.classList.toggle('fd-lit', i <= n);
        });
        if (!stars) return write(options[n].dataset.tip);
        const {own, other} = status.dataset;
        write((n < 0 ? '' : own + ' · \u2066' + (n + 1) + ' / 5\u2069\n') + other + ' · \u20664 / 5\u2069');
      }
      options.forEach((button, i) => button.addEventListener('click', () => choose(i)));
      restart = () => choose(stars ? -1 : data.example === 'connect-care' ? 2 : 0);
    }
    restart();
    reset.hidden = false;
    reset.addEventListener('click', () => {
      restart();
      if (data.example === 'smart-sharing') demo.querySelector('.fd-action').focus({preventScroll: true});
    });
  }
})();
