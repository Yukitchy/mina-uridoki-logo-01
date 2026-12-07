#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: zsh tools/gen.sh <u1..u5|w1..w5> [追加指示]。カイドキの採用候補を -i で渡して同じ線・同じ書体に揃える
cd ~/mina-uridoki-logo-01
n=$1; desc=$(grep "^$n	" tools/concepts.tsv | cut -f3)
if [[ $n == u* ]]; then KIND="a SQUARE 1024x1024 ICON/SYMBOL with NO text, NO letters at all. It must stay recognizable at 32px as a favicon."; else KIND="a WIDE 1536x1024 WORDMARK (text logo) only, NO icon, NO symbol, nothing but the text. Japanese characters must be drawn with exactly correct standard shapes and stroke counts."; fi
case $n in u2) REF=ref/q1.png;; u3) REF=ref/q2.png;; u*) REF=ref/i5.png;; w2) REF=ref/s1.png;; *) REF=ref/t2.png;; esac
P="BRIEF: Logo for 'ウリドキ' (uridoki = 'the right time to sell'), the sister app of 'カイドキ' (kaidoki = the right time to buy, the attached image is its logo). Uridoki tracks resale prices on eBay and Mercari and tells you when to sell. The two logos will be shown side by side as a pair, so match the attached image's style exactly. Colors: vermilion #e4572e, yellow #f2cb4d, ink #16181d on white.
TASK: Use your built-in image generation tool to create $KIND Background MUST be TRANSPARENT (if truly impossible, pure flat white #FFFFFF). Save it as gen/$n.png.
DESIGN: $desc
Flat vector logo. No gradients, no shadows, no 3D, no texture, no noise, no mockup, no extra text.
$2"
codex exec ${=CODEX_M} --skip-git-repo-check -i $REF --sandbox workspace-write "$P" < /dev/null > gen/$n.log 2>&1
ls -la gen/$n.png
