# python3 tools/build.py → index.html。ウリドキのアイコン/文字ロゴを選ぶと、カイドキの候補と並べた本番寸法ヘッダー（スマホ390・PC）に入る
import html, csv, os
U = 'https://yukitchy.github.io/mina-uridoki-logo-01/'; E = html.escape
C = {r[0]: r[1] for r in csv.reader(open('tools/concepts.tsv'), delimiter='\t')}
UI = [f'u{n}' for n in range(1, 6)]; UW = [f'w{n}' for n in range(1, 6)]
KI = {'i5': 'カイドキ 5番', 'q1': 'カイドキ 5-1', 'q2': 'カイドキ 5-2'}; KW = {'t2': 'カイドキ 文字2', 's1': 'カイドキ カ-1'}
PAIR = {'u1': 'i5', 'u2': 'q1', 'u3': 'q2', 'u4': 'i5', 'u5': 'i5', 'w1': 't2', 'w2': 's1', 'w3': 't2', 'w4': 't2', 'w5': 't2'}
ok = lambda k: os.path.exists(f'out/{k}.png')
img = lambda k, cls='', alt='': f'<img class="{cls}" src="out/{k}.png" alt="{E(alt)}">' if ok(k) else f'<span class="wait {cls}">生成待ち</span>'
def pick(name, opts, lab, first):
    return f'<fieldset class="pick"><legend>{lab}</legend>' + ''.join(
        f'<label><input type="radio" name="{name}" value="{src}"{" checked" if k == first else ""}><span><img src="{src}" alt=""><b>{E(t)}</b></span></label>' for k, src, t in opts) + '</fieldset>'
uo = lambda ks: [(k, f'out/{k}.png', k[1]) for k in ks if ok(k)]
ko = lambda d: [(k, f'ref/{k}.png', v.replace('カイドキ ', '')) for k, v in d.items()]
HDR = '<header class="hd"><div class="t"><img class="ic" data-s="{s}ic" alt=""><img class="wd" data-s="{s}wd" alt="{n}"></div><p class="sum"><span class="k"><b>{a}</b>{la}</span><span><b>{b}</b>{lb}</span></p></header>'
hk = HDR.format(s='k', n='カイドキ', a=3, la='買い時', b=12, lb='監視中'); hu = HDR.format(s='u', n='ウリドキ', a=2, la='売り時', b=8, lb='在庫')
def cell(k):
    r = PAIR[k]; big = k[0] == 'u'
    fav = f'<span class="fav">{img(k + "-32") if ok(k + "-32") else ""}<img src="ref/{r}-32.png" alt="">32px で並べた形</span>' if big and ok(k) else ''
    return (f'<figure class="cell{"" if big else " w"}"><div class="pair"><div class="stage">{img(k, alt="案" + k)}</div><div class="stage ref"><img src="ref/{r}.png" alt="{E(KI.get(r) or KW.get(r))}"></div></div>'
            f'<figcaption><b>{"アイコン" if big else "文字"} {k[1]}</b> {E(C[k])}<br><small>右は対になるカイドキ（{E(KI.get(r) or KW.get(r))}）</small>{fav}</figcaption></figure>')
CSS = open('tools/board.css').read()
D = 'せどりアプリの名前「ウリドキ」のアイコン5案と文字ロゴ5案。姉妹サービス「カイドキ」と並べた形と、本番寸法のヘッダー（スマホ・PC）で見比べるボード。'
n_ok = sum(ok(k) for k in UI + UW)
status = '' if n_ok == 10 else f'<p class="state">画像生成（ChatGPT）の利用枠が 12/10 18:34 まで切れているため、ウリドキの絵はまだ{"ありません" if n_ok == 0 else f"{n_ok}/10案だけです"}。枠が戻った後に自動で描いてこのページに入ります。カイドキ側の絵は既存の候補です。</p>'
open('index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ウリドキ ロゴ5案と文字ロゴ5案</title><meta name="description" content="{D}"><meta property="og:title" content="ウリドキ ロゴ5案と文字ロゴ5案"><meta property="og:description" content="{D}">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}out/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{"out/u1-32.png" if ok("u1-32") else "ref/i5-32.png"}"><style>{CSS}</style></head><body><div class="wrap">
<h1>ウリドキ<wbr> ロゴ<wbr> 5案と文字ロゴ<wbr> 5案</h1><p class="lead">買う側のカイドキは「値下がりの谷底に黄色い点」。売る側のウリドキは同じ線・同じ点で「値上がりの山頂」を描きます。色は朱色にして、2つ並べた時に対だと分かるようにしました。絵はすべてChatGPTの画像生成で描き、透過で切り出しています。</p>{status}
<h2>2つ並べたヘッダー</h2><p class="lead">ウリドキとカイドキのアイコン・文字ロゴを1つずつ選ぶと、本番と同じ寸法のヘッダーに入ります。</p>
{pick("uic", uo(UI), "ウリドキ アイコン", "u1")}{pick("uwd", uo(UW), "ウリドキ 文字ロゴ", "w1")}{pick("kic", ko(KI), "カイドキ アイコン（参照）", "i5")}{pick("kwd", ko(KW), "カイドキ 文字ロゴ（参照）", "t2")}
<div class="frames"><div><p class="lbl">スマホ幅 390px</p><div class="fr sp">{hu}</div><div class="fr sp">{hk}</div></div><div><p class="lbl">PC幅（本文760px）</p><div class="fr pc"><div class="in">{hu}</div></div><div class="fr pc"><div class="in">{hk}</div></div></div></div>
<h2>アイコン5案</h2><p class="lead">左がウリドキの案、右が対になるカイドキの候補です。市松模様は透明の部分です。</p><div class="grid">{"".join(cell(k) for k in UI)}</div>
<h2>文字ロゴ5案</h2><p class="lead">カイドキの文字2（太い角ゴシック）を土台に、同じ書体で「ウリドキ」を描きました。</p><div class="grid w">{"".join(cell(k) for k in UW)}</div>
<p class="note">本番（ウリドキのアプリ）にはまだ入れていません。番号を決めた後に差し替えます。</p></div>
<script>const f=()=>{{for(const n of ['uic','uwd','kic','kwd']){{const c=document.querySelector('[name='+n+']:checked');document.querySelectorAll('[data-s='+n+']').forEach(e=>{{if(c)e.src=c.value;e.hidden=!c}})}}}};document.querySelectorAll('.pick input').forEach(e=>e.onchange=f);f()</script></body></html>''')
print('built', n_ok, '/10')
