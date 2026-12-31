const {chromium}=require('playwright');const fs=require('fs');
const [inp,out]=process.argv.slice(2);const S=JSON.parse(fs.readFileSync(inp));
const UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36';
const grab=()=>({url:location.href,title:document.title,text:(document.body?document.body.innerText:'').slice(0,9000),words:(document.body?document.body.innerText:'').split(/\s+/).filter(Boolean).length,
 imgs:[...document.images].filter(i=>{const r=i.getBoundingClientRect();return r.width>=150&&r.height>=100}).length,
 html:document.documentElement.innerHTML.length,plat:['squarespace','/wp-content/','wixstatic','cdn.shopify','website-files.com','showit','cargo.site','readymag','format.com'].filter(k=>document.documentElement.innerHTML.includes(k)),
 links:[...document.querySelectorAll('a[href]')].map(a=>[(a.innerText||a.getAttribute('aria-label')||(a.querySelector('img')||{}).alt||'').replace(/\s+/g,' ').trim().slice(0,70),a.href]).filter((x,i,a)=>a.findIndex(y=>y[1]===x[1]&&y[0]===x[0])===i).slice(0,500),
 fields:[...document.querySelectorAll('input,textarea,select')].filter(e=>!/hidden|submit|button|search|image/.test(e.type)&&!/captcha|honeypot/i.test(e.name+e.id)&&e.checkVisibility()).map(e=>{const l=e.labels&&e.labels[0]?e.labels[0].innerText:'';return [e.type||e.tagName,(l||e.placeholder||e.getAttribute('aria-label')||e.name||'').replace(/\s+/g,' ').slice(0,60)]}).slice(0,60),
 frames:[...document.querySelectorAll('iframe')].map(f=>f.src).filter(Boolean).slice(0,8), emails:[...new Set((document.documentElement.innerHTML.match(/[\w.+-]+@[\w-]+\.[a-z.]{2,}/gi)||[]))].slice(0,8),mailto:document.querySelectorAll('a[href^="mailto:"]').length});
const PORT=/^(projects?|portfolio|work|works|our work|interiors?|selected work|selected projects|residential|gallery|view (our )?(portfolio|projects|work)|all projects|index|houses|design|see (our )?(work|projects|portfolio))$/i, CONT=/contact|inquir|enquir|get in touch|work with us|let.?s (talk|chat|work)|start (a|your) project|book|consult/i;
(async()=>{const b=await chromium.launch({proxy:process.env.HTTPS_PROXY?{server:process.env.HTTPS_PROXY}:undefined});let i=0;const f=fs.createWriteStream(out,{flags:'a'});
const done=new Set(fs.existsSync(out)?fs.readFileSync(out,'utf8').split('\n').filter(Boolean).map(l=>JSON.parse(l).d):[]);
async function w(){while(i<S.length){const s=S[i++];if(done.has(s.d))continue;const o={...s};const c=await b.newContext({viewport:{width:1440,height:900},userAgent:UA,locale:'en-US',ignoreHTTPSErrors:true});const p=await c.newPage();p.on('dialog',d=>d.dismiss().catch(()=>{}));
 const go=async (u,q)=>{try{const r=await p.goto(u,{waitUntil:'domcontentloaded',timeout:35000});await p.waitForLoadState('load',{timeout:12000}).catch(()=>{});await p.waitForTimeout(q?1500:3000);for(let k=0;k<(q?3:12);k++){await p.mouse.wheel(0,2500).catch(()=>{});await p.waitForTimeout(150)}const g=await p.evaluate(grab);g.status=r?r.status():0;return g}catch(e){return {err:String(e).slice(0,120),u}}};
 try{o.home=await go(s.url);if(!o.home.err){const host=new URL(o.home.url).host.replace(/^www\./,'');const own=o.home.links.filter(l=>{try{return new URL(l[1]).host.replace(/^www\./,'')===host}catch{return false}});
  const pl=own.find(l=>/^(projects?|portfolio|our (work|projects|portfolio)|works?|selected (work|projects))$/i.test(l[0]))||own.find(l=>PORT.test(l[0]))||own.find(l=>/\/(projects?|portfolio|work|gallery)\/?$/i.test(l[1]));
  if(pl)o.port=await go(pl[1]);
  const src=(o.port&&!o.port.err)?o.port:o.home;const cl=u=>u.replace(/[#?].*/,'').replace(/\/$/,'');const nav=new Set(o.home.links.map(l=>cl(l[1])));
  const same=L=>[...new Set(L.map(l=>cl(l[1])))].filter(u=>{try{return new URL(u).host.replace(/^www\./,'')===host&&!/\.(pdf|jpe?g|png)$/i.test(u)}catch{return false}});
  const all=same([...o.home.links,...((o.port&&o.port.links)||[])]);const PR=/\/(projects?|projets|portfolio|works?|interiors?|gallery|residential|design|houses?|spaces)\/[^/]+/i, INFO=/contact|inquir|enquir|about|info|studio|service|process|faq|press|approach|firm|work-with|start|connect/i;
  let kids=all.filter(u=>PR.test(u)&&!/category|project_cat|type:|tag|about|contact|press/i.test(u));o.how='pattern';if(kids.length<2&&o.port&&!o.port.err){kids=same(o.port.links).filter(u=>!nav.has(u)&&!INFO.test(u)&&!/privacy|terms|cart|shop|account/i.test(u));o.how='from portfolio page'}
  o.kids=kids.slice(0,400);const picks=[0,Math.floor(kids.length/2),kids.length-1].filter((x,i,a)=>x>=0&&a.indexOf(x)===i).map(i=>kids[i]);
  o.proj=[];for(const u of picks)o.proj.push(await go(u,1));
  const info=same(o.home.links).filter(u=>{const p=new URL(u).pathname;return INFO.test(p)&&!PR.test(u)}).sort((x,y)=>(/contact|inquir|enquir|work-with|start|connect/i.test(y)?1:0)-(/contact|inquir|enquir|work-with|start|connect/i.test(x)?1:0));
  const byText=o.home.links.filter(l=>/contact|inquir|enquir|get in touch|start|about|process|services|faq/i.test(l[0])).map(l=>cl(l[1]));
  const L=[...new Set([...info.slice(0,5),...same(byText.map(u=>['',u]))])].slice(0,7);
  o.info=[];for(const u of L)o.info.push(await go(u,1));}
 }catch(e){o.fail=String(e).slice(0,200)}
 f.write(JSON.stringify(o)+'\n');await c.close().catch(()=>{});}}
await Promise.all([w(),w(),w(),w(),w(),w()]);await b.close();})();
