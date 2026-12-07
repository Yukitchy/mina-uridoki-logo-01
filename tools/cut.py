# gen/X.png（ChatGPT生成）→ 余白を詰めた透過 out/X.png（＋アイコンは out/X-32.png）。形は触らない
# 透過: 既に透過ならそのまま。白地で出た時は白からの色抜き（i5だけは中の白線を守るため外周の塗りつぶしで抜く）
import sys
from PIL import Image, ImageDraw, ImageChops
def unmix(im):
    px = im.load(); W, H = im.size
    for y in range(H):
        for x in range(W):
            r, g, b, _ = px[x, y]; a = max(255 - r, 255 - g, 255 - b)
            if a < 8: px[x, y] = (0, 0, 0, 0); continue
            k = a / 255; un = lambda c: max(0, min(255, round((c - 255 * (1 - k)) / k)))
            px[x, y] = (un(r), un(g), un(b), a)
    return im
def flood(im):
    rgb = im.convert('RGB'); W, H = im.size
    for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]: ImageDraw.floodfill(rgb, c, (255, 0, 255), thresh=40)
    p, q = rgb.load(), im.load()
    for y in range(H):
        for x in range(W):
            if p[x, y] == (255, 0, 255): q[x, y] = (0, 0, 0, 0)
    return im
def solid(im):  # ChatGPTがタイル内まで透過で抜く癖への対処: 外形の内側を 黄・白・平らな緑 に塗り分けて不透明にする
    m = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).convert('RGB'); W, H = im.size
    for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]: ImageDraw.floodfill(m, c, (255, 0, 0))
    inside = m.convert('L').point(lambda v: 0 if v == 76 else 255); px = im.load(); ins = inside.load()
    for y in range(H):
        for x in range(W):
            if not ins[x, y]: continue
            r, g, b, a = px[x, y]
            if a > 128 and r > 200 and g > 160 and b < 150: px[x, y] = (r, g, b, 255)        # 黄の点
            elif a > 200 and min(r, g, b) > 215: px[x, y] = (255, 255, 255, 255)            # 白線
            else: px[x, y] = (14, 124, 102, 255)                                            # 平らな緑
    return im
SOLID = {'u1', 'u2', 'u3'}
PUNCH = {'u2': (1261, 520, 56)}  # 塗り直しで埋まる値札の穴（元画像の座標・半径）を抜き直す
def punch(im, cx, cy, r):
    k = 4; mk = Image.new('L', (im.width * k, im.height * k)); ImageDraw.Draw(mk).ellipse([(cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k], fill=255)
    mk = mk.resize(im.size, Image.LANCZOS).point(lambda v: 255 - v); im.putalpha(ImageChops.darker(im.getchannel('A'), mk)); return im
for n in sys.argv[1:]:
    im = Image.open(f'gen/{n}.png').convert('RGBA'); was = im.getextrema()[3][0] < 250
    if not was: im = flood(im) if n[0] == 'u' else unmix(im)
    if n in SOLID: im = solid(im)
    if n in PUNCH: im = punch(im, *PUNCH[n])
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
    if n[0] == 'u':
        s = round(max(im.size) * 1.08); c = Image.new('RGBA', (s, s)); c.alpha_composite(im, ((s - im.width) // 2, (s - im.height) // 2)); im = c.resize((1024, 1024), Image.LANCZOS)
        im.resize((32, 32), Image.LANCZOS).save(f'out/{n}-32.png')
    im.save(f'out/{n}.png'); print(n, 'transparent-from-gen' if was else 'whitened', im.size, 'corner alpha', im.getpixel((0, 0))[3])
