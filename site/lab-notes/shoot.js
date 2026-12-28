// usage: node shoot.js <route> <outprefix> [js-after-load]
const {chromium}=require('playwright');
const [,, route, out, act] = process.argv;
(async()=>{const b=await chromium.launch();const errs=[];
for (const [w,h,tag] of [[1440,900,'desk'],[390,844,'phone']]) {
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});p.on('pageerror',e=>errs.push(e.message));
 await p.goto('http://localhost:4321'+route,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:`${out}-${tag}-first.png`});
 const words=await p.evaluate(()=>{const vh=innerHeight;let n=0;const tw=document.createTreeWalker(document.querySelector('main')||document.body,NodeFilter.SHOW_TEXT);let t;while(t=tw.nextNode()){const el=t.parentElement;if(!el||el.closest('.sr-only,script,style,header.mast'))continue;{const d=el.closest('details:not([open])');if(d&&!el.closest('summary'))continue;}if(el.closest('[hidden]'))continue;const rg=document.createRange();rg.selectNodeContents(t);for(const r of rg.getClientRects()){if(r.top<vh&&r.bottom>0&&r.width>0){n+=t.textContent.trim().split(/\s+/).filter(Boolean).length;break;}}}return n;});
 console.log(tag,'first-screen words',words);
 if (act) { await p.evaluate(act); await p.waitForTimeout(400); await p.screenshot({path:`${out}-${tag}-act.png`, fullPage:false}); }
 await p.screenshot({path:`${out}-${tag}-full.png`,fullPage:true});
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);console.log(tag,'overflow',ov);
 await p.close();}
console.log('errors',JSON.stringify(errs));await b.close();})();
