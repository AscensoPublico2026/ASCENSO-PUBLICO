const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({...devices['iPhone 13']});
const p=await ctx.newPage(); await p.goto('file://'+path.resolve(process.argv[2])); await p.waitForTimeout(300);
const r=await p.evaluate(()=>{
  document.querySelectorAll('.section').forEach(s=>s.classList.add('visible'));
  const vw=document.documentElement.clientWidth;
  const enScroll=e=>{for(let a=e.parentElement;a;a=a.parentElement){const o=getComputedStyle(a).overflowX;if(o==='auto'||o==='scroll'||o==='hidden')return true;}return false;};
  const malos=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>vw+2&&!enScroll(e);});
  return {vw,scrollW:document.documentElement.scrollWidth,n:malos.length,
    lista:malos.slice(0,8).map(e=>({tag:e.tagName,cls:(e.className||'').toString().slice(0,40),
      right:Math.round(e.getBoundingClientRect().right),w:Math.round(e.getBoundingClientRect().width),
      txt:(e.textContent||'').trim().slice(0,50)}))};
});
console.log(path.basename(process.argv[2]), JSON.stringify(r)); await b.close();})();
