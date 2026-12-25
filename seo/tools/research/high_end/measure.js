// Measures how a homepage is designed: type, words, photographs, empty space, buttons, weight.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [sitesPath, outPath, shotDir, conc='4', modes='desktop,phone'] = process.argv.slice(2);
const sites = JSON.parse(fs.readFileSync(sitesPath,'utf8'));
fs.mkdirSync(shotDir,{recursive:true});
const done = new Set(fs.existsSync(outPath) ? fs.readFileSync(outPath,'utf8').trim().split('\n').filter(Boolean).map(l=>{const j=JSON.parse(l);return j.slug+'|'+j.mode}) : []);
const HIDE = fs.readFileSync(path.join(__dirname,'..','homepage_shots.js'),'utf8').match(/const HIDE = `([\s\S]*?)`;/)[1];
const UA_D='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36';
const UA_M='Mozilla/5.0 (iPhone; CPU iPhone OS 18_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1';

const first = () => {                       // what the first screen shows, by looking through a grid of points
  const W=innerWidth,H=innerHeight, seen=(el)=>el&&el.checkVisibility({opacityProperty:true,visibilityProperty:true});
  const isPhoto=e=>{ if(/^(IMG|VIDEO|CANVAS|IFRAME)$/.test(e.tagName)||e.tagName==='image'){const r=e.getBoundingClientRect();return r.width>=100&&r.height>=100;}
    const b=getComputedStyle(e).backgroundImage; if(b.includes('url(')){const r=e.getBoundingClientRect();return r.width>=100&&r.height>=100;} return false;};
  let ph=0,n=0; for(let i=0;i<40;i++)for(let k=0;k<26;k++){n++;const st=document.elementsFromPoint((i+.5)*W/40,(k+.5)*H/26);
    for(const e of st){ if(isPhoto(e)){ph++;break;} const c=getComputedStyle(e).backgroundColor.match(/[\d.]+/g)||[]; if(c.length===3||(c.length===4&&+c[3]>.9))break; } }
  const words=[]; const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); let t;
  while(t=w.nextNode()){ const s=t.nodeValue.trim(); if(!s||!seen(t.parentElement)||/^(SCRIPT|STYLE|NOSCRIPT)$/.test(t.parentElement.tagName))continue;
    const r=document.createRange(); r.selectNodeContents(t); const b=r.getBoundingClientRect(); if(b.width<2||b.height<2||b.top>=H-4||b.bottom<=4||b.left>=W-4||b.right<=4)continue;
    const x=Math.min(W-2,Math.max(1,(Math.max(0,b.left)+Math.min(W,b.right))/2)),y=Math.min(H-2,Math.max(1,(Math.max(0,b.top)+Math.min(H,b.bottom))/2));
    const top=document.elementFromPoint(x,y); if(top&&!(top===t.parentElement||top.contains(t.parentElement)||t.parentElement.contains(top)||t.parentElement.closest('a,button,label')?.contains(top)||top.contains(t)))continue;
    words.push(s); }
  let filled=0,cta=0,menu=new Set(); for(const e of document.querySelectorAll('a,button,input[type=submit],[role=button]')){ if(!seen(e))continue; const r=e.getBoundingClientRect(); if(r.top>=H||r.bottom<=0||r.width<2||r.left>=W||r.right<=0)continue;
    const s=(e.innerText||e.value||'').replace(/\s+/g,' ').trim(); if(!s)continue; const c=getComputedStyle(e), a=(c.backgroundColor.match(/[\d.]+/g)||[]); const op=a.length===3||(a.length===4&&+a[3]>.5);
    if(r.height>=26&&r.height<=110&&r.width>=60&&r.width<=460&&s.length<45){ if(op&&(a.slice(0,3).join()!=='255,255,255'))filled++; if(op||parseFloat(c.borderTopWidth)>0)cta++; }
    if(r.top<170&&s.length<30)menu.add(s.toLowerCase()); }
  const video=[...document.querySelectorAll('video')].some(v=>{const r=v.getBoundingClientRect();return seen(v)&&r.width>300&&r.top<H&&r.bottom>0&&(v.autoplay||!v.paused)});
  const car=[...document.querySelectorAll('.slick-slider,.swiper,.swiper-container,.flexslider,.owl-carousel,.rev_slider,rs-module,.carousel,[aria-roledescription=carousel],.splide,.flickity-enabled,.nivoSlider,.metaslider,.sqs-gallery-design-slideshow,.elementor-slides,.gallery-slideshow,slideshow-component,.slideshow')].some(e=>{const r=e.getBoundingClientRect();return seen(e)&&r.width>W*.5&&r.height>200&&r.top<H&&r.bottom>0});
  return {photoShare:ph/n, firstWords:words.join(' ').split(/\s+/).filter(x=>/[\p{L}\p{N}]/u.test(x)).length, firstText:words.join(' | ').slice(0,900), filled, cta, menuItems:menu.size, video, carousel:car};
};
const overlay = () => {                      // a pop-up over the middle of the screen
  const W=innerWidth,H=innerHeight; for(const [x,y] of [[W/2,H/2],[W/2,H*.35],[W/2,H*.65]]){ let e=document.elementFromPoint(x,y);
    for(;e&&e!==document.body&&e!==document.documentElement;e=e.parentElement||(e.getRootNode().host)){ const c=getComputedStyle(e); if(c.position==='fixed'||e.tagName==='DIALOG'){const r=e.getBoundingClientRect(); const a=Math.max(0,Math.min(W,r.right)-Math.max(0,r.left))*Math.max(0,Math.min(H,r.bottom)-Math.max(0,r.top))/(W*H); if(a>.2)return {area:a,tag:e.tagName,id:e.id,cls:(''+e.className).slice(0,80),text:(e.innerText||'').replace(/\s+/g,' ').slice(0,400),z:c.zIndex}; }}} return null; };
