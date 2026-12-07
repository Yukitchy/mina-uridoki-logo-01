# ウリドキ ロゴ5案＋文字ロゴ5案（カイドキの対・緑 #0E7C66）
生成: node tools/web/gen_as.mjs u1 .. w5（ふだんのChromeのChatGPTで描く。EXTRA="追加指示"）→ python3 tools/cut.py <ids> → python3 tools/build.py → node tools/shot.js
カイドキの参照画像は ref/（~/mina-kaidoki-logo-01/out の q1-q5・s1-s5 をコピー）。u_n は q_n、w_n は s_n の鏡写し
cut.py: u1/u2/u3 はChatGPTがタイル内を透過で抜く癖があるため 黄・白・平らな緑 に塗り分け（u2は値札の穴を抜き直す）
