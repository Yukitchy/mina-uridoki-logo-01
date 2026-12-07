// node tools/web/gen_as.mjs u1 w1 ... : ふだんのChromeのChatGPTで1案ずつ描き gen/<n>.png に保存（カイドキ版と同じ手順・EXTRA=追加指示）
// 9400の専用Chromeがログアウトの時の代替。要: Chrome「Apple EventsからのJavaScriptを許可」ON・chatgpt.comタブが1枚開いている
import fs from 'fs'; import {execFileSync} from 'child_process';
const D = process.env.HOME + '/mina-uridoki-logo-01';
const C = Object.fromEntries(fs.readFileSync(D + '/tools/concepts.tsv', 'utf8').trim().split('\n').map(l => l.split('\t')).map(([k, , d]) => [k, d]));
const brief = n => `Logo for a Japanese web app named ウリドキ (uridoki = 'the right time to sell'). It tracks resale prices on eBay and Mercari and tells you when to sell. It is the sister app of カイドキ (the right time to buy, red logo); the two logos are shown side by side, so keep the same flat geometric style. Theme color is GREEN #0E7C66 (dominant), accents yellow #f2cb4d and ink #16181d, used on a white page. Create ${n[0] === 'u' ? 'a SQUARE 1024x1024 icon with NO letters at all, recognizable at 32px' : 'a WIDE 1536x1024 wordmark (text only, no icon); the Japanese katakana must have exactly correct standard shapes and stroke counts'}. Flat vector logo only: no gradients, no shadows, no 3D, no texture, no noise, no mockup, no extra text. TRANSPARENT background (real alpha), nothing outside the logo. DESIGN: ${C[n]} ${process.env.EXTRA || ''}`;
const ev = x => execFileSync('osascript', ['/Users/yuki/mina-uridoki-logo-01/tools/web/cgpt.applescript', `(()=>{try{return String(${x})}catch(e){return 'ERR '+e}})()`], {maxBuffer: 1 << 28}).toString().trim();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const n of process.argv.slice(2)) {
  ev(`location.href='https://chatgpt.com/'`); await sleep(8000);
  if (ev(`!!document.querySelector('.ProseMirror')`) !== 'true') { console.log('NOLOGIN'); process.exit(2); }
  ev(`(()=>{const e=document.querySelector('.ProseMirror');e.focus();document.execCommand('selectAll');document.execCommand('delete');document.execCommand('insertText',false,${JSON.stringify(brief(n))});return 1})()`); await sleep(1500);
  // 入力欄に前回の下書きが残ると混ざって送られる（12/7 カイドキの指示が混入した事故）→ 送る前に中身を確認
  if (!ev(`document.querySelector('.ProseMirror').innerText`).startsWith('Logo for a Japanese web app named ウリドキ')) { console.log(n, 'DIRTY-COMPOSER'); continue; }
  ev(`((document.querySelector('button[aria-label="Send prompt"],button[aria-label="Send"],#composer-submit-button')||{click(){}}).click(),1)`);
  // 「Stop」ボタンは生成後も残るので見ない。生成画像のsrcが20秒変わらなくなったら完成とみなす
  let ok = false, last = '', same = 0;
  for (let t = 0; t < 72 && !ok; t++) { await sleep(5000); const s = ev(`[...document.querySelectorAll('img[alt^="Generated image"]')].pop()?.src||''`); same = s && s === last ? same + 1 : 0; last = s; ok = same >= 4; }
  if (!ok) { console.log(n, 'TIMEOUT', ev(`document.querySelector('main')?.innerText.slice(-300)`)); continue; }
  await sleep(4000);
  ev(`(window.__b=null,(async()=>{const im=[...document.querySelectorAll('img[alt^="Generated image"]')].pop();const u=new Uint8Array(await (await fetch(im.src)).arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));window.__b=btoa(s)})(),1)`);
  let len = 0; for (let t = 0; t < 30 && !len; t++) { await sleep(1000); len = +ev(`window.__b?window.__b.length:0`); }
  let b64 = ''; for (let i = 0; i < len; i += 400000) b64 += ev(`window.__b.slice(${i},${i + 400000})`);
  fs.writeFileSync(`${D}/gen/${n}.png`, Buffer.from(b64, 'base64')); console.log(n, 'saved', len, ev(`location.pathname`));
}
process.exit(0);