const whole = () => {
  const seen=(el)=>el&&el.checkVisibility({opacityProperty:false,visibilityProperty:true}); const fam={},size={},weight={},color={}; let chars=0,upper=0,center=0,words=0,max={px:0};
  const norm=f=>f.split(',')[0].replace(/["']/g,'').trim(); const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); let t; const lines=[]; const txt=[];
  while(t=w.nextNode()){ const s=t.nodeValue.replace(/\s+/g,' ').trim(); const p=t.parentElement; if(!s||!p||/^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA|OPTION)$/.test(p.tagName)||!seen(p))continue; if(/^[\ue000-\uf8ff\s]+$/.test(s))continue;
    const r=document.createRange(); r.selectNodeContents(t); const b=r.getBoundingClientRect(); if(b.width<2||b.height<2||b.right<=0||b.left>=innerWidth)continue;
    const c=getComputedStyle(p),n=s.length,f=norm(c.fontFamily),px=Math.round(parseFloat(c.fontSize)); if(/icon|awesome|eicons|glyph/i.test(f))continue;
    fam[f]=(fam[f]||0)+n; size[px]=(size[px]||0)+n; weight[c.fontWeight]=(weight[c.fontWeight]||0)+n; color[c.color]=(color[c.color]||0)+n; chars+=n; if(c.textTransform==='uppercase'||(n>3&&s===s.toUpperCase()&&/[A-Z]/.test(s)))upper+=n; if(c.textAlign==='center')center+=n; words+=s.split(' ').filter(x=>/[\p{L}\p{N}]/u.test(x)).length; txt.push(s);
    if(n>=3&&px>max.px)max={px,weight:c.fontWeight,family:f,text:s.slice(0,60)};
    if(n>120){const lh=parseFloat(c.lineHeight)||px*1.3; const L=Math.round(b.height/lh); if(L>=2)lines.push(n/L);} }
  lines.sort((a,b)=>a-b); const text=document.body.innerText;
  return {fam,size,weight,color,chars,words,upperShare:upper/Math.max(1,chars),centerShare:center/Math.max(1,chars),max,lineChars:lines.length?lines[lines.length>>1]:null,height:document.documentElement.scrollHeight,
    imgs:[...document.images].filter(i=>i.getBoundingClientRect().width>=100&&i.getBoundingClientRect().height>=100).length, title:document.title, desc:(document.querySelector('meta[name=description i]')||{}).content||null, h1:[...document.querySelectorAll('h1')].map(e=>e.innerText.trim()).filter(Boolean).slice(0,3),
    tel:document.querySelectorAll('a[href^="tel:" i]').length, text, visible:txt.join('\n'), generator:(document.querySelector('meta[name=generator i]')||{}).content||null,
    links:[...document.querySelectorAll('a[href]')].map(a=>(a.innerText||a.getAttribute('aria-label')||'').replace(/\s+/g,' ').trim().slice(0,50)+' -> '+a.href).filter((x,i,a)=>a.indexOf(x)===i).slice(0,250),
    ld:[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent.slice(0,3000)).slice(0,6),
    plat:(h=>['cdn.shopify.com','/wp-content/','squarespace','wixstatic','webflow','woocommerce','weebly','godaddy|img1.wsimg','bigcommerce','cargo.site','readymag','showit','format.com','bentobox|getbento'].filter(k=>new RegExp(k).test(h)))(document.documentElement.innerHTML)};
};
async function one(browser,s,mode){ const D=mode==='desktop';
  const ctx=await browser.newContext({viewport:D?{width:1440,height:900}:{width:390,height:844},deviceScaleFactor:D?1:2,isMobile:!D,hasTouch:!D,userAgent:D?UA_D:UA_M,locale:'en-US',timezoneId:'America/Chicago'});
  const page=await ctx.newPage(); page.on('dialog',d=>d.dismiss().catch(()=>{})); const rec={slug:s.slug,url:s.url,group:s.group,mode,at:new Date().toISOString()};
  let bytes=0,reqs=0; try{ const cdp=await ctx.newCDPSession(page); await cdp.send('Network.enable'); cdp.on('Network.loadingFinished',e=>{bytes+=e.encodedDataLength;reqs++}); }catch{}
  try{ const r=await page.goto(s.url,{waitUntil:'domcontentloaded',timeout:40000}); rec.status=r?r.status():null;
    await page.waitForLoadState('load',{timeout:20000}).catch(()=>{rec.loadTimeout=true}); await page.waitForTimeout(7000); rec.finalUrl=page.url(); rec.bytes=bytes; rec.reqs=reqs;
    rec.overlay=await page.evaluate(overlay).catch(()=>null); if(s.popshot&&rec.overlay)await page.screenshot({path:path.join(shotDir,`${s.slug}-${mode}-pop.jpg`),type:'jpeg',quality:60});
    await page.addStyleTag({content:HIDE}).catch(()=>{}); if(rec.overlay){await page.keyboard.press('Escape').catch(()=>{});} await page.waitForTimeout(500);
    await page.addStyleTag({content:'*{pointer-events:auto !important}'}).catch(()=>{}); Object.assign(rec,await page.evaluate(first)); await page.screenshot({path:path.join(shotDir,`${s.slug}-${mode}.jpg`),type:'jpeg',quality:80});
    await page.evaluate(async()=>{for(let y=0;y<Math.min(document.documentElement.scrollHeight,20000);y+=innerHeight*.8){scrollTo(0,y);await new Promise(r=>setTimeout(r,160))}scrollTo(0,0)}).catch(()=>{}); await page.waitForTimeout(900);
    Object.assign(rec,await page.evaluate(whole)); rec.bytesAll=bytes;
    if(D&&!s.noFull){ await page.screenshot({path:path.join(shotDir,`${s.slug}-full.jpg`),type:'jpeg',quality:60,clip:{x:0,y:0,width:1440,height:Math.min(rec.height,9000)},fullPage:true}).catch(e=>{rec.fullErr=(''+e).slice(0,100)}); }
  }catch(e){rec.error=(''+e).slice(0,160)} await ctx.close().catch(()=>{}); return rec; }
(async()=>{ const q=[]; for(const s of sites){const ms=modes.split(',').filter(m=>!done.has(s.slug+'|'+m)); if(ms.length)q.push([s,ms]);} console.log('todo',q.length);
  let browser=await chromium.launch({args:['--disable-dev-shm-usage']}); let n=0;
  await Promise.all(Array.from({length:+conc},async()=>{ while(q.length){ const [s,ms]=q.shift(); for(const m of ms){ let r; for(let k=0;k<3;k++){ r=await Promise.race([one(browser,s,m),new Promise(z=>setTimeout(()=>z({slug:s.slug,url:s.url,group:s.group,mode:m,error:'hard timeout'}),110000))]); if(r.status===429||(r.error&&/ERR_(CONN|TUNNEL|EMPTY|SOCK)/.test(r.error)&&k<1)){await new Promise(z=>setTimeout(z,15000+15000*k));continue;} break; }
    fs.appendFileSync(outPath,JSON.stringify(r)+'\n'); } n++; if(n%10===0)console.log(n,'sites done'); } })); await browser.close().catch(()=>{}); console.log('end'); process.exit(0); })();
