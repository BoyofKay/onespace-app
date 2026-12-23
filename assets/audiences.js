// All examples and filters are local to the open page. No account or network required.
(() => {
  'use strict';
  const root = document.querySelector('.audience-page');
  if (!root) return;
  const $ = q => root.querySelector(q);
  const all = q => [...root.querySelectorAll(q)];
  const {ui, stories, names} = JSON.parse($('#audience-data').textContent);
  const lang = document.documentElement.lang;
  const rtl = document.documentElement.dir === 'rtl';
  const digits = n => n.toLocaleString(lang === 'ar' ? 'ar-EG' : lang, {useGrouping:false});
  const count = (pattern,n) => pattern.replace('{n}', digits(n));
  const img = key => '/assets/space/' + key + '.webp';
  function element(tag, text) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    return node;
  }
  function icon(name) {
    const ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns,'svg');
    const use = document.createElementNS(ns,'use');
    svg.setAttribute('aria-hidden','true');
    use.setAttribute('href','#i-' + name);
    svg.append(use);
    return svg;
  }
  const toggle = (node, pressed) => node.setAttribute('aria-pressed',String(pressed));

  // A Saturday with a five-hour offset, in half-hour slots. Always show both local dates.
  if ($('#time')) {
    const slider = $('#time');
    const clock = new Intl.DateTimeFormat(lang === 'ar' ? 'ar-EG' : lang, {
      hour: 'numeric', minute:'2-digit', hour12: ['en','ar'].includes(lang), timeZone:'UTC'
    });
    const update = () => {
      const slot = Number(slider.value);
      const available = slot >= 26 && slot < 32;
      const spoken = [];
      all('.face').forEach((face, i) => {
        const hour = slot / 2 + 5*i;
        const local = hour % 24;
        const asleep = local < 8 || local >= 23;
        const sun = local >= 7 && local < (i ? 18 : 19);
        face.querySelector('img').src = img(sun ? 'weather' : 'night');
        const time = face.querySelector('strong');
        const date = new Date(Date.UTC(2026,0,3,0,60*hour));
        time.replaceChildren(...clock.formatToParts(date).map(p =>
          p.type === 'dayPeriod' ? element('span',local < 12 ? ui.am : ui.pm) : p.value));
        const state = asleep ? ui.asleep : available ? ui.free :
          (i ? (local < 18 ? ui.work : ui.busy) : (local < 13 ? ui.out : ui.busy));
        const status = face.querySelector('small');
        status.textContent = [ui.people[i], hour >= 24 ? ui.sun : '', state].filter(Boolean).join(' · ');
        spoken.push([face.querySelector('.weather span').textContent, time.textContent, status.textContent].join(' '));
      });
      slider.setAttribute('aria-valuetext', spoken.join(', '));
      $('#match').textContent = available ? ui.durations[31-slot] : slot < 26 ? ui.early : ui.late;
      $('.feedback').classList.toggle('good',available);
      $('#actions a').hidden = !available;
      $('#overlap').hidden = available;
    };
    slider.addEventListener('input',update);
    $('#overlap').onclick = () => {
      slider.value = 26;
      update();
      slider.focus();
    };
    update();
  }

  if ($('#week')) {
    const checks = [false, true, false, false];
    const people = all('[data-person]');
    let person = 0;
    function display() {
      people.forEach((b,i) => toggle(b,person === i));
      const rows = [0,1,2+person].map(i => {
        const button = element('button');
        button.className = checks[i] ? 'row checked' : 'row';
        toggle(button,checks[i]);
        const picture = element('img');
        picture.alt = '';
        picture.src = img(['tasks','dinner','occasions','reminders'][i]);
        const text = element('span');
        text.append(element('b',ui.tasks[i]),element('small',i<2 ? ui.shared : ui.private[person]));
        const mark = element('i');
        mark.className = 'task-mark';
        mark.append(icon('check'));
        button.append(picture,text,mark);
        button.dataset.task = i;
        button.onclick = () => {
          checks[i] = !checks[i];
          display();
          $('[data-task="'+i+'"]').focus({preventScroll:true});
        };
        return button;
      });
      $('#agenda').replaceChildren(...rows);
      $('#visibility').textContent = count(ui.done,Number(checks[0])+Number(checks[1]))+' '+ui.visibility[person];
    }
    people.forEach((b,i) => b.onclick = () => { person = i; display(); });
    display();
  }

  if ($('#options')) {
    const buttons = ui.homes.map(([name,note,rent,travel,outcome]) => {
      const b = element('button');
      b.className = 'compare';
      const street = element('span'), check = element('i');
      street.append(element('b',name),element('small',note));
      check.append(icon('check'));
      b.append(street,element('span',rent),element('span',travel),check);
      toggle(b,false);
      b.onclick = () => {
        const selected = b.getAttribute('aria-pressed') !== 'true';
        buttons.forEach(other => toggle(other,selected && other === b));
        $('#outcome').textContent = selected ? outcome : ui.outcome;
      };
      return b;
    });
    $('#options').replaceChildren(...buttons);
    $('#outcome').textContent = ui.outcome;
  }

  const cards = all('.book');
  const entries = all('.entry');
  const linkByKey = new Map(entries.map(a => [a.dataset.story,a]));
  const pages = cards.length / 3;
  const indexLabel = (i,n) => digits(i+1)+' / '+digits(n);
  let page = 0;
  function shift(n) {
    page = (page + pages + n) % pages;
    cards.forEach((a,i) => a.hidden = Math.floor(i/3) !== page);
    $('#counter').textContent = indexLabel(page,pages);
    const list = $('#cards');
    list.classList.remove('enter');
    void list.offsetWidth;
    list.classList.add('enter');
  }
  shift(0);
  all('[data-page]').forEach(b => b.onclick = () => shift(Number(b.dataset.page)));
  let swipe;
  $('#cards').addEventListener('touchstart', e => {
    swipe = e.touches.length === 1 ? e.touches[0] : null;
  },{passive:true});
  $('#cards').addEventListener('touchend', e => {
    if (!swipe) return;
    const x = e.changedTouches[0].clientX-swipe.clientX;
    const y = e.changedTouches[0].clientY-swipe.clientY;
    if (Math.abs(x)>65 && Math.abs(x)>2*Math.abs(y)) shift((x<0?1:-1)*(rtl?-1:1));
    swipe = null;
  },{passive:true});

  const query = $('#q');
  const norm = value => value.toLowerCase().normalize('NFD').replace(/[\p{M}ـ]/gu,'')
    .replace(/ß/g,'ss').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const index = entries.map(a => {
    const s = stories[a.dataset.story];
    return norm([s.title,s.hook,s.tool,...s.steps,names[s.group]].join(' '));
  });
  let filter = 'all';
  function catalog() {
    const words = norm(query.value).split(' ').filter(Boolean);
    entries.forEach((a,i) => {
      const group = stories[a.dataset.story].group;
      a.hidden = (filter!=='all' && filter!==group) || !words.every(w => index[i].includes(w));
    });
    const total = entries.filter(a => !a.hidden).length;
    all('[data-filter]').forEach(b => toggle(b,b.dataset.filter===filter));
    $('#empty').hidden = total > 0;
    $('#found').textContent = total===1 ? ui.result : count(ui.results,total);
  }
  query.addEventListener('input',catalog);
  all('[data-filter]').forEach(b => b.onclick = () => { filter = b.dataset.filter; catalog(); });
  $('#clear').onclick = () => { query.value = ''; filter = 'all'; catalog(); query.focus(); };
  catalog();
  const collection = $('.journey-show-more');
  collection.ontoggle = () => {
    $('#full span').textContent = collection.open ? ui.hide : ui.browse;
    if (collection.open) collection.scrollIntoView({block:'start'});
  };
  if (location.hash === '#all-stories') collection.open = true;

  // Keep the full scenario URL on each anchor, including for modified clicks and no JS.
  const dialog = $('#reader');
  let reading, position, origin;
  function chapter(n) {
    position = (position + n + reading.length) % reading.length;
    const slug = reading[position];
    const story = stories[slug];
    $('#kind').replaceChildren(icon('spark'),names[story.group]);
    const heading = element('h2',story.title);
    heading.id = 'bookTitle';
    heading.tabIndex = -1;
    const picture = element('img');
    picture.src = img(story.icon);
    picture.alt = '';
    const tool = element('a',story.tool);
    tool.href = story.link;
    tool.append(icon('ext'));
    const full = element('a',ui.full);
    full.href = linkByKey.get(slug).href;
    full.append(icon('arr'));
    const links = element('div');
    links.className = 'chapter-links';
    links.append(tool,full);
    $('#chapter').replaceChildren(picture,heading,...story.steps.map(p => element('p',p)),links);
    $('#position').textContent = indexLabel(position,reading.length);
    $('.pager').hidden = reading.length === 1;
    if (!dialog.open) dialog.showModal();
    dialog.scrollTop = 0;
    heading.focus({preventScroll:true});
  }
  if (typeof dialog.showModal === 'function') {
    all('[data-story]').forEach(a => {
      a.setAttribute('aria-haspopup','dialog');
      a.addEventListener('click',e => {
        if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return;
        const order = a.closest('.catalog') ? entries.filter(item => !item.hidden) : cards;
        reading = order.map(item => item.dataset.story);
        position = reading.indexOf(a.dataset.story);
        if (position < 0) return;
        e.preventDefault();
        origin = a;
        chapter(0);
      });
    });
  }
  $('#close').onclick = () => dialog.close();
  $('#back').onclick = () => chapter(-1);
  $('#next').onclick = () => chapter(1);
  dialog.onkeydown = e => {
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      chapter((e.key==='ArrowRight'?1:-1)*(rtl?-1:1));
    }
  };
  dialog.onclick = e => {
    if (e.target !== dialog) return;
    const r = dialog.getBoundingClientRect();
    if (e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom) dialog.close();
  };
  dialog.onclose = () => origin?.focus({preventScroll:true});
})();
