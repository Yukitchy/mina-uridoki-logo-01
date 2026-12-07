#!/bin/zsh
# codex枠復活後（12/10 18:34〜）: 足りない案だけ描く → 透過でなければ1回描き直し → 切り出し → 透過検査 → ボード再生成 → 公開 → Claudeが目で検収
cd ~/mina-uridoki-logo-01; L=night-result.txt; : > $L; A=(u1 u2 u3 u4 u5 w1 w2 w3 w4 w5)
alpha() { python3 -c "
from PIL import Image;import sys;im=Image.open(sys.argv[1]).convert('RGBA');a=im.getchannel('A');h=a.histogram()
print('OK' if a.getpixel((0,0))==0 and h[0]/sum(h)>0.05 else 'NG')" $1 2>/dev/null || echo NG; }
for grp in "u1 u2 u3 u4 u5" "w1 w2 w3 w4 w5"; do for n in ${=grp}; do [[ -f gen/$n.png ]] || zsh tools/gen.sh $n & done; wait; done
grep -l "usage limit" gen/*.log >/dev/null 2>&1 && ! ls gen/*.png >/dev/null 2>&1 && { echo "codex枠切れのまま・何も描けず" >> $L; exit 1; }
for n in $A; do
  [[ -f gen/$n.png && $(alpha gen/$n.png) == OK ]] && continue
  [[ -f gen/$n.png ]] && mv gen/$n.png gen/$n-try1.png
  zsh tools/gen.sh $n "IMPORTANT: the previous attempt had a solid white background baked in or failed - the PNG must have a real alpha channel, everything outside the logo fully transparent."
done
ok=(); for n in $A; do [[ -f gen/$n.png ]] && ok+=$n || echo "$n 生成失敗" >> $L; done
[[ ${#ok} -gt 0 ]] && python3 tools/cut.py $ok >> $L 2>&1
for n in $ok; do echo "$n gen=$(alpha gen/$n.png) out=$(alpha out/$n.png)" >> $L; done
python3 tools/build.py >> $L && node tools/shot.js >> $L 2>&1
git add -A && git commit -qm "ウリドキ ロゴ・文字ロゴ ${#ok}/10案（ChatGPT画像生成・透過）" && git push -q >> $L 2>&1 && echo PUBLISHED >> $L
cd ~/社員/デザイン\(赤瀬ミナ\) && claude -p --model opus --dangerously-skip-permissions "赤瀬ミナとして ~/mina-uridoki-logo-01 の検収をして。night-result.txt を読み、out/ の u1-u5・w1-w5 の透過PNGと /tmp/ud-sp.png /tmp/ud-pc.png を自分の目で見る。カタカナが「ウリドキ」と正しく読めない・切り抜きが汚い・カイドキ(ref/)と並べて同じシリーズに見えない案は、tools/gen.sh <id> \"<直す指示>\" で1回だけ描き直し→python3 tools/cut.py <id>→python3 tools/build.py→commit&push。結果を案ごとに1行で night-result.txt に追記し、メモリ project_uridoki_logo5.md も更新する。本番アプリ（mina-sedori-01）には触らない。" >> ~/mina-uridoki-logo-01/night-review.log 2>&1
