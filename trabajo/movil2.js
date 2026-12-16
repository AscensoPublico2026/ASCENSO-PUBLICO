const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({...devices['iPhone 13']});
const p=await ctx.newPage(); await p.goto('file://'+path.resolve(process.argv[2])); await p.waitForTimeout(300);
const r=await p.evaluate(()=>{
  document.querySelectorAll('.section').forEach(s=>s.classList.add('visible'));
  const vw=document.documentElement.clientWidth;
  const malos=[...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&b.right>vw+2;});
  // el culpable es el ancestro más externo que desborda
  const top=malos.filter(e=>!malos.includes(e.parentElement));
  return {vw,scrollW:document.documentElement.scrollWidth,
    top:top.slice(0,6).map(e=>({tag:e.tagName,cls:(e.className||'').toString().slice(0,50),
      right:Math.round(e.getBoundingClientRect().right),w:Math.round(e.getBoundingClientRect().width),
      ov:getComputedStyle(e).overflowX, txt:(e.textContent||'').trim().slice(0,45)}))};
});
console.log(JSON.stringify(r,null,1)); await b.close();})();
