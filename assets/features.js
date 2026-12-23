// Feature examples are ephemeral. Keep all sample input in this page's memory.
(() => {
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>Array.from(r.querySelectorAll(s))
const svg=n=>`<svg aria-hidden="true"><use href="#i-${n}"/></svg>`;
const img=(n,c='')=>`<img alt="" class="${c}" draggable="false" src="/assets/space/${n}.webp">`;
const escapeText=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;'}[c]));
const write=(s)=>{$('#status').textContent=s}
const tabs=['today','plan','connect','library']
const lang=document.documentElement.lang
const root=lang==='en'?'/':'/'+lang+'/'
const rtl=document.documentElement.dir==='rtl'
const {ui:T,tools:features,aliases}=JSON.parse($('#explorer-data').textContent)
const names=Object.fromEntries(tabs.map((key,i)=>[key,T.tabs[i]]))
const {headings,modes:people,moods}=T
const clock=new Intl.DateTimeFormat(lang,{hour:'numeric',minute:'2-digit'})
const dollars=new Intl.NumberFormat(lang,{style:'currency',currency:'USD',currencyDisplay:'narrowSymbol',maximumFractionDigits:0})
const money=n=>`<bdi>${dollars.format(n)}</bdi>`
const fmt=(text,params)=>text.replace(/{(\w+)}/g,(_,key)=>params[key])
let tab='today',mode=0,filter='all',pool=[],current=null,shareStep=0
const state=[0,1].map(i=>({
 checked:[false,false,false],newTask:null,form:false,gifts:[true,false,false],
 mood:null,recorded:false,gesture:0,sent:false,photo:0
}))
const peek=$('.peek')
const content=$('#results')
function animate(el,type='turn'){
 el.classList.remove(type)
 void el.offsetWidth
 el.classList.add(type)
}
function focusNext(s,root=peek){
 const el=$(s,root)
 if(el)el.focus({preventScroll:true})
}
function swapCard(html,style=''){
 peek.innerHTML=`<div class="panel ${style}">${html}</div>`
}
const rowhead=(title,subtitle,icon)=>`<div class="rowhead"><div><h3>${title}</h3><span class="label">${subtitle}</span></div>${img(icon)}</div>`
const check=(value)=>`<span class="check" aria-hidden="true">${value?svg('check'):''}</span>`
const mini=(action,label,ic,extra='')=>`<button class="mini ${extra}" data-do="${action}">${ic?svg(ic):''}${label}</button>`
const circ=(action,ic,label)=>`<button type="button" class="circle" data-do="${action}" aria-label="${label}">${svg(ic)}</button>`
const pastels=['peach','mint','blush']
function today(s){
 if(s.form){
  const v=s.newTask
  swapCard(`<div class="rowhead"><h3>${T.taskTags[1]}</h3>${circ('cancel','close',T.cancel)}</div>
  <form class="entry" autocomplete="off"><label>${T.remind}<input maxlength="34" required dir="auto" placeholder="${T.flowers}" autocomplete="off" value="${escapeText(v?v[0]:'')}"></label>
  <label>${T.when}<input required type="time" value="${v?v[1]:'17:00'}"></label>
  <button type="submit" class="mini primary">${svg('check')} ${T.save}</button>
  <p class="note">${T.noAlert}</p></form>`)
  return
 }
 const rows=mode?[[T.duoTasks[0],'16:00','occasions',2],[T.duoTasks[1],'18:30','checkin',3]]:
 [[T.soloTasks[0],'16:00','memories',0],[T.soloTasks[1],'18:30','reminders',1]]
 if(s.newTask)rows.push([...s.newTask,'event',2])
 const count=rows.filter((_,i)=>!s.checked[i]).length
 const title=mode?T.clocks:count===0?T.caughtUp:`${T.remaining} · ${count}`
 const items=rows.map((r,i)=>[...r,i]).sort((a,b)=>a[1].localeCompare(b[1])).map(([label,time,k,tag,i])=>{
  const [h,m]=time.split(':').map(Number)
  const hour=clock.format(new Date(2026,0,1,h,m))
  return `<button class="task ${pastels[i]} ${s.checked[i]?'done':''}" data-do="tick" data-i="${i}" aria-pressed="${s.checked[i]}">${img(k)}<span><strong dir="auto">${escapeText(label)}</strong><span class="label"><bdi>${hour}</bdi> · ${T.taskTags[tag]}</span></span>${check(s.checked[i])}</button>`
 }).join('')
 swapCard(rowhead(T.today,title,mode?'apart':'morning')+items+mini('add',s.newTask?T.edit:T.add,s.newTask?'':'plus'))
}

function plan(s){
 const picks=mode?T.duoGifts:T.soloGifts
 const costs=mode?[35,60,45]:[35,55,28]
 const icons=mode?['scrapbook','jazz','dinner']:['memories','jazz','book']
 const sum=costs.reduce((n,price,i)=>n+(s.gifts[i]?price:0),0)
 const budget=mode?120:80,diff=budget-sum
 const amount=fmt(T.spent,{sum:money(sum),budget:money(budget)})
 const left=fmt(diff<0?T.over:T.left,{amount:money(Math.abs(diff))})
 const choices=picks.map((a,i)=>`<button class="task ${s.gifts[i]?'mint':''}" data-do="gift" data-i="${i}" aria-pressed="${s.gifts[i]}">${img(icons[i])}<span><strong>${a}</strong><span class="label">${money(costs[i])}</span></span>${check(s.gifts[i])}</button>`).join('')
 swapCard(rowhead(...(mode?T.duoBudget:T.soloBudget),'occasions')+`<div class="cap"><span>${amount}</span><strong style="color:${diff<0?'#bd1641':'#08705b'}" role="status">${left}</strong></div><div class="bar"><i style="width:${Math.min(100,100*sum/budget)}%;${diff<0?'background:#c31851':''}"></i></div>`+choices+`<p class="note">${T.tapGift}</p>`)
}

const faces=['very-low','low','okay','good','great']
function connect(s){
 if(!mode){
  if(s.recorded){
   swapCard(rowhead(T.entry,T.journal,'feelings')+`<div class="gesture">${img(faces[s.mood])}<p>${moods[s.mood]}</p></div><p class="note">${T.local}</p>`+mini('again',T.chooseAgain,'replay'))
   return
  }
  const choices=faces.map((k,i)=>`<button data-do="mood" data-i="${i}" aria-pressed="${s.mood===i}">${img(k)}${moods[i]}</button>`).join('')
  swapCard(rowhead(T.feel,T.journal,'feelings')+`<div class="picker">${choices}</div><p class="note">${s.mood===null?T.choose:T.prompts[s.mood]}</p><button class="mini primary" data-do="log" ${s.mood===null?'disabled':''}>${T.log}</button>`)
 }else{
  const icon=['hug','heart','love'][s.gesture]
  const options=s.sent?`<p class="note">${T.noMessage}</p>`+mini('again',T.again,'replay'):`<div class="sample">${circ('shuffle','replay',T.shuffle)}${mini('send',T.preview,'arr','primary')}</div>`
  swapCard(rowhead(s.sent?T.withLove:T.littleLove,s.sent?T.gesture:T.message,'letters')+`<div class="gesture ${s.sent?'pop':''}">${img(icon)}<p>${T.notes[s.gesture]}</p></div>`+options)
 }
}

function library(s){
 const photo=(mode?['coast','coffee','winter']:['coffee','flower','winter'])[s.photo]
 const [title,text]=(mode?T.duoMemories:T.soloMemories)[s.photo]
 swapCard(rowhead(T.memory,`${T.taskTags[mode?3:2]} · <bdi>${s.photo+1} / 3</bdi>`,'memories')+`<img src="/assets/why/${photo}.webp" class="shot" alt="${title}"><div class="row"><strong>${title}</strong>${circ('prev','back',T.prevMemory)}${circ('next','next',T.nextMemory)}</div><p>${text}</p>`,'library')
}
function renderExample(){({today,plan,connect,library})[tab](state[mode])}
function display(animated=true){
 const [h,p]=headings[tab][mode]
 $('#stage').dataset.tab=tab
 $('#stage').setAttribute('aria-labelledby',tab)
 $('#benefit').innerHTML=h
 $('#blurb').textContent=p
 $('#go').innerHTML=`${T.explore[tabs.indexOf(tab)]} ${svg('down')}`
 $('#orbit').src='/assets/orbit/'+(tab==='today'?'wave':tab)+'.webp'
 $$('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.mode===mode)))
 $$('.switcher a').forEach(b=>{
  let active=b.dataset.tab===tab
  b.tabIndex=active?0:-1;b.setAttribute('aria-selected',String(active))
 })
 renderExample()
 if(animated){
  for(const el of [$('.intro'),peek,$('.mascot')])animate(el)
  write(`${names[tab]}. ${people[mode]}. ${$('#benefit').innerText}`)
 }
}
function selectTab(t,scroll=false){
 if(!tabs.includes(t))return
 if(t!==tab){tab=t;display()}
 if(location.hash!=='#'+t)history.replaceState(null,'','#'+t)
 if(scroll||$('.switcher').getBoundingClientRect().top<$('.top').offsetHeight) $('.switcher').scrollIntoView()
}
$$('.switcher a').forEach((b,i)=>{
 b.onclick=e=>{e.preventDefault();selectTab(b.dataset.tab)}
 b.onkeydown=e=>{
  const j={ArrowRight:(i+(rtl?3:1))%4,ArrowLeft:(i+(rtl?1:3))%4,Home:0,End:3,' ':i}[e.key]
  if(j===undefined)return
  e.preventDefault();selectTab(tabs[j]);$('#'+tab).focus({preventScroll:true})
 }
})
$$('[data-mode]').forEach(b=>b.onclick=()=>{if(mode!==+b.dataset.mode){mode=+b.dataset.mode;display()}})
peek.addEventListener('click',e=>{
 const b=e.target.closest('[data-do]')
 if(!b)return
 const s=state[mode],op=b.dataset.do,i=+b.dataset.i,keyboard=e.detail===0
 let next=op
 if(op==='tick'){s.checked[i]=!s.checked[i];write(s.checked[i]?T.done:T.reopened)}
 if(op==='add'){s.form=true}
 if(op==='cancel'){s.form=false;next='add'}
 if(op==='gift')s.gifts[i]=!s.gifts[i]
 if(op==='mood'){s.mood=i;write(moods[i])}
 if(op==='log'&&s.mood!==null){s.recorded=true;next='again';write(T.local)}
 if(op==='send'){s.sent=true;next='again';write(T.noMessage)}
 if(op==='shuffle')s.gesture=(s.gesture+1)%T.notes.length
 if(op==='again'){s.sent=false;s.recorded=false;s.mood=null;s.gesture=(s.gesture+1)%T.notes.length;next=mode?'shuffle':'mood'}
 if(op==='next'||op==='prev'){s.photo=(s.photo+(op==='next'?1:2))%3}
 const bar=$('.bar i',peek)?.style.width
 renderExample()
 if(op==='tick')animate($('[data-i="'+i+'"] .check',peek),'pop')
 if(op==='gift'){
  const el=$('.bar i',peek),w=el.style.width
  el.style.width=bar;void el.offsetWidth;el.style.width=w;write($('.cap',peek).innerText)
 }
 if(op==='next'||op==='prev'){animate($('.shot',peek));write($('.row strong',peek).textContent)}
 if(op==='shuffle')animate($('.gesture',peek),'pop')
 if(op==='add')focusNext('input[required]')
 else if(keyboard)focusNext(`[data-do="${next}"]${Number.isInteger(i)?`[data-i="${i}"]`:''}`)
})
peek.addEventListener('submit',e=>{
 e.preventDefault()
 const f=e.target,t=f.elements[0].value.trim()
 if(!t){f.elements[0].value='';f.elements[0].reportValidity();return}
 const s=state[mode];s.newTask=[t,f.elements[1].value];s.form=false;s.checked[2]=false
 renderExample();animate($('[data-i="2"]',peek),'pop');write(T.saved);focusNext('[data-do=add]')
})


// Match accents, Arabic vowel marks, and common variants of alef.
const norm=v=>v.toLocaleLowerCase(lang).normalize('NFD').replace(/[\p{M}ـ]/gu,'').replace(/[^\p{L}\p{N}]+/gu,' ').trim()
const q=$('#query')
const modal=$('#detail')
const nodes=new Map($$('[data-tool]').map(el=>[el.dataset.tool,el]))
for(const f of features){
 const words=[f.title,f.summary,f.keywords,names[f.tab],f.details,f.example,f.path]
 f.search=words.map(norm)
 const a=nodes.get(f.id)
 a.setAttribute('aria-haspopup','dialog')
}
const empty=document.createElement('div')
empty.className='empty'
function list(){
 const terms=norm(q.value).split(' ').filter(Boolean)
 const words=terms.map(w=>w.length>3&&w.endsWith('s')&&['en','es','fr'].includes(lang)?w.slice(0,-1):w)
 const score=f=>words.reduce((total,w)=>{
  const rank=f.search.findIndex(x=>x.includes(w))
  return rank<0?-Infinity:total+[12,6,3,3,1,1,1][rank]
 },0)
 const matches=features.filter(f=>Number.isFinite(score(f)))
 if(words.length)matches.sort((a,b)=>score(b)-score(a))
 pool=matches.filter(f=>filter==='all'||filter===f.tab)
 $('#filters').innerHTML=['all',...tabs].map(k=>{
  const count=k==='all'?matches.length:matches.filter(f=>f.tab===k).length
  return `<button aria-pressed="${filter===k}" data-filter="${k}">${k==='all'?T.all:names[k]}<small>${count}</small></button>`
 }).join('')
 $('#count').textContent=`${T.found} · ${pool.length}`
 $('#lookup button').hidden=!q.value
 // Keep bookmark targets in the document even with an active filter.
 empty.remove()
 for(const a of nodes.values())a.hidden=true
 for(const f of pool){
  const a=nodes.get(f.id)
  a.hidden=false
  content.appendChild(a)
 }
 if(!pool.length){
  empty.innerHTML=`${img('search')}<h3>${T.empty}</h3><p>${matches.length?T.tryTab:T.trySearch}</p><button id="clear">${T.showAll}</button>`
  content.appendChild(empty)
 }
}
function showDirectory(k){
 filter=k
 q.value=''
 list()
 const target=$('#directory')
 history.replaceState(null,'','#directory')
 target.scrollIntoView()
 target.setAttribute('tabindex','-1')
 target.focus({preventScroll:true})
}
$('#go').onclick=e=>{e.preventDefault();showDirectory(tab)}
$('#lookup').onsubmit=e=>{e.preventDefault();if(pool.length)focusNext('.tool:not([hidden])',content)}
$('#lookup').onreset=e=>{e.preventDefault();q.value='';q.focus();filter='all';list()}
q.oninput=()=>{filter='all';list()}
$('#filters').onclick=e=>{
 const b=e.target.closest('button')
 if(b){filter=b.dataset.filter;list();if(e.detail===0)focusNext(`[data-filter="${filter}"]`,$('#filters'))}
}

function openTool(id,focus='close'){
 current=pool.findIndex(f=>f.id===id)
 if(current<0)return
 const {tab:g,icon:k,title:t,details:body,example,path,link}=pool[current]
 const trail=id==='quick-add'?T.any:names[g]
 const url=nodes.get(id).getAttribute('href')
 const suffix=path===trail?'':svg('next')+path
 $('.sheet').innerHTML=`${circ('close','close',T.close)}<span class="art ${g}">${img(k)}</span>
 <div class="path">${trail}${suffix}</div><h2 id="name" aria-live="polite">${t}</h2><p>${body}</p>
 <aside><h3>${T.example}</h3><p>${example}</p></aside>
 <a class="more" href="${url}">${T.links[link]} ${svg('arr')}</a>
 ${pool.length>1?`<div class="bottom">${circ('prev','back',T.prev)}<span class="line" dir="ltr">${current+1} / ${pool.length}</span>${circ('next','next',T.next)}</div>`:''}`
 if(!modal.open)modal.showModal()
 focusNext(`[data-do=${focus}]`,modal);modal.scrollTop=0
 animate($('.sheet .art',modal),'pop')
}
content.onclick=e=>{
 const b=e.target.closest('[data-tool]')
 if(b&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&!e.altKey&&modal.showModal){
  e.preventDefault()
  openTool(b.dataset.tool)
 }
 if(e.target.closest('#clear')){filter='all';q.value='';list();q.focus()}
}
function moveFeature(dir){
 if(pool.length<2)return
 const next=(current+(dir==='next'?1:pool.length-1))%pool.length
 openTool(pool[next].id,dir)
}
modal.onclick=e=>{
 const action=e.target.closest('[data-do]')?.dataset.do
 if(action==='close'||e.target===modal)modal.close()
 if(['next','prev'].includes(action))moveFeature(action)
}
modal.onkeydown=e=>{
 if(['ArrowLeft','ArrowRight'].includes(e.key)){
  e.preventDefault();moveFeature((e.key==='ArrowRight')!==rtl?'next':'prev')
 }
}

// Smart Share walkthrough. No device share targets or account data are used.
function share(){
 const icon=shareStep===2?'trips':'places'
 const op=['plus','arr','replay'][shareStep]
 $('.place').innerHTML=`<div class="row turn">${img(icon)}<div><strong>${T.alfama}</strong><span class="label">${T.sub[shareStep]}</span></div>${shareStep?svg('check'):''}</div>`
 $('#shareControls').innerHTML=`<button class="pill">${T.action[shareStep]} ${svg(op)}</button>${shareStep===1?circ('reset','replay',T.reset):''}`
}
$('#shareControls').onclick=e=>{
 const b=e.target.closest('button')
 if(!b)return
 shareStep=b.dataset.do==='reset'?0:(shareStep+1)%3
 share()
 if(e.detail===0)focusNext('button',$('#shareControls'))
}
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&peek.contains(e.target)&&!modal.open&&state[mode].form&&tab==='today'){
  state[mode].form=false;renderExample();focusNext('[data-do=add]')
 }
})
function route(){
 const hash=location.hash.slice(1)
 const id=Object.hasOwn(aliases,hash)?aliases[hash]:hash
 if(modal.open&&!nodes.has(id))modal.close()
 if(tabs.includes(id))selectTab(id,true)
 else if(nodes.has(id)){
  filter='all';q.value='';list()
  const a=nodes.get(id)
  a.scrollIntoView({block:'center'})
  a.focus({preventScroll:true})
  if(modal.showModal)openTool(id)
 }else if(id==='me'||id==='smart-details'){
  document.getElementById(id).open=true
 }
}
// Same-fragment navigation from the mega menu also works after dismissing a detail.
document.querySelector('header').addEventListener('click',e=>{
 const link=e.target.closest('a')
 if(link&&link.pathname===location.pathname&&link.hash&&link.hash===location.hash)route()
})
window.addEventListener('hashchange',route)
display(false)
list()
share()
route()
})()
