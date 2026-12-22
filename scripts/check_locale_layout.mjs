import { chromium } from 'playwright';
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--no-sandbox']});
const failures=[];
const homes=['','ar/','es/','fr/','de/'];
const paths=[...homes,'de/features.html','es/tutorials.html'];
const widths=[375,810,1120,1536];
for(const route of paths){
 for(const width of widths){
  const page=await browser.newPage({viewport:{width,height:900},deviceScaleFactor:1});
  const errs=[];
  page.on('pageerror',e=>errs.push(e.message));
  try{
   await page.goto('http://127.0.0.1:8765/'+route,{waitUntil:'domcontentloaded',timeout:25000});
   await page.waitForTimeout(200);
   const stats=await page.evaluate(()=>{
    const rect=(selector)=>document.querySelector(selector)?.getBoundingClientRect();
    const header=rect('.top');
    const join=rect('.top .nav-join');
    const bodyWidth=document.documentElement.scrollWidth;
    const viewport=document.documentElement.clientWidth;
    return {header:header?.height??0,join:join?.width??0,joinVisible:join?.width>0,
     documentWidth:bodyWidth,viewport,
     screenshots:document.querySelectorAll('.device img').length,
     topText:document.body.textContent.trim().slice(0,20)};
   });
   if(stats.header>105)failures.push(route+' '+width+': header height '+stats.header);
   if(stats.documentWidth>stats.viewport+5)failures.push(route+' '+width+': horizontal document overflow '+(stats.documentWidth-stats.viewport));
   if(stats.joinVisible&&stats.join>210)failures.push(route+' '+width+': oversized nav join '+stats.join);
   if(stats.topText==='HTML')failures.push(route+' '+width+': raw HTML text visible');
   if(homes.includes(route)&&(width===375||width===1536)){
      if(width===375)await page.locator('.burger').click();
      const featureTrigger=page.locator('.top .menu .drop').first().locator('button').first();
      await featureTrigger.click();
      const featurePanel=page.locator('#mega-features');
      if(!await featurePanel.isVisible())failures.push(route+' '+width+': Features menu not visible');
      const details=await page.evaluate(()=>{
        const panel=document.querySelector('#mega-features'),trigger=document.querySelector('.top .menu .drop button');
        const label=panel?.querySelector('.mega-link b');
        const intro=panel?.querySelector('.mega-intro-title');
        const size=node=>node?parseFloat(getComputedStyle(node).fontSize):0;
        const rect=panel?.getBoundingClientRect();
        return {parentSize:size(trigger),childSize:size(label),introSize:size(intro),
          iconCount:panel?.querySelectorAll('.mega-link img.qa-art').length??-1,
          tabCount:panel?.querySelectorAll('.mega-section[data-tab] .mega-section-label img.qa-art').length??-1,
          linkCount:panel?.querySelectorAll('.mega-link').length??0,
          firstTab:panel?.querySelector('[data-tab]')?.getBoundingClientRect().top??-999,
          panelX:rect?.x??-999,panelRight:rect?.right??9999};
      });
      if(details.childSize>details.parentSize+0.5)failures.push(route+' '+width+': mega link font larger than parent navigation');
      if(details.introSize>details.parentSize+0.5)failures.push(route+' '+width+': mega introduction font larger than parent navigation');
      if(details.iconCount!==details.linkCount||details.tabCount!==4)failures.push(route+' '+width+': missing QA artwork or tab');
      if(width===375 && (details.firstTab<55||details.firstTab>400))failures.push(route+' '+width+': first tab clipped or below fold');
      if(details.linkCount!==23)failures.push(route+' '+width+': lost feature destinations');
      if(width===1536&&(details.panelX< -1||details.panelRight>1537))
        failures.push(route+' '+width+': panel exceeds horizontal viewport');
      await page.locator('.top .menu .drop').nth(1).locator('button').first().click();
      if(await featurePanel.isVisible())failures.push(route+' '+width+': Features menu did not close when Couples opened');
      if(!await page.locator('#mega-couples').isVisible())failures.push(route+' '+width+': Couples menu not visible');
      await page.keyboard.press('Escape');
      if(await page.locator('#mega-couples').isVisible())failures.push(route+' '+width+': Escape did not close menu');
      console.log('MEGA',route,width,JSON.stringify(details));
   }
   if(homes.includes(route)){
      // Follow real links, never opening a store. Check the final position after
      // smooth scrolling and font reflow, including on the Arabic homepage.
      const trigger=width===1536?'.top .actions [data-track="nav_get_app"]':'[data-track="hero_get_app"]';
      await page.locator(trigger).click({timeout:5000});
      await page.waitForURL(url=>url.pathname==='/'+route&&url.hash==='#get-the-app',{timeout:5000});
      await page.waitForFunction(()=>[...document.querySelectorAll('#get-the-app .store-badge img')]
        .every(img=>img.naturalWidth>0),null,{timeout:5000});
      await page.waitForTimeout(1300);
      const store=await page.evaluate(()=>{
        const heading=document.querySelector('#get-app-title').getBoundingClientRect();
        const header=document.querySelector('.top').getBoundingClientRect();
        const badges=document.querySelectorAll('#get-the-app .store-badge img');
        return {titleVisible:heading.top>=header.bottom-1&&heading.bottom<=innerHeight,
          badgesVisible:badges.length===2&&[...badges].every(img=>{
            const box=img.getBoundingClientRect(),card=img.closest('.store-arrival-card').getBoundingClientRect();
            return box.top>=header.bottom&&box.bottom<=innerHeight&&box.width>0&&box.height>0&&
              box.left>=card.left-1&&box.right<=card.right+1;
          })};
      });
      if(!store.titleVisible||!store.badgesVisible)failures.push(route+' '+width+': store jump misses heading or badges '+JSON.stringify(store));
   }
   if(errs.length)failures.push(route+' '+width+': JS errors '+errs.join('; ').slice(0,200));
   console.log('CHECK',route,width,JSON.stringify(stats));
  }catch(e){failures.push(route+' '+width+': '+e.message.slice(0,250));}
  finally{await page.close();}
 }
}
// The Arabic FAQ links directly to the store section. Simulate the height
// change caused by a late font swap, even when CI has no external fonts.
const faq=await browser.newPage({viewport:{width:1280,height:680}});
try{
  await faq.addInitScript(()=>{
    window.addEventListener('load',()=>{
      const intro=document.querySelector('.home-what');
      if(intro)intro.style.marginBottom='-56px';
    },{once:true});
  });
  await faq.goto('http://127.0.0.1:8765/ar/faq/',{waitUntil:'domcontentloaded'});
  await faq.locator('.menu > a[href$="#get-the-app"]').first().click({timeout:5000});
  await faq.waitForURL('**/ar/#get-the-app',{waitUntil:'load',timeout:10000});
  await faq.evaluate(()=>document.fonts.ready);
  await faq.waitForTimeout(1400);
  const gap=await faq.evaluate(()=>document.querySelector('#get-the-app .eyebrow').getBoundingClientRect().top-
    document.querySelector('.top').getBoundingClientRect().bottom);
  if(gap<0||gap>42)failures.push('Arabic FAQ jump missed the store heading by '+gap+'px');
}catch(e){failures.push('Arabic FAQ jump: '+e.message.slice(0,250));}
finally{await faq.close();}
await browser.close();
if(failures.length){console.error('VISUAL/INTERACTION QA FAILED\n'+failures.join('\n'));process.exit(1);}
console.log('PASS: translated navigation, page widths, store jumps and JS on '+paths.length*widths.length+' locale/viewport combinations.');
