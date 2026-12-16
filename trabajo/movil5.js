const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({...devices['iPhone 13']});
const p=await ctx.newPage(); await p.goto('file://'+path.resolve(process.argv[2])); await p.waitForTimeout(300);
const r=await p.evaluate(()=>{
  document.querySelectorAll('.section').forEach(s=>s.classList.add('visible'));
  const W=()=>document.documentElement.scrollWidth;
  const base=W(); const culpables=[];
  const todos=[...document.querySelectorAll('.section *')];
  for(const e of todos){
    if(e.children.length) continue;          // solo hojas, para señalar el origen
    const prev=e.style.display; e.style.display='none';
    if(W()<base) culpables.push({tag:e.tagName,cls:(e.className||'').toString().slice(0,40),
      txt:(e.textContent||'').trim().slice(0,70), w:Math.round(e.getBoundingClientRect().width)});
    e.style.display=prev;
    if(culpables.length>5) break;
  }
  return {base,vw:document.documentElement.clientWidth,culpables};
});
console.log(JSON.stringify(r,null,1)); await b.close();})();
