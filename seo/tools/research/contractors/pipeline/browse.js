/* Opens a random sample of the contractors' homepages in a phone browser and reads what a visitor would see: the title, headings, phone links, year. */
const {chromium}=require('playwright'); const fs=require('fs');
const L=JSON.parse(fs.readFileSync(process.argv[2])); const out=fs.createWriteStream(process.argv[3]);
(async()=>{
 const b=await chromium.launch({proxy:process.env.HTTPS_PROXY?{server:process.env.HTTPS_PROXY}:undefined}); let i=0;
 async function w(){ while(i<L.length){ const d=L[i++]; const c=await b.newContext({ignoreHTTPSErrors:true,viewport:{width:390,height:844},userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1',isMobile:true,hasTouch:true}); const p=await c.newPage();
  let o={d}; try{ const r=await p.goto(d.startsWith('http')?d:'https://'+d+'/',{timeout:35000,waitUntil:'domcontentloaded'}); await p.waitForTimeout(5000); o.st=r?r.status():0;
   Object.assign(o,await p.evaluate(()=>{ const t=document.body?document.body.innerText:''; const cy=[...t.matchAll(/(?:©|\(c\)|copyright)[^0-9]{0,40}((?:19|20)\d\d)(?:\s*[-–—]\s*((?:19|20)\d\d))?/gi)].map(m=>+(m[2]||m[1]));
     return {title:document.title,h1:[...document.querySelectorAll('h1')].map(e=>e.innerText.trim().replace(/\s+/g,' ').slice(0,160)).slice(0,4),tel:document.querySelectorAll('a[href^="tel:" i]').length,phone:(t.match(/(?:\+?1[\s.\-]?)?\(?[2-9]\d{2}\)?[\s.\-]{1,3}\d{3}[\s.\-]{1,2}\d{4}/g)||[]).length,cy:cy.length?Math.max(...cy):null,robots:(document.querySelector('meta[name=robots i]')||{}).content||'',vp:!!document.querySelector('meta[name=viewport i]'),words:t.split(/\s+/).length,w:document.documentElement.scrollWidth}; })); }catch(e){o.err=String(e).slice(0,80);} out.write(JSON.stringify(o)+'\n'); await c.close().catch(()=>{}); } }
 await Promise.all(Array.from({length:7},w)); await b.close(); out.end(); })();
