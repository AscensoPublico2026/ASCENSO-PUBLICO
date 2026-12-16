const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({...devices['iPhone 13']});
const p=await ctx.newPage(); await p.goto('file://'+path.resolve(process.argv[2])); await p.waitForTimeout(300);
const r=await p.evaluate(()=>{
  document.querySelectorAll('.section').forEach(s=>s.classList.add('visible'));
  const base=document.documentElement.scrollWidth;
  const out={base};
  for(const sel of ['nav','header','.mmap','table','.tabla-wrap','.section']){
    const els=[...document.querySelectorAll(sel)]; const prev=els.map(e=>e.style.display);
    els.forEach(e=>e.style.display='none');
    out[sel]=document.documentElement.scrollWidth;
    els.forEach((e,i)=>e.style.display=prev[i]);
  }
  return out;});
console.log(JSON.stringify(r)); await b.close();})();
