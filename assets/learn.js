// The catalog, checkmarks and searches only exist in the open tab.
(() => {
  'use strict';
  const main = document.querySelector('.learn-page');
  if (!main) return;
  const $ = selector => main.querySelector(selector);
  const all = selector => Array.from(main.querySelectorAll(selector));
  const ui = JSON.parse($('#lk-ui').textContent);
  const number = i => i.toLocaleString(document.documentElement.lang === 'ar' ? 'ar-EG' : document.documentElement.lang);
  const create = (tag, cls, text = '') => {
    const el = document.createElement(tag);
    el.className = cls;
    el.textContent = text;
    return el;
  };
  const search = $('#learn-search');
  const entries = all('details[data-faq],[data-lk-group]');
  const extra = $('.guide-show-more');
  const filters = all('[data-lk-filter]');
  const normalized = s => s.toLowerCase().normalize('NFD').replace(/[\p{M}ـ]/gu,'')
    .replace(/ß/g, 'ss').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const texts = entries.map(el => normalized(el.textContent));
  let group = 'all', browsing = false, previousExpanded = false;
  function refresh() {
    const words = normalized(search.value).split(' ').filter(Boolean);
    const active = words.length > 0 || group !== 'all';
    let hits = 0;
    entries.forEach((item, i) => {
      item.hidden = (group !== 'all' && item.dataset.lkGroup !== group) || !words.every(word => texts[i].includes(word));
      if (!item.hidden) hits++;
    });
    for (const h of all('.faq-group')) {
      h.hidden = !h.nextElementSibling.querySelector('details:not([hidden])');
      $('.toc a[href="#'+h.id+'"]').hidden = h.hidden;
    }
    if ($('.lk-references')) {
      $('.lk-references').hidden = !hits;
      if ($('.lk-cases')) $('.lk-cases').hidden = active;
    }
    for (const block of all('[data-lk-section]')) block.hidden = !block.querySelector('details:not([hidden])');
    for (const filter of filters) filter.setAttribute('aria-pressed', String(filter.dataset.lkFilter === group));
    if (extra) {
      if (!browsing && active) previousExpanded = extra.open;
      if (active || browsing) extra.open = active || previousExpanded;
      extra.querySelector('summary').hidden = active;
      extra.hidden = !extra.querySelector('.art-card:not([hidden])');
      $('.lk-grid').hidden = !$('.lk-grid').querySelector('a:not([hidden])');
    }
    browsing = active;
    $('#lk-clear').hidden = !search.value;
    $('#lk-empty').hidden = !!hits;
    $('#lk-count').textContent = active ? ui.results+' · '+number(hits) : '';
    if ($('.lk-random')) $('.lk-random').disabled = hits === 0;
  }
  const visit = (el, expand) => {
    if (!el) return;
    if (el.matches('details') && expand) el.open = true;
    const target = el.matches('details') ? el.querySelector('summary') : el;
    if (!target.matches('summary, a, button, input')) target.tabIndex = -1;
    target.focus({preventScroll:true});
    el.scrollIntoView({block:'start'});
  };
  if (search) {
    $('.lk-find').hidden = false;
    if ($('.lk-tools')) $('.lk-tools').hidden = false;
    search.addEventListener('input',refresh);
    const submit = () => {
      const found = entries.filter(el => !el.hidden && (!extra || extra.open || !extra.contains(el)));
      visit(found[0] || $('#lk-empty'),found.length===1);
    };
    $('#lk-submit').onclick = submit;
    search.onkeydown = event => { if (event.key === 'Enter' && !event.isComposing) submit(); };
    $('#lk-clear').onclick = () => { search.value = ''; refresh(); search.focus(); };
    for (const button of filters) button.onclick = () => { group = button.dataset.lkFilter; refresh(); };
    if (extra) extra.ontoggle = () => { extra.querySelector('summary').textContent = extra.open ? ui.less : ui.more; };
    let previous;
    if ($('.lk-random')) $('.lk-random').onclick = () => {
      const hits = entries.filter(el => !el.hidden);
      if (!hits.length) return;
      const choices = hits.length === 1 ? hits : hits.filter(el => el !== previous);
      previous = choices[Math.floor(Math.random()*choices.length)];
      if (previous.tagName === 'A') location.assign(previous.href);
      else visit(previous,true);
    };
    refresh();
  }

  for (const item of all('.journey-episode, details[data-faq]')) {
    const tools = create('div','lk-row');
    const copy = create('button','lk-link',ui.copy);
    copy.type = 'button';
    copy.onclick = async () => {
      const href = location.origin + location.pathname + '#' + item.id;
      try {
        await navigator.clipboard.writeText(href);
        copy.textContent = ui.copied;
        setTimeout(() => { copy.textContent = ui.copy; },2000);
      } catch {
        const input = tools.querySelector('input') || create('input','lk-copy-field');
        input.readOnly = true;
        input.setAttribute('aria-label',ui.copy);
        input.value = href;
        tools.append(input);
        input.select();
      }
    };
    if (main.dataset.learn === 'tutorials') {
      const steps = [...item.querySelectorAll('ol > li')];
      const done = create('span','lk-done');
      done.setAttribute('role','status');
      const bar = create('progress','lk-meter');
      bar.setAttribute('aria-label',ui.steps);
      bar.max = steps.length;
      const reset = create('button','lk-link',ui.reset);
      reset.type = 'button';
      function sync() {
        const count = inputs.filter(box => box.checked).length;
        done.textContent = ui.steps+' · '+number(count)+' / '+number(steps.length);
        bar.value = count;
        reset.disabled = !count;
        item.classList.toggle('lk-finished',count===steps.length);
      }
      const inputs = steps.map((li,i) => {
        const box = create('input','lk-check');
        box.type = 'checkbox';
        box.setAttribute('aria-label',number(i+1)+'. '+li.textContent);
        box.onchange = sync;
        li.prepend(box);
        return box;
      });
      reset.onclick = () => { inputs.forEach(box => {box.checked = false;}); sync(); inputs[0].focus(); };
      tools.append(done,bar,reset);
      sync();
    }
    tools.append(copy);
    item.append(tools);
  }
  function linked() {
    const el = document.getElementById(location.hash.slice(1));
    if (!el || !main.contains(el) || !el.matches('details[id],.journey-season,.faq-group')) return;
    if (el.hidden || el.closest('[hidden]')) {
      group = 'all';
      search.value = '';
      refresh();
    }
    visit(el,true);
  }
  window.addEventListener('hashchange',linked);
  if (location.hash) requestAnimationFrame(linked);

  const meter = $('.lk-progress');
  if (meter) {
    const article = $('.article');
    let scheduled = false;
    function progress() {
      scheduled = false;
      const r = article.getBoundingClientRect();
      meter.value = 100*Math.max(0,Math.min(1,(innerHeight-r.top)/Math.max(1,r.height)));
    }
    function update() {
      if (!scheduled) requestAnimationFrame(progress);
      scheduled = true;
    }
    for (const evt of ['scroll','resize','load']) window.addEventListener(evt,update,{passive:true});
    progress();
  }
})();
