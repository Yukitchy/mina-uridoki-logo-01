// node tools/shot.js → /tmp/ud-sp.png（390幅）・/tmp/ud-pc.png（1440幅）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');const path=require('path');
(async()=>{const b=await chromium.launch({channel:'chrome'});
for(const [w,d] of [[390,'sp'],[1440,'pc']]){const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:1});
 await p.goto(process.argv[2]||'file://'+path.resolve('index.html'),{waitUntil:'networkidle'});
 await p.screenshot({path:`/tmp/ud-${d}.png`,fullPage:true});console.log(d,await p.evaluate(()=>document.documentElement.scrollWidth));await p.close()}
await b.close()})();
