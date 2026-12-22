// Build-time translations for this page only. The examples never submit data.
(() => {
const messages=JSON.parse(document.getElementById('why-strings').textContent);
const root=document.documentElement.lang==='en'?'/':'/'+document.documentElement.lang+'/';
const W=(key, values={})=>messages[key].replace(/\{(\w+)\}/g,(_,name)=>values[name]);
(()=>{
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const reduced=matchMedia('(prefers-reduced-motion:reduce)');
const animate=(el,a,b,t=500)=>{if(!reduced.matches&&el.animate)el.animate([a,b],{duration:t,easing:'cubic-bezier(.15,.76,.2,1)'})};
const goFocus=el=>{el.setAttribute('tabindex','-1');el.focus({preventScroll:true})};
const stage=$('#why'), art=$('#travel'), details=$('#details'), panel=$('#stage-content');
let playing,chapter=0,choice=null,ret=false;
function play(){
 if(reduced.matches)return;
 clearTimeout(playing);art.classList.remove('play');void art.offsetWidth;art.classList.add('play');playing=setTimeout(()=>art.classList.remove('play'),3200)
}
$('#replay').onclick=play;
if(!reduced.matches && !location.hash)art.classList.add("pending");
if(!reduced.matches && !location.hash)Promise.all([...art.querySelectorAll('img')].map(img=>img.decode().catch(()=>{}))).then(()=>{art.classList.remove("pending");if(!chapter)play()});
const fares=[[W('tr_early_depart'),W('tr_early_arrive'),W('tr_nonstop'),W('tr_early_fare')],[W('tr_late_depart'),W('tr_late_arrive'),W('tr_stop'),W('tr_late_fare')]];
function flight(n){
 choice=n;
 $$('.fare').forEach((b,k)=>b.setAttribute('aria-pressed',String(k===n)));
 const desc=$('.savings');
 desc.textContent=n===null?W('tr_decide'):n===0?W('tr_early_explain'):W('tr_late_explain');
 animate(desc,{transform:'translateY(6px)',opacity:.14},{transform:'none',opacity:1},300);
 $('#continue').disabled=n===null;
 $('#dayTab').disabled=n===null;
}
function travelday(home){
 ret=home;
 $$('.dates button').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===Number(home))));
 const slot=$('#passbody');
 slot.innerHTML='<div dir="ltr"><b>'+(home?'LIS':'LHR')+'</b><img alt="'+W('tr_to')+'" src="/assets/space/flight.webp"><b>'+(home?'LHR':'LIS')+'</b></div><small>'+(home?W('tr_return_route'):W('tr_out_route',{time:fares[choice??0][0]}))+'</small><small>'+(home?W('tr_home_date'):W('tr_out_date'))+'</small>';
 $('#nextpass').textContent=home?W('tr_also_out'):W('tr_also_home');
 animate(slot,{opacity:.2,transform:'translateY(25%) scale(.9)'},{opacity:1,transform:'none'},450);
}
function go(n,el){
 if(el?.tagName==='A'||stage.getBoundingClientRect().top<-90)stage.scrollIntoView({block:'start',behavior:'instant'});
 clearTimeout(playing);art.classList.remove('play');
 const last=n===2&&chapter===1?$('.favorite'):n===3&&chapter===2?$('.fare[aria-pressed=true]'):el?.closest('.piece');
 const box=last?.getBoundingClientRect(),ghost=last?.cloneNode(true);
 if(!n){choice=null;ret=false}
 chapter=n;stage.dataset.chapter=n;$('#intro').hidden=!!n;$('#story').hidden=!n;panel.hidden=!n;
 $$('.chapters button').forEach(b=>{if(+b.dataset.go===n)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current')});
 $('#dayTab').disabled=choice===null&&n<3;
 if(n===0){details.innerHTML='';panel.innerHTML='';goFocus($('h1'));play();return}
 let content,screen;
 if(n===1){
 content='<h2>'+W('tr_start')+'</h2><p>'+W('tr_start_body')+'</p><button class="button" data-go="2">'+W('tr_plan')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#right"/></svg></button><small>'+W('tr_library')+'</small>';
 screen='<div class="step-place"><div class="why-sheet"><span aria-hidden="true" class="why-crop" style="aspect-ratio:680/564"><img alt="" src="/assets/why/lisbon-place-14-75.webp" draggable="false" width="680" height="564" style="width:100%;height:auto;left:0;top:0"></span></div><button class="favorite why-sheet" data-go="2" aria-label="'+W('tr_add')+'"><span aria-hidden="true" class="why-crop" style="aspect-ratio:640/272"><img alt="" src="/assets/why/lisbon-place-35-720.webp" draggable="false" width="640" height="272" style="width:100%;height:auto;left:0;top:0"></span></button></div>';
 } else if(n===2){
 content='<h2>'+W('tr_morning')+'</h2><p>'+W('tr_compare_body')+'</p><button id="continue" class="button" data-go="3">'+W('tr_itinerary')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#right"/></svg></button><small>'+W('tr_fare_note')+'</small>';
 screen='<div class="fares"><h3><img src="/assets/space/trips.webp" alt="">'+W('tr_flight_route')+'</h3>'+fares.map((f,i)=>'<button class="fare" data-fare="'+i+'"><span><bdi dir="ltr">'+f[0]+' → '+f[1]+'</bdi><small>'+f[2]+'</small></span><b dir="ltr">'+f[3]+'</b></button>').join('')+'<div class="savings" aria-live="polite"></div></div>';
 }else{
 if(choice===null)choice=0;
 const ticket=fares[choice];
 content='<h2>'+W('tr_passes')+'</h2><p>'+W('tr_passes_body',{time:ticket[0]})+'</p><div class="buttons"><button class="button" id="switchday">'+W('tr_switch')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#right"/></svg></button><a class="textlink" href="#compare-tools-title">'+W('tr_more')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#down"/></svg></a></div><small>'+W('tr_sample')+' · '+ticket[3]+' · '+ticket[2]+'</small>';
 screen='<div class="pass"><div><h3>'+W('tr_docs')+'</h3><b>'+W('tr_lisbon')+'</b></div><div class="dates"><button id="outbound">'+W('tr_outbound')+'</button><button id="returning">'+W('tr_returning')+'</button></div><div id="passbody" aria-live="polite"></div><small id="nextpass"></small></div>';
 }
 details.innerHTML=content;panel.innerHTML=screen;
 if(n===2){flight(choice);$$('.fare').forEach((b,k)=>b.onclick=()=>flight(k))}
 if(n===3){travelday(ret);$('#outbound').onclick=()=>travelday(false);$('#returning').onclick=()=>travelday(true);$('#switchday').onclick=()=>travelday(!ret)}
 animate(details,{opacity:0,transform:'translateX(-12px)'},{opacity:1,transform:'none'});
 if(box&&ghost&&box.width&&!reduced.matches){
 const dest=panel.firstElementChild.getBoundingClientRect();
 ghost.setAttribute('aria-hidden','true');ghost.inert=true;
 Object.assign(ghost.style,{position:'fixed',top:box.top+'px',left:box.left+'px',width:box.width+'px',height:box.height+'px',margin:0,zIndex:51,pointerEvents:'none',background:'white',borderRadius:'16px',overflow:'hidden'});
 document.querySelector('.why-page').append(ghost);
 animate(ghost,{transform:'none',opacity:1},{transform:'translate('+(dest.x+dest.width/2-box.x-box.width/2)+'px,'+(dest.y+dest.height/2-box.y-box.height/2)+'px) scale(.4) rotate(7deg)',opacity:0},555);
 setTimeout(()=>ghost.remove(),535);
 }
 goFocus(details.querySelector('h2'));
}
document.addEventListener('click',e=>{const b=e.target.closest('[data-go]');if(b){e.preventDefault();go(+b.dataset.go,b)}});
const filters=$$('#filters button'),rows=$$('tr[data-modes]');
const original=rows.map(r=>[1,2].map(n=>r.cells[n].childNodes[1].textContent));
const views={
 a:{summary:$('.headrow p').textContent},
 s:{summary:W('row_s_summary'),
 0:[W('row_s_link_before'),W('row_s_link_after')],
 1:[W('row_s_decision_before'),W('row_s_decision_after')],
 7:[W('row_s_lists_before'),W('row_s_lists_after')],
 8:[W('row_s_memories_before'),W('row_s_memories_after')]},
 p:{summary:W('row_p_summary'),
 1:[W('row_p_decision_before'),W('row_p_decision_after')],
 3:[W('row_p_gifts_before'),W('row_p_gifts_after')],
 6:[W('row_p_calendar_before'),W('row_p_calendar_after')],
 7:[W('row_p_lists_before'),W('row_p_lists_after')]},
 d:{summary:W('row_d_summary'),
 2:[W('row_d_trip_before'),W('row_d_trip_after')],
 4:[W('row_d_film_before'),W('row_d_film_after')],
 6:[W('row_d_calendar_before'),W('row_d_calendar_after')],
 9:[W('row_d_counter_before'),W('row_d_counter_after')],
 11:[W('row_d_privacy_before'),W('row_d_privacy_after')]}
};
let currentView='a';
$('.headrow p').setAttribute('aria-live','polite');
filters.forEach(b=>b.onclick=()=>{
 if(currentView===b.dataset.f)return;
 currentView=b.dataset.f;const view=views[currentView];
 $('.headrow p').textContent=view.summary;
 filters.forEach(k=>k.setAttribute('aria-pressed',String(b===k)));
 rows.forEach((r,i)=>{
   r.hidden=currentView!=='a'&&!r.dataset.modes.includes(currentView);
   const pair=view[i]||original[i];pair.forEach((t,j)=>r.cells[j+1].childNodes[1].textContent=t);
   const active=r.querySelector('[data-show]');
   if(active){active.setAttribute('aria-expanded','false');r.nextElementSibling.hidden=true}
   if(!r.hidden)animate(r,{opacity:.55,transform:'translateY(4px)'},{opacity:1,transform:'none'},230);
 });
 rows[2].querySelector('a').dataset.go=currentView==='s'?'2':'1';
});
const demos={
smart:'<h3>'+W('dr_smart')+'</h3><div class="pick"><button>'+W('dr_store')+'</button><button>'+W('dr_pin')+'</button><button>'+W('dr_flight')+'</button></div><div class="suggestions" aria-live="polite"></div><p>'+W('dr_sort')+'</p>',
decision:'<h3>'+W('dr_chair')+'</h3><p>'+W('dr_together')+'</p><div class="pick"><button>'+W('dr_oak')+'</button><button>'+W('dr_linen')+'</button></div><p class="verdict" aria-live="polite"></p><a href="'+root+'decide-together/">'+W('dr_shared')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#arr"/></svg></a>',
count:'<div class="why-timeline"><div><h3>'+W('dr_drawing')+'</h3><p class="count-summary" aria-live="polite">'+W('dr_first')+'</p><div><button class="button" id="join-dates" aria-pressed="false">'+W('dr_join')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#right"/></svg></button></div><a href="'+root+'features/#counters">'+W('dr_counters')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#arr"/></svg></a></div><div class="paired"><div class="why-sheet elapsed"><span aria-hidden="true" class="why-crop" style="aspect-ratio:638/372"><img alt="" src="/assets/why/counter-35-862.webp" draggable="false" width="638" height="372" style="width:100%;height:auto;left:0;top:0"></span></div><div class="why-sheet journey" hidden><span aria-hidden="true" class="why-crop" style="aspect-ratio:650/792"><img alt="" src="/assets/why/timeline-30-462.webp" draggable="false" width="650" height="792" style="width:100%;height:auto;left:0;top:0"></span></div></div></div>',
letter:'<h3>'+W('dr_job')+'</h3><p>'+W('dr_sunday')+'</p><button class="button" id="future">'+W('dr_skip')+' <svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><use href="#right"/></svg></button><div class="paper" hidden><img alt="" src="/assets/space/letter.webp">'+W('dr_letter')+'</div>',
language:'<h3>'+W('dr_language')+'</h3><div class="pick"><button lang="en" dir="ltr">'+W('dr_lang_en')+'</button><button lang="ar" dir="rtl">'+W('dr_lang_ar')+'</button></div><div id="sampleline"><img alt="" src="/assets/space/activities.webp"><div><b></b><p></p></div></div>'
};
$$('[data-show]').forEach(b=>b.onclick=()=>{
 const key=b.dataset.show,d=$('#drawer-'+key),body=$('#demo-'+key);d.hidden=!d.hidden;b.setAttribute('aria-expanded',String(!d.hidden));
 if(d.hidden)return;
 body.innerHTML=demos[key];
 if(currentView==='s'&&key==='decision'){
  body.querySelector('p').textContent=W('dr_solo');
  const a=body.querySelector('a');a.href=root+'on-my-own/';a.textContent=W('dr_alone');
 }
 animate(body,{transform:'translateY(-10px)',opacity:.1},{transform:'none',opacity:1});
 const choices=[...body.querySelectorAll('.pick button')];
 choices.forEach((opt,n)=>opt.onclick=()=>{
 choices.forEach(c=>c.setAttribute('aria-pressed',String(c===opt)));
 if(key==='smart'){
 const sugg=[[['occasions',W('dr_gift')],['compare',W('dr_option')],['tasks',W('dr_task')]],[['places',W('dr_bucket')],['globe',W('dr_visited')],['activities',W('dr_new')]],[['flight',W('dr_fare')],['trips',W('dr_trip')],['notes',W('dr_note')]]];
 const imgs={'occasions':'/assets/space/occasions.webp','compare':'/assets/space/compare.webp','tasks':'/assets/space/tasks.webp','places':'/assets/space/places.webp','globe':'/assets/space/globe.webp','activities':'/assets/space/activities.webp','flight':'/assets/space/flight.webp','trips':'/assets/space/trips.webp','notes':'/assets/space/notes.webp'};
 const outcomes=[
 [W('dr_gift_result'),W('dr_option_result'),W('dr_task_result')],
 [W('dr_bucket_result'),W('dr_visited_result'),W('dr_new_result')],
 [W('dr_fare_result'),W('dr_trip_result'),W('dr_note_result')]];
 const s=body.querySelector('.suggestions');
 s.innerHTML=sugg[n].map(([img,v])=>'<button><img alt="" src="'+imgs[img]+'">'+v+'</button>').join('');
 [...s.children].forEach((el,i)=>{animate(el,{opacity:0,transform:'translateY(20px) scale(.8)'},{opacity:1,transform:'none'},300+i*115);el.onclick=()=>{
  [...s.children].forEach(c=>c.setAttribute('aria-pressed',String(c===el)));
  const out=body.lastElementChild;out.setAttribute('aria-live','polite');
  out.textContent=outcomes[n][i];animate(out,{transform:'translateY(-8px)',opacity:0},{transform:'none',opacity:1},330);}});
 body.lastElementChild.textContent=W('dr_sort');
 }else if(key==='decision')body.querySelector('.verdict').textContent=currentView==='s'?(n?W('dr_alone_linen'):W('dr_alone_oak')):n?W('dr_both_linen'):W('dr_both_oak');
 else{const s=$('#sampleline');s.dir=n?'rtl':'ltr';s.lang=n?'ar':'en';s.querySelector('b').textContent=n?W('dr_hotel_ar'):W('dr_hotel_en');s.querySelector('p').textContent=n?W('dr_options_ar'):W('dr_options_en')}
 });
 if(['smart','language'].includes(key))choices[0].click();
 if(key==='count'){
 const link=$('#join-dates'), single=body.querySelector('.elapsed'), timeline=body.querySelector('.journey');
 link.onclick=()=>{
 const show=timeline.hidden;
 link.setAttribute('aria-pressed',String(show));link.textContent=show?W('dr_back'):W('dr_join_again');
 body.querySelector('.count-summary').textContent=show?W('dr_progress'):W('dr_first');
 timeline.hidden=!show;single.hidden=show;
 animate(show?timeline:single,{opacity:.15,transform:'translateY(-7%) scale(.75) rotate(-6deg)'},{opacity:1,transform:'none'},630)
 };
 }
 if(key==='letter')$('#future').onclick=()=>{const paper=body.querySelector('.paper');paper.hidden=!paper.hidden;$('#future').textContent=paper.hidden?W('dr_skip_again'):W('dr_seal');if(!paper.hidden)animate(paper,{transform:'scale(.86) rotate(4deg)',opacity:0},{transform:'none',opacity:1})};
 if(body.getBoundingClientRect().bottom>innerHeight-8)b.scrollIntoView({block:'start'});
});
})();

// Keep bookmarks to the previous examples useful.
const oldModes = {own:'s',together:'p',apart:'d'};
function restoreFilter(){
  const mode=oldModes[location.hash.slice(1)];
  if(mode) document.querySelector('#filters [data-f="'+mode+'"]')?.click();
}
restoreFilter();
window.addEventListener('hashchange',restoreFilter);
(() => {
  const section = document.getElementById("gifts");
  if (!section) return;
  const find = s => section.querySelector(s);
  const board = find(".gift-board"), lines = find(".gift-lines"), reserve = find(".gift-reserve");
  const motion = () => !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const choices = Array.from(section.querySelectorAll(".gift-choice"));
  const budget = 120, cake = 25, partyDay = 15;
  const chosen = new Set([0]);
  let saved = false, dragged = null;
  const receipt = choices.map((button, index) => {
    const name = button.querySelector("span").firstChild.textContent;
    const row = document.createElement("div"), remove = document.createElement("button"), price = document.createElement("b");
    row.className = "gift-row" + (button.hasAttribute("data-late") ? " gift-late" : "");
    remove.type = "button";
    remove.setAttribute("aria-label", W('gift_remove', {name}));
    remove.textContent = "×";
    price.textContent = button.querySelector("strong").textContent;
    row.append(remove, name, price);
    lines.append(row);
    button.addEventListener("click", () => toggle(index));
    remove.addEventListener("click", () => {
      toggle(index);
      const next = [...chosen].sort().find(i => i > index) ?? [...chosen].sort().pop();
      (next === undefined ? button : receipt[next].remove).focus({preventScroll:true});
    });
    button.addEventListener("dragstart", event => {
      if (saved || chosen.has(index)) { event.preventDefault(); return; }
      dragged = index;
      event.dataTransfer.effectAllowed = "copy";
      event.dataTransfer.setData("text/plain", name);
      board.classList.add("is-target");
    });
    button.addEventListener("dragend", endDrag);
    return {row,remove,price:Number(button.dataset.price),day:Number(button.dataset.day)};
  });
  const drop = document.createElement("div");
  drop.className = "gift-drop";
  drop.textContent = W('gift_drop');
  lines.append(drop);
  function endDrag() { dragged = null; board.classList.remove("is-target"); }
  board.addEventListener("dragover", event => {
    if (dragged !== null) { event.preventDefault(); event.dataTransfer.dropEffect = "copy"; }
  });
  board.addEventListener("drop", event => {
    if (dragged === null) return;
    event.preventDefault();
    const index = dragged;
    endDrag();
    if (!chosen.has(index)) toggle(index);
  });
  function toggle(index) {
    if (saved) return;
    const adding = !chosen.has(index);
    if (adding) chosen.add(index); else chosen.delete(index);
    render();
    if (!motion() || !board.animate) return;
    const row = receipt[index].row;
    if (adding) row.animate([{opacity:.2,transform:"translateY(-6px)"},{opacity:1,transform:"translateY(0)"}],{duration:300,easing:"ease-out"});
    const img = choices[index].querySelector("img"), start = img.getBoundingClientRect(), end = row.getBoundingClientRect();
    if (adding && (start.right < end.left || end.right < start.left) && end.top < innerHeight && end.bottom > 0) {
      const fly = img.cloneNode();
      fly.style.cssText = "position:fixed;pointer-events:none;z-index:9;width:"+start.width+"px;height:"+start.height+"px;left:"+start.left+"px;top:"+start.top+"px;object-fit:contain";
      section.append(fly);
      const x = end.left > start.left ? end.left - start.left : end.right - start.right;
      const y = end.top - start.top;
      fly.animate([{transform:"scale(1)"},{transform:"translate("+x*.5+"px,"+(y*.5-70)+"px) rotate(18deg) scale(1.2)",offset:.45},{transform:"translate("+x+"px,"+y+"px) scale(.25)",opacity:0}],{duration:450,easing:"ease-in-out"}).onfinish=()=>fly.remove();
    }
    find(".gift-total b").animate([{transform:"scale(1.11)"},{transform:"scale(1)"}],{duration:260,easing:"ease-out"});
  }
  function render() {
    let proposed = 0, last = 0;
    receipt.forEach(({row, remove, price, day},i) => {
      const active = chosen.has(i);
      choices[i].setAttribute("aria-pressed", String(active));
      choices[i].disabled = remove.disabled = saved;
      choices[i].draggable = !saved && !active;
      row.hidden = !active;
      if (active) { proposed += price; last = Math.max(last,day); }
    });
    drop.hidden = chosen.size > 2 || saved;
    const total = proposed + cake, remaining = budget - total;
    const over = remaining < 0, late = last > partyDay;
    const totalText = W('gift_total', {price: total});
    const balance = over ? W('gift_over', {price: -remaining}) : W('gift_left', {price: remaining});
    board.classList.toggle("is-over",over);
    board.classList.toggle("has-warning",over||late);
    board.classList.toggle("is-saved",saved);
    find(".gift-total span").textContent = totalText;
    find(".gift-total b").textContent = balance;
    find(".gift-meter i").style.width = Math.min(proposed,budget-cake)/budget*100+"%";
    let feedback;
    if (saved) {
      const amount = {price: proposed};
      if (late) feedback = W('gift_saved_late', amount);
      else if (over) feedback = W('gift_saved_over', amount);
      else if (last === partyDay) feedback = W('gift_saved_today', amount);
      else feedback = W('gift_saved_early', amount);
    } else if (!chosen.size) {
      feedback = W('gift_empty');
    } else if (late) {
      if (over) feedback = W('gift_print_over', {price: -remaining});
      else if (chosen.has(2)) feedback = W('gift_print_album');
      else feedback = W('gift_try_album');
    } else if (over) {
      feedback = W('gift_skip');
    } else if (last === partyDay) {
      feedback = remaining === 0 ? W('gift_exact') : W('gift_party_day');
    } else if (chosen.has(0) && chosen.has(1)) {
      feedback = W('gift_camera_film');
    } else {
      feedback = chosen.has(0) ? W('gift_camera_alone') : W('gift_film_alone');
    }
    find(".gift-feedback").textContent = feedback;
    const mobile = find(".gift-mobile");
    mobile.classList.toggle("is-warning",over||late);
    const timing = saved ? W('gift_saved') : late ? W('gift_late') : !chosen.size ? W('gift_pick')
      : last === partyDay ? W('gift_on_day') : W('gift_early');
    mobile.textContent = balance + " · " + timing;
    reserve.disabled = !chosen.size;
    reserve.textContent = saved ? W('gift_undo') : over || late ? W('gift_anyway')
      : !chosen.size ? W('gift_pick') : W('gift_reserve', {price: proposed});
    find(".gift-status").textContent = [totalText, balance, feedback].join(". ");
  }
  reserve.addEventListener("click", () => {
    saved = !saved;
    render();
    if (saved && motion() && board.animate) {
      find(".gift-seal").animate([{opacity:0,transform:"scale(2) rotate(-25deg)"},{opacity:1,transform:"scale(.94) rotate(-15deg)",offset:.72},{transform:"scale(1) rotate(-15deg)"}],{duration:330,easing:"ease-out"});
      if (board.classList.contains("has-warning")) return;
      const colors = ["#155bf5","#fd9e23","#02af89","#df1259"];
      for(let i=0;i<18;i++) {
        const chip = document.createElement("i");
        chip.style.cssText = "pointer-events:none;position:absolute;width:7px;height:13px;bottom:16%;left:50%;background:"+colors[i%4];
        board.append(chip);
        const x=(i%2?-1:1)*(55+Math.random()*board.offsetWidth*.54);
        chip.animate([{transform:"translate(0,0)"},{transform:"translate("+x*.75+"px,-"+(90+Math.random()*200)+"px) rotate(175deg)",offset:.43},{transform:"translate("+x+"px,45px) rotate(480deg)",opacity:0}],{duration:680+350*Math.random(),easing:"ease-out"}).onfinish=()=>chip.remove();
      }
    }
  });
  render();
})();

(() => {
  const section = document.getElementById('movies');
  const q = selector => section.querySelector(selector);
  const result = q('.mc-result'), next = q('.mc-cycle');
  const buttons = [...section.querySelectorAll('.mc-film')];
  const films = buttons.map(button => button.dataset.film);
  const genres = [W('mc_romance'), W('mc_sci_fi'), W('mc_comedy'), W('mc_mystery')];
  const partnerChoices = [W('mc_partner_yes'), W('mc_partner_maybe'), W('mc_partner_no')];
  const preferences = [0, 1, 0, 2], mine = new Set();
  let offset = 0, round = 0, revealed = false;

  function render() {
    const mutual = [];
    buttons.forEach((button, i) => {
      const selected = mine.has(i), vote = preferences[(round + i) % preferences.length];
      const both = selected && vote === 0;
      if (both) mutual.push(i);
      button.setAttribute('aria-pressed', String(selected));
      const badge = button.querySelector('.mc-partner');
      badge.classList.toggle('mc-both', both);
      badge.textContent = both ? W('mc_match') : revealed ? partnerChoices[vote] : genres[i];
    });
    // The app favors mutual picks, then cycles daily through the remaining eligible pool.
    const pool = (mutual.length ? mutual : films.map((_, i) => i))
      .sort((a, b) => films[a].localeCompare(films[b], 'en'));
    const choice = pool[(Math.floor(Date.now() / 86400000) + offset) % pool.length];
    result.querySelector('b').textContent = films[choice];
    result.querySelector('span').textContent = mutual.length === 1 ? W('mc_one') :
      mutual.length ? W('mc_many') : mine.size ? W('mc_none') : W('mc_default');
    next.hidden = pool.length < 2;
    result.classList.remove('mc-print');
    void result.offsetWidth;
    result.classList.add('mc-print');
  }

  buttons.forEach((button, i) => button.addEventListener('click', () => {
    if (mine.has(i)) mine.delete(i);
    else mine.add(i);
    revealed = true;
    offset = 0;
    render();
  }));
  next.addEventListener('click', () => { offset++; render(); });
  q('.mc-reset').addEventListener('click', () => {
    round = (round + 1) % preferences.length;
    offset = 0;
    mine.clear();
    revealed = false;
    render();
  });
  render();
})();

(() => {
 const box = document.getElementById('distance');
 const get = s => box.querySelector(s);
 let seed=247;
 function rand() {seed=(seed*48271)%2147483647;return seed/2147483647}
 get('.dz-stars').innerHTML=Array.from({length:87},()=>'<i style="left:'+rand()*100+'%;top:'+rand()*100+'%;animation-delay:-'+rand()*6+'s"></i>').join('');
 const clocks = Array.from(box.querySelectorAll('figure'));
 clocks.forEach((el,i)=>{
  const ticks= Array.from({length:60},(_,t)=>'<path d="M0 -87 v'+(t%5?'3':'8')+'" transform="rotate('+(t*6)+')" stroke-width="'+(t%5?'1.35':'3')+'" stroke-linecap="round" opacity="'+(t%5?'.35':'.88')+'"/>').join('');
  el.insertAdjacentHTML('afterbegin', '<svg viewBox="-108 -108 216 216" aria-hidden="true">'+
    '<defs><linearGradient id="dz-sky'+i+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--skyA)"/><stop offset="1" stop-color="var(--skyB)"/></linearGradient><clipPath id="dz-clip'+i+'"><circle r="95"/></clipPath></defs>'+
    '<circle r="107" fill="none" stroke="var(--edge)" opacity=".32"/><circle r="98" fill="url(#dz-sky'+i+')" stroke="var(--edge)" stroke-width="4"/>'+
    '<g clip-path="url(#dz-clip'+i+')">'+
    '<g class="dz-sun"><circle cx="26" cy="-42" r="30" fill="#fff" opacity=".22"/><circle cx="26" cy="-42" r="20" fill="#fffbec"/><path d="M-99 -27h65q0-10-11-10q-8-21-24-6q-14-3-18 9h-12M41 -6h58v-9h-8q-5-11-15-9q-10-10-18 2q-15 0-17 16" fill="#fff" opacity=".68"/></g>'+
    '<g class="dz-moon"><path transform="translate(-25 6)" d="M-5 -67a21 21 0 1 0 24 25Q-10 -37-5 -67" fill="#fff4ce"/><path d="M34 -44l2 -6 2 6 6 2 -6 2 -2 6 -2 -6 -6 -2ZM-43 -25l1.8 -6 2 6 6 2 -6 2 -2 6 -2 -6 -6 -2Z" fill="#ffde9a"/><g fill="white"><circle cx="-50" cy="-41" r="1.8"/><circle cx="59" cy="-14" r="2"/><circle cx="24" cy="-66" r="1.8"/><circle cx="-63" cy="-10" r="2.3"/></g></g>'+
    '<path d="M-98 23Q-48 3 2 27T98 16V98H-98" fill="var(--hillsA)"/><path d="M-96 22Q-26 76 27 39T98 33V98H-96" fill="var(--hillsB)"/>'+
    '</g><g stroke="var(--hand)">'+ticks+'</g>'+
    '<g fill="none" stroke="var(--hand)" stroke-linecap="round"><path class="dz-hour" stroke-width="9" d="M0 8V-40"/><path class="dz-minute" stroke-width="5.5" d="M0 10V-64"/></g>'+
    '<circle r="8" fill="var(--hand)"/><circle r="4.6" fill="var(--edge)"/></svg>');
 });
 const time=get('#dz-time'),urgent=get('#dz-urgent');
 const locale = document.documentElement.lang || 'en';
 const localeCode = locale.split('-')[0];
 const clock = new Intl.DateTimeFormat(({en:'en-US',ar:'ar-EG',fr:'fr-FR',es:'es-ES',de:'de-DE'})[localeCode] || locale, {
   hour: ['en','ar','es'].includes(localeCode) ? 'numeric' : '2-digit',
   minute: '2-digit', timeZone: 'UTC',
   hourCycle: ['en','ar'].includes(localeCode) ? 'h12' : 'h23'
 });
 const digits = new Intl.NumberFormat(localeCode === 'ar' ? 'ar-EG' : locale);
 const label = h => clock.format(new Date(h * 3600000));
 function setClock(i,h) {
  const c=clocks[i],day=h>=7&&h<18;
  c.querySelector('strong').textContent=label(h);
  c.querySelector('.dz-hour').setAttribute('transform','rotate('+h*30+')');
  c.querySelector('.dz-minute').setAttribute('transform','rotate('+h*360+')');
  c.querySelector('.dz-moon').style.display=day?'none':'';
  c.querySelector('.dz-sun').style.display=day?'':'none';
  c.style.cssText=day?'--skyA:#ffaa47;--skyB:#ffe4aa;--hillsA:#ff9545;--hillsB:#e87137;--edge:#ffc771;--hand:#172442':'--skyA:#112e74;--skyB:#236ef5;--hillsA:#1347b6;--hillsB:#122a78;--edge:#5896ff;--hand:white';
 }
 function draw(){
  // The example is a January day. LA is eight hours behind London.
  const uk=+time.value/2,la=(uk+16)%24,asleep=la>=23||la<7,held=asleep&&!urgent.checked;
  setClock(0,uk);setClock(1,la);
  time.style.setProperty('--progress',uk/24*100+'%');
  const values = {uk:label(uk), la:label(la)};
  time.setAttribute('aria-valuetext', uk < 8 || uk === 24 ? W('dz_previous', values) : W('dz_clock', values));
  clocks[1].querySelector('figcaption').textContent = uk < 8 ? W('dz_la_before') : uk === 24 ? W('dz_la_after') : W('dz_them');
  get('.dz-slider label span').textContent = uk === 24 ? W('dz_london_after') : W('dz_london');
  get('.dz-report strong').textContent = held ? W('dz_held', {time:label(7)}) : W('dz_alert', {time:label(la)});
  const wait = (31 - la) % 24;
  const hours = Math.floor(wait);
  const delay = [hours ? W('dz_hours', {n:digits.format(hours)}) : '', wait % 1 ? W('dz_half') : ''].filter(Boolean).join(' ');
  get('.dz-report p span').textContent = held ? W('dz_later', {delay}) : asleep ? W('dz_urgent_note') : W('dz_awake');
 }
 time.addEventListener('input',draw);
 urgent.addEventListener('change',draw);
 draw();
})();

