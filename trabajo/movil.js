const {chromium,devices}=require('playwright');const path=require('path');
(async()=>{
  const b=await chromium.launch();
  const ctx=await b.newContext({...devices['iPhone 13']});
  let malos=0;
  for(const f of process.argv.slice(2)){
    const p=await ctx.newPage(); const errs=[];
    p.on('pageerror',e=>errs.push(e.message));
    await p.goto('file://'+path.resolve(f)); await p.waitForTimeout(250);
    const r=await p.evaluate(()=>{
      document.querySelectorAll('.section').forEach(s=>s.classList.add('visible'));
      const vw=document.documentElement.clientWidth;
      const desborde=[...document.querySelectorAll('body *')].filter(e=>{
        const b=e.getBoundingClientRect();
        return b.width>0 && b.right>vw+2;
      }).map(e=>`${e.tagName.toLowerCase()}.${(e.className||'').toString().split(' ')[0]}:${Math.round(e.getBoundingClientRect().right)}`);
      return {vw, scrollW:document.documentElement.scrollWidth, n:desborde.length, ej:[...new Set(desborde)].slice(0,6)};
    });
    const scrollH = r.scrollW > r.vw+2;
    const ok = !errs.length && !scrollH;
    if(!ok) malos++;
    console.log((ok?'OK   ':'FALLA')+' '+path.basename(f)+` vw=${r.vw} scrollW=${r.scrollW} desbordan=${r.n}`+(r.n?' → '+JSON.stringify(r.ej):'')+(errs.length?' errores='+JSON.stringify(errs.slice(0,1)):''));
    await p.close();
  }
  await b.close(); process.exit(malos?1:0);
})();
