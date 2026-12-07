// node tools/web/fetch_as.mjs name=/c/id ... : 既存のChatGPT会話から生成画像だけ回収（gen_asがStop誤検知でタイムアウトした時用）
import fs from 'fs'; import {execFileSync} from 'child_process';
const D = process.env.HOME + '/mina-uridoki-logo-01';
const ev = x => execFileSync('osascript', [D + '/tools/web/cgpt.applescript', `(()=>{try{return String(${x})}catch(e){return 'ERR '+e}})()`], {maxBuffer: 1 << 28}).toString().trim();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const a of process.argv.slice(2)) {
  const [n, c] = a.split('=');
  ev(`location.href='https://chatgpt.com${c}'`); await sleep(9000);
  ev(`(window.__b=null,(async()=>{const im=[...document.querySelectorAll('img[alt^="Generated image"]')].pop();const u=new Uint8Array(await (await fetch(im.src)).arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));window.__b=btoa(s)})(),1)`);
  let len = 0; for (let t = 0; t < 30 && !len; t++) { await sleep(1000); len = +ev(`window.__b?window.__b.length:0`); }
  if (!len) { console.log(n, 'NOIMG'); continue; }
  let b64 = ''; for (let i = 0; i < len; i += 400000) b64 += ev(`window.__b.slice(${i},${i + 400000})`);
  fs.writeFileSync(`${D}/gen/${n}.png`, Buffer.from(b64, 'base64')); console.log(n, 'saved', len);
}
