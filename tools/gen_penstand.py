"""149 ペン立て（148 コマンダンテ筒型ケースの練習用。同じ内径62・コマ合わせ縫い）。
tools/ で実行 → ../pat/149.svg, ../img/149.svg, ../data_penstand.json
"""
import json, os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from svgx import T
from svglib import rr

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATE = "2026-11-30"
t = 2.0; ID = 62; C = round(math.pi * (ID + t)); H = 100; OV = 0

s = T(330, 200)
s.cut(rr(0, 0, C + OV, H, 0))
for yy in range(6, int(H - 8), 6):
    s.hole(4, yy, 0.9); s.hole(C - 4, yy, 0.9)
s.text(10, 18, "両端：突き合わせて×のクロスステッチ（穴ピッチ6・端から4）", 0.42, "#8a7a6d", anchor="start")
for x in range(6, int(C - 3), 4):
    s.hole(x, H - 2, 0.7)
s.text((C + OV) / 2, H / 2, "①筒", 1.0, bold=True)
s.text((C + OV) / 2, H - 14, "下の縁：コマ合わせ縫い（下2mm・1個目はピッチ5、2個目はピッチ4）", 0.42, "#8a7a6d")
s.dim(0, 0, C + OV, 0, f"{C}（重ねなし）", -10); s.dim(C + OV, 0, C + OV, H, f"{H}", -12)
cx, cy = 260, 40
s.cut(f"M{cx-ID/2},{cy} A{ID/2},{ID/2} 0 1 0 {cx+ID/2},{cy} A{ID/2},{ID/2} 0 1 0 {cx-ID/2},{cy} Z")
s.text(cx, cy, "②底", 0.8, bold=True); s.text(cx, cy + 12, f"Ø{ID}（2枚貼り＝厚み約4）", 0.42, "#8a7a6d")
s.dim(cx - ID / 2, cy + ID / 2 + 4, cx + ID / 2, cy + ID / 2 + 4, f"Ø{ID}", 8)
s.note(-26, 150, ["148（コマンダンテ筒型ケース）の練習用。直径・縦のクロスステッチ・型付け・底のコマ合わせ縫いが148と同じ",
                  f"作る前にØ62の丸棒を用意（148でも使う）。{C}は「丸棒の周＋革厚2×3.14」に合わせる",
                  "うまくいったら上の縁に刻印、底の裏にフェルトを貼ると机に置いても滑らない"], 0.55)
s.save(os.path.join(ROOT, "pat", "149.svg"), f"ペン立て 内径Ø{ID}×高さ{H}／148の練習（コマ合わせ縫い）")

ill = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="#f6efe6"/>
<rect x="132" y="40" width="8" height="90" rx="3" fill="#2b4a6b" transform="rotate(-8 136 130)"/>
<rect x="150" y="30" width="7" height="100" rx="3" fill="#333"/>
<rect x="166" y="50" width="9" height="80" rx="3" fill="#b5462e" transform="rotate(7 170 130)"/>
<path d="M100,110 L100,240 A50,14 0 0 0 200,240 L200,110" fill="#c8955c" stroke="#6b4423" stroke-width="2"/>
<ellipse cx="150" cy="110" rx="50" ry="14" fill="#8b5a2b" stroke="#6b4423" stroke-width="2"/>
<line x1="184" y1="118" x2="184" y2="250" stroke="#6b4423" stroke-width="1"/>
<path d="M180,126 L188,134 M188,126 L180,134" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,137 L188,145 M188,137 L180,145" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,148 L188,156 M188,148 L180,156" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,159 L188,167 M188,159 L180,167" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,170 L188,178 M188,170 L180,178" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,181 L188,189 M188,181 L180,189" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,192 L188,200 M188,192 L180,200" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,203 L188,211 M188,203 L180,211" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,214 L188,222 M188,214 L180,222" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,225 L188,233 M188,225 L180,233" stroke="#4a2e17" stroke-width="1.5"/><path d="M180,236 L188,244 M188,236 L180,244" stroke="#4a2e17" stroke-width="1.5"/>
<path d="M100,236 A50,14 0 0 0 200,236" fill="none" stroke="#6b4423" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="150" y="285" text-anchor="middle" font-size="14" fill="#8a7a6d" font-family="sans-serif">イメージ（写真なし）</text></svg>'''
open(os.path.join(ROOT, "img", "149.svg"), "w").write(ill)

item = dict(no="149", date=DATE, type="財布・小物", name="ペン立て（148の練習・コマ合わせ縫い）",
    src="自分の企画：148 コマンダンテ筒型ケースの練習用に同じ作りで小さく", img="img/149.svg",
    structure="底付きの革の筒。縦は端を突き合わせて×のクロスステッチ、底は丸い革2枚貼りを内側にはめてコマ合わせ縫い。148から持ち手・タブ・ベルトを省き、高さを100にしたもの。",
    size=f"内径Ø{ID}×高さ{H}（外径約Ø66）", spec="ヌメ革またはイタリアンレザー 2.0mm（端切れでOK）、底は2.0mm×2枚貼り",
    level="★★", status="候補", fav=False, arch=False, tags=[],
    memo="148の練習。1個目ピッチ5、2個目ピッチ4。2個目がきれいなら148へ。",
    pattern="pat/149.svg",
    parts=[["①筒", f"{C}×{H}（重ねなし・突き合わせ）", "1", "2.0mm"], ["②底", f"Ø{ID}", "2（貼り合わせ）", "2.0mm"]],
    patnote=f"①筒の上の縁と左右の端のコバを先に磨く ②平らなうちに両端に穴（ピッチ6、端から4）を打つ ③丸棒に巻いて端を突き合わせ、1本の糸で×のクロスステッチ（下から上へ／で上がり、上から\で戻る） ④丸棒にかぶせたまま軽く湿らせ一晩乾かして型付け（継ぎ目も締まる） ⑤底を2枚貼り、コバを垂直に削って磨く（少しきつくはまればOK） ⑥側面の下2mmに菱目を一周、底をはめて一目ずつ菱錐で斜め下（底の裏の縁から3mm内）へ開けては縫う ⑦2〜3目重ねて留める。寸法は推定。",
    reviewed=DATE)
json.dump(item, open(os.path.join(ROOT, "data_penstand.json"), "w"), ensure_ascii=False, indent=1)
