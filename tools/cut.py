# gen/X.png（ChatGPT生成）→ 余白を詰めた透過 out/X.png（＋アイコンは out/X-32.png）。形は触らない
# 透過: 既に透過ならそのまま。白地で出た時は白からの色抜き（i5だけは中の白線を守るため外周の塗りつぶしで抜く）
import sys
from PIL import Image, ImageDraw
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
for n in sys.argv[1:]:
    im = Image.open(f'gen/{n}.png').convert('RGBA'); was = im.getextrema()[3][0] < 250
    if not was: im = flood(im) if n[0] == 'u' else unmix(im)
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox())
    if n[0] == 'u':
        s = round(max(im.size) * 1.08); c = Image.new('RGBA', (s, s)); c.alpha_composite(im, ((s - im.width) // 2, (s - im.height) // 2)); im = c.resize((1024, 1024), Image.LANCZOS)
        im.resize((32, 32), Image.LANCZOS).save(f'out/{n}-32.png')
    im.save(f'out/{n}.png'); print(n, 'transparent-from-gen' if was else 'whitened', im.size, 'corner alpha', im.getpixel((0, 0))[3])