(() => {
  const album = document.getElementById('album');
  if (!album) return;
  const find = selector => album.querySelector(selector);
  const art = find('#scrap'), preview = find('.finished'), create = find('#createPage');
  const caption = find('#caption'), printed = find('#book-text');
  const only = find('#just'), both = find('#both');

  function render() {
    printed.textContent = caption.value;
    printed.classList.toggle('long', caption.value.length > 58);
  }

  function setAudience(shared) {
    only.setAttribute('aria-pressed', String(!shared));
    both.setAttribute('aria-pressed', String(shared));
    find('#explain').textContent = shared ? W('al_shared') : W('al_private');
    find('.bookwho').textContent = shared ? W('al_both') : W('al_only');
  }

  only.addEventListener('click', () => setAudience(false));
  both.addEventListener('click', () => setAudience(true));
  caption.addEventListener('input', render);
  setAudience(false);

  create.addEventListener('click', () => {
    const open = preview.hidden;
    preview.hidden = !open;
    render();
    art.dataset.made = open ? 'yes' : 'no';
    create.setAttribute('aria-expanded', String(open));
    create.querySelector('span').textContent = open ? W('al_back') : W('al_create');
    const icon = create.querySelector('svg');
    if (icon) icon.toggleAttribute('hidden', open);
    if (window.innerWidth < 860 && open) art.scrollIntoView({block: 'center'});
  });

  if (window.IntersectionObserver) {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        art.classList.add('appear');
        observer.disconnect();
      }
    }, {threshold: .32});
    observer.observe(art);
  }
})();

})();
